#!/usr/bin/env python3
"""
H-ANS API Key Manager — CLI for generating, listing, revoking keys, and checking usage.

Usage:
  python tools/manage_keys.py generate --name "CrowdStrike Eval" --tier eval
  python tools/manage_keys.py list
  python tools/manage_keys.py revoke sk-ans-a1b2...
  python tools/manage_keys.py usage sk-ans-a1b2...
"""

import sys
import os
import json
import hashlib
import sqlite3
import datetime
import secrets
import argparse
from pathlib import Path

# ─── Config ───────────────────────────────────────────────────────────────

DB_PATH = os.path.join(os.path.dirname(__file__), "api_gateway.db")
KEY_PREFIX = "sk-ans"

TIERS = {
    "eval":       {"daily_limit": 100,   "models": ["zeroday"],              "desc": "Evaluation (100 req/day, Zero-Day only)"},
    "pro":        {"daily_limit": 10000, "models": ["zeroday", "bci"],       "desc": "Professional (10K req/day, both models)"},
    "enterprise": {"daily_limit": 0,     "models": ["zeroday", "bci"],       "desc": "Enterprise (unlimited, both models, dedicated)"},
}
# daily_limit = 0 means unlimited


# ─── DB Setup ─────────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    _init_db(conn)
    return conn


def _init_db(conn):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS api_keys (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            key_hash    TEXT UNIQUE NOT NULL,
            key_prefix  TEXT NOT NULL,
            name        TEXT NOT NULL,
            tier        TEXT NOT NULL DEFAULT 'eval',
            is_active   INTEGER NOT NULL DEFAULT 1,
            daily_limit INTEGER NOT NULL DEFAULT 100,
            total_limit INTEGER,
            created_at  TEXT NOT NULL,
            expires_at  TEXT,
            metadata    TEXT
        );
        CREATE TABLE IF NOT EXISTS usage_log (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            key_hash        TEXT NOT NULL,
            key_prefix      TEXT NOT NULL,
            endpoint        TEXT NOT NULL,
            timestamp       TEXT NOT NULL,
            response_time_ms INTEGER,
            status_code     INTEGER,
            ip_address      TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_usage_key ON usage_log(key_hash, timestamp);
        CREATE INDEX IF NOT EXISTS idx_usage_day ON usage_log(key_hash, timestamp);
    """)


# ─── Key Operations ──────────────────────────────────────────────────────

def generate_key(name: str, tier: str = "eval", expires_days: int = None, metadata: dict = None) -> dict:
    """Generate a new API key and store it."""
    if tier not in TIERS:
        print(f"  [ERROR] Invalid tier '{tier}'. Options: {', '.join(TIERS.keys())}")
        return None

    # Generate random key
    random_bytes = secrets.token_hex(32)  # 64 hex chars = 256 bits
    full_key = f"{KEY_PREFIX}-{random_bytes}"
    key_hash = hashlib.sha256(full_key.encode()).hexdigest()
    key_prefix = full_key[:16]  # sk-ans-xxxxxxxx

    tier_config = TIERS[tier]
    now = datetime.datetime.now(datetime.UTC).isoformat()
    expires = None
    if expires_days:
        expires = (datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=expires_days)).isoformat()

    conn = get_db()
    try:
        conn.execute(
            """INSERT INTO api_keys (key_hash, key_prefix, name, tier, is_active,
               daily_limit, total_limit, created_at, expires_at, metadata)
               VALUES (?, ?, ?, ?, 1, ?, ?, ?, ?, ?)""",
            (key_hash, key_prefix, name, tier,
             tier_config["daily_limit"],
             None if tier_config["daily_limit"] == 0 else None,
             now, expires,
             json.dumps(metadata or {}))
        )
        conn.commit()
    except sqlite3.IntegrityError:
        print("  [ERROR] Key collision — try again.")
        return None
    finally:
        conn.close()

    return {
        "key": full_key,
        "key_prefix": key_prefix,
        "name": name,
        "tier": tier,
        "models": tier_config["models"],
        "daily_limit": tier_config["daily_limit"],
        "created_at": now,
        "expires_at": expires,
    }


def list_keys(show_all: bool = False) -> list:
    """List all keys (active by default)."""
    conn = get_db()
    if show_all:
        rows = conn.execute("SELECT * FROM api_keys ORDER BY created_at DESC").fetchall()
    else:
        rows = conn.execute("SELECT * FROM api_keys WHERE is_active=1 ORDER BY created_at DESC").fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row["id"],
            "key_prefix": row["key_prefix"],
            "name": row["name"],
            "tier": row["tier"],
            "is_active": bool(row["is_active"]),
            "daily_limit": row["daily_limit"],
            "created_at": row["created_at"],
            "expires_at": row["expires_at"],
        })
    return results


def revoke_key(key_prefix_or_id: str) -> bool:
    """Revoke (deactivate) a key by prefix or ID."""
    conn = get_db()
    # Try by prefix first
    cursor = conn.execute("UPDATE api_keys SET is_active=0 WHERE key_prefix=? AND is_active=1", (key_prefix_or_id,))
    if cursor.rowcount == 0:
        # Try by ID
        try:
            cursor = conn.execute("UPDATE api_keys SET is_active=0 WHERE id=? AND is_active=1", (int(key_prefix_or_id),))
        except ValueError:
            pass
    conn.commit()
    conn.close()
    return cursor.rowcount > 0


def get_usage(key_prefix_or_id: str, days: int = 7) -> dict:
    """Get usage stats for a key."""
    conn = get_db()

    # Resolve key
    row = conn.execute(
        "SELECT * FROM api_keys WHERE key_prefix=? OR id=?",
        (key_prefix_or_id, key_prefix_or_id)
    ).fetchone()

    if not row:
        conn.close()
        return None

    since = (datetime.datetime.now(datetime.UTC) - datetime.timedelta(days=days)).isoformat()
    key_hash = row["key_hash"]
    key_prefix = row["key_prefix"]

    # Total requests
    total = conn.execute(
        "SELECT COUNT(*) as cnt FROM usage_log WHERE key_hash=? AND timestamp>=?",
        (key_hash, since)
    ).fetchone()["cnt"]

    # By endpoint
    by_endpoint = conn.execute(
        "SELECT endpoint, COUNT(*) as cnt FROM usage_log WHERE key_hash=? AND timestamp>=? GROUP BY endpoint",
        (key_hash, since)
    ).fetchall()

    # By day
    by_day = conn.execute(
        """SELECT substr(timestamp, 0, 11) as day, COUNT(*) as cnt
           FROM usage_log WHERE key_hash=? AND timestamp>=?
           GROUP BY day ORDER BY day""",
        (key_hash, since)
    ).fetchall()

    # Today's count
    today = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d")
    today_count = conn.execute(
        "SELECT COUNT(*) as cnt FROM usage_log WHERE key_hash=? AND timestamp LIKE ?",
        (key_hash, f"{today}%")
    ).fetchone()["cnt"]

    conn.close()

    return {
        "key_prefix": key_prefix,
        "name": row["name"],
        "tier": row["tier"],
        "is_active": bool(row["is_active"]),
        "daily_limit": row["daily_limit"],
        "total_requests_7d": total,
        "today_requests": today_count,
        "by_endpoint": {r["endpoint"]: r["cnt"] for r in by_endpoint},
        "by_day": {r["day"]: r["cnt"] for r in by_day},
    }


def log_usage(key_hash: str, key_prefix: str, endpoint: str, response_time_ms: int,
              status_code: int, ip_address: str = None):
    """Log an API usage event."""
    conn = get_db()
    conn.execute(
        "INSERT INTO usage_log (key_hash, key_prefix, endpoint, timestamp, response_time_ms, status_code, ip_address) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (key_hash, key_prefix, endpoint, datetime.datetime.now(datetime.UTC).isoformat(), response_time_ms, status_code, ip_address)
    )
    conn.commit()
    conn.close()


def validate_key(auth_header: str) -> dict:
    """
    Validate a Bearer token.
    Returns dict with key info if valid, or error dict.
    """
    if not auth_header or not auth_header.startswith("Bearer "):
        return {"valid": False, "error": "Missing or invalid Authorization header"}

    full_key = auth_header[7:].strip()
    key_hash = hashlib.sha256(full_key.encode()).hexdigest()

    conn = get_db()
    row = conn.execute(
        "SELECT * FROM api_keys WHERE key_hash=? AND is_active=1",
        (key_hash,)
    ).fetchone()

    if not row:
        conn.close()
        return {"valid": False, "error": "Invalid or revoked API key"}

    # Check expiry
    if row["expires_at"]:
        expires = datetime.datetime.fromisoformat(row["expires_at"])
        if datetime.datetime.now(datetime.UTC) > expires:
            conn.close()
            return {"valid": False, "error": "API key has expired"}

    # Check daily limit (0 = unlimited)
    daily_limit = row["daily_limit"]
    if daily_limit > 0:
        today = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d")
        today_count = conn.execute(
            "SELECT COUNT(*) as cnt FROM usage_log WHERE key_hash=? AND timestamp LIKE ?",
            (key_hash, f"{today}%")
        ).fetchone()["cnt"]
        if today_count >= daily_limit:
            conn.close()
            return {"valid": False, "error": f"Daily limit of {daily_limit} reached"}

    conn.close()

    return {
        "valid": True,
        "key_hash": key_hash,
        "key_prefix": row["key_prefix"],
        "name": row["name"],
        "tier": row["tier"],
        "daily_limit": row["daily_limit"],
        "models": TIERS.get(row["tier"], TIERS["eval"])["models"],
    }


# ─── CLI ──────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="H-ANS API Key Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python tools/manage_keys.py generate --name "CrowdStrike Eval" --tier eval
  python tools/manage_keys.py generate --name "Neuralink Pro" --tier pro --expires 90
  python tools/manage_keys.py list
  python tools/manage_keys.py revoke sk-ans-a1b2c3d4
  python tools/manage_keys.py usage sk-ans-a1b2c3d4
        """
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # generate
    gen = subparsers.add_parser("generate", help="Generate a new API key")
    gen.add_argument("--name", required=True, help="Human-readable name for the key")
    gen.add_argument("--tier", default="eval", choices=TIERS.keys(), help="Access tier")
    gen.add_argument("--expires", type=int, default=None, help="Days until expiry (omit = no expiry)")
    gen.add_argument("--metadata", default=None, help="JSON metadata string")

    # list
    subparsers.add_parser("list", help="List all active API keys")
    list_all = subparsers.add_parser("list-all", help="List all keys (including revoked)")
    list_all.add_argument("--all", action="store_true", dest="show_all", help="Show all including revoked")

    # revoke
    rev = subparsers.add_parser("revoke", help="Revoke an API key")
    rev.add_argument("key", help="Key prefix (sk-ans-...) or database ID")

    # usage
    usage_parser = subparsers.add_parser("usage", help="Show usage stats for a key")
    usage_parser.add_argument("key", help="Key prefix (sk-ans-...) or database ID")
    usage_parser.add_argument("--days", type=int, default=7, help="Number of days to look back")

    args = parser.parse_args()

    if args.command == "generate":
        metadata = None
        if args.metadata:
            try:
                metadata = json.loads(args.metadata)
            except json.JSONDecodeError:
                print("  [ERROR] --metadata must be valid JSON")
                return 1

        result = generate_key(args.name, args.tier, args.expires, metadata)
        if not result:
            return 1

        print()
        print("  ========================================")
        print("        H-ANS API KEY GENERATED")
        print("  ========================================")
        print()
        print(f"  Key:       {result['key']}")
        print(f"  Prefix:    {result['key_prefix']}")
        print(f"  Name:      {result['name']}")
        print(f"  Tier:      {result['tier']}")
        print(f"  Models:    {', '.join(result['models'])}")
        limit_str = "Unlimited" if result["daily_limit"] == 0 else f"{result['daily_limit']}/day"
        print(f"  Limit:     {limit_str}")
        print(f"  Created:   {result['created_at']}")
        print(f"  Expires:   {result['expires_at'] or 'Never'}")
        print()
        print("  [WARN] Save this key! It will not be shown again.")
        print()
        return 0

    elif args.command in ("list", "list-all"):
        show_all = args.command == "list-all" or getattr(args, "show_all", False)
        keys = list_keys(show_all)

        if not keys:
            print("  No API keys found.")
            return 0

        print()
        print(f"  {'ID':<4} {'Prefix':<22} {'Name':<25} {'Tier':<12} {'Active':<8} {'Limit':<10} {'Created'}")
        print(f"  {'-'*4} {'-'*22} {'-'*25} {'-'*12} {'-'*8} {'-'*10} {'-'*24}")
        for k in keys:
            limit_str = "Unlimited" if k["daily_limit"] == 0 else f"{k['daily_limit']}/d"
            created = k["created_at"][:10] if k["created_at"] else "?"
            active = "YES" if k["is_active"] else "NO"
            print(f"  {k['id']:<4} {k['key_prefix']:<22} {k['name']:<25} {k['tier']:<12} {active:<8} {limit_str:<10} {created}")
        print()
        return 0

    elif args.command == "revoke":
        if revoke_key(args.key):
            print(f"  [OK] Key revoked: {args.key}")
        else:
            print(f"  [WARN] No active key found matching: {args.key}")
        return 0

    elif args.command == "usage":
        stats = get_usage(args.key, args.days)
        if not stats:
            print(f"  [ERROR] Key not found: {args.key}")
            return 1

        print()
        print(f"  Usage for: {stats['name']} ({stats['key_prefix']})")
        print(f"  {'='*50}")
        print(f"  Tier:      {stats['tier']}")
        print(f"  Active:    {'Yes' if stats['is_active'] else 'No'}")
        limit_str = "Unlimited" if stats["daily_limit"] == 0 else f"{stats['daily_limit']}/day"
        print(f"  Limit:     {limit_str}")
        print(f"  Today:     {stats['today_requests']} requests")
        print(f"  Last 7d:   {stats['total_requests_7d']} total requests")
        print()
        if stats['by_endpoint']:
            print(f"  By Endpoint:")
            for ep, cnt in stats['by_endpoint'].items():
                print(f"    {ep:<30} {cnt}")
            print()
        if stats['by_day']:
            print(f"  By Day:")
            for day, cnt in stats['by_day'].items():
                print(f"    {day:<15} {cnt}")
            print()
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
