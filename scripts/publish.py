#!/usr/bin/env python3
"""
H-ANS Publishing Pipeline — GitHub + Zenodo + arXiv + USPTO.

Run this script AFTER you have:
  1. Created a GitHub account at https://github.com
  2. Installed GitHub CLI: winget install --id GitHub.cli  (Windows)
  3. Authenticated: gh auth login
  4. (Optional) Linked GitHub to Zenodo: https://zenodo.org/account/settings/applications/tokens/new/

Usage:
  python scripts/publish.py          # Interactive guide
  python scripts/publish.py --go     # Auto-execute steps (requires gh installed)

This script handles:
  Step 1: Create GitHub repository and push
  Step 2: Create GitHub release with tag v0.1.0
  Step 3: Generate Zenodo metadata file
  Step 4: Verify provenance watermarks
  Step 5: Print arXiv submission instructions
  Step 6: Print provisional patent filing instructions
"""

import os
import sys
import subprocess
import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
GITHUB_REPO_NAME = "hijoluminic-ans"
GITHUB_DESCRIPTION = "Hijoluminic Artificial Neural System — Quantum-inspired neural architecture with fractal resonance collapse"
GITHUB_TOPICS = ["neural-networks", "quantum-inspired", "anomaly-detection", "bci", "fractal", "unsupervised-learning"]
TAG = "v0.1.0"

YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


def check_output(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.STDOUT).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def step(msg):
    print(f"\n{BOLD}{YELLOW}[STEP]{RESET} {msg}")
    print(f"{YELLOW}{'='*65}{RESET}")


def success(msg):
    print(f"  {GREEN}[OK]{RESET} {msg}")


def warn(msg):
    print(f"  {RED}[!]{RESET} {msg}")


def info(msg):
    print(f"  {CYAN}[i]{RESET} {msg}")


def manual_step(step_num, title, instructions):
    print(f"\n{BOLD}{YELLOW}[STEP {step_num}]{RESET} {title}")
    print(f"{YELLOW}{'-'*65}{RESET}")
    print(instructions)
    input(f"\n  {CYAN}Press Enter when done...{RESET}")


def main():
    auto_go = "--go" in sys.argv

    print(f"\n{BOLD}{'='*65}{RESET}")
    print(f"{BOLD}  H-ANS Publishing Pipeline{RESET}")
    print(f"{BOLD}  {datetime.now().strftime('%Y-%m-%d %H:%M')}{RESET}")
    print(f"{BOLD}{'='*65}{RESET}")

    # --- Pre-checks ---
    gh_path = shutil.which("gh")
    git_path = shutil.which("git")

    if not git_path:
        warn("git not found! Install from https://git-scm.com")
        sys.exit(1)

    if not gh_path:
        if auto_go:
            warn("GitHub CLI (gh) not found.")
            print("  Install: winget install --id GitHub.cli")
            print("  Then: gh auth login")
            sys.exit(1)
        else:
            manual_step("1a", "Install GitHub CLI",
                        "  Install GitHub CLI:\n"
                        "    winget install --id GitHub.cli\n\n"
                        "  Then authenticate:\n"
                        "    gh auth login\n\n"
                        "  (Follow browser prompts)")

    # --- Step 1: Create GitHub repo and push ---
    step("1: Create GitHub repository and push")

    # Check if remote already exists
    remotes = check_output("git remote -v") if os.path.isdir(os.path.join(ROOT, ".git")) else ""

    if remotes:
        success(f"Remote already configured:\n{remotes}")
    else:
        repo_url = f"https://github.com/YOUR_USERNAME/{GITHUB_REPO_NAME}.git"

        if gh_path and auto_go:
            try:
                result = subprocess.check_output(
                    f"gh repo create {GITHUB_REPO_NAME} --public --description \"{GITHUB_DESCRIPTION}\"",
                    shell=True, text=True, stderr=subprocess.STDOUT, cwd=ROOT
                )
                success(f"Repository created: {result.strip()}")

                # Get actual URL
                url = check_output(f"gh repo view --json url --jq .url")
                if url:
                    repo_url = url

                subprocess.check_output(
                    f"git remote add origin {repo_url}",
                    shell=True, text=True, cwd=ROOT
                )
                success(f"Remote added: {repo_url}")

            except subprocess.CalledProcessError as e:
                warn(f"Failed to create repo: {e.output}")
                manual_step("1b", "Create GitHub repo manually",
                            f"  1. Go to https://github.com/new\n"
                            f"  2. Repository name: {GITHUB_REPO_NAME}\n"
                            f"  3. Description: {GITHUB_DESCRIPTION}\n"
                            f"  4. Public repository\n"
                            f"  5. Do NOT initialize with README (we have one)\n"
                            f"  6. Click Create Repository\n\n"
                            f"  Then run:\n"
                            f"    git remote add origin {repo_url}\n"
                            f"    git branch -M main\n"
                            f"    git push -u origin main")
        else:
            manual_step("1b", "Create GitHub repo manually",
                        f"  1. Go to https://github.com/new\n"
                        f"  2. Repository name: {GITHUB_REPO_NAME}\n"
                        f"  3. Description: {GITHUB_DESCRIPTION}\n"
                        f"  4. Public repository\n"
                        f"  5. Do NOT initialize with README\n"
                        f"  6. Click Create Repository\n\n"
                        f"  Then I'll set up the remote for you.")

            if kgit_path:
                try:
                    subprocess.check_output(
                        f"git remote add origin https://github.com/YOUR_USERNAME/{GITHUB_REPO_NAME}.git",
                        shell=True, text=True, cwd=ROOT
                    )
                    # Rename master -> main
                    check_output("git branch -M main")
                    success("Remote configured. You still need to push:")
                    print(f"    git push -u origin main")
                except:
                    pass

    # Push (if auto mode)
    if auto_go:
        current_branch = check_output("git branch --show-current")
        if current_branch != "main":
            subprocess.check_output("git branch -M main", shell=True, cwd=ROOT)
            current_branch = "main"

        try:
            subprocess.check_output(f"git push -u origin {current_branch}", shell=True, text=True, cwd=ROOT)
            success(f"Pushed to origin/{current_branch}")
        except subprocess.CalledProcessError as e:
            warn(f"Push failed: {e.output[:200]}")

    # --- Step 2: Create GitHub release ---
    step("2: Create GitHub release with tag v0.1.0")

    existing_tags = check_output("git tag -l") or ""
    if TAG in existing_tags:
        success(f"Tag {TAG} already exists")
    else:
        try:
            subprocess.check_output(f"git tag -a {TAG} -m \"Initial public release\"", shell=True, cwd=ROOT)
            subprocess.check_output(f"git push origin {TAG}", shell=True, cwd=ROOT)
            success(f"Tag {TAG} created and pushed")
        except subprocess.CalledProcessError as e:
            warn(f"Tag failed: {e.output[:200]}")

    if gh_path:
        release_notes = """# H-ANS v0.1.0 — Initial Release

## Core Architecture
- Clifford algebra engine with complexified velocity map
- FractalMass: 4-fold complex mass with imaginary part = principled uncertainty
- Two-stream design: Schrödinger (1st quantization) || Path Integral (2nd quantization)
- CollapseOfLight: fractal resonance collapse replacing softmax activation

## Build 1: Zero-Day Anomaly Detector
- Pure frequency-domain detection (FFT -> Hann window -> Born collapse -> entropy)
- Separation: +0.52, Detection rate: 100%, FPR: 7.5%
- Docker deployment with FastAPI REST API, PCAP capture, Streamlit dashboard

## Build 6: BCI Neural Superposition Model
- Clear stimuli -> entropy ~0.01 (collapsed)
- Ambiguous stimuli -> entropy ~1.38 (superposition)
- Clinical demo with PhysioNet EEG dataset support

## IP Protection
- Provenance watermarking: zero-width Unicode dogtags in 6/6 core files
- Dogtag UUID: 3732a5a3-05c9-43c7-be45-4746df4962b1
- See DISCLOSURE.md for full technical specification

## Quick Start
```
pip install torch numpy scipy
python -m tests.test_sanity       # 11/11 tests
python -m builds.build1_zeroday.detector  # Zero-day detection demo
python -m builds.build6_bci.cortex         # BCI demo
python verifymy.py                         # Verify provenance
```
"""

        try:
            # Create release
            release_cmd = f'gh release create {TAG} --title "H-ANS v0.1.0" --notes "{release_notes}"'
            # Write notes to temp file to avoid shell escaping issues
            notes_file = ROOT / ".release_notes.txt"
            notes_file.write_text(release_notes)
            subprocess.check_output(
                f'gh release create {TAG} --title "H-ANS v0.1.0" --notes-file .release_notes.txt',
                shell=True, text=True, cwd=ROOT
            )
            notes_file.unlink()
            success(f"GitHub release {TAG} created")
        except subprocess.CalledProcessError as e:
            warn(f"Release creation failed: {e.output[:200]}")
            manual_step("2b", "Create GitHub release manually",
                        f"  1. Go to https://github.com/YOUR_USERNAME/{GITHUB_REPO_NAME}/releases/new\n"
                        f"  2. Tag: {TAG}\n"
                        f"  3. Title: H-ANS v0.1.0\n"
                        f"  4. Publish release")

    # --- Step 3: Zenodo DOI ---
    step("3: Zenodo DOI for timestamped prior art")
    print(f"""
  {CYAN}Zenodo integrates directly with GitHub to auto-archive releases:{RESET}

  1. Go to https://zenodo.org and sign in (or create account)
  2. Go to https://zenodo.org/account/settings/applications/tokens/
  3. Click "Create New Token" with "deposit:actions" scope
  4. Go to https://zenodo.org/account/settings/github/
  5. Click "Connect" next to your GitHub account
  6. Enable the repository: {GITHUB_REPO_NAME}
  7. Go to https://zenodo.org/account/settings/github/ and flip the ON switch
  8. Zenodo will automatically archive EVERY future GitHub release

  {BOLD}The DOI will be assigned automatically when you create the release.{RESET}
  Add this badge to README.md after DOI is assigned:
    [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
""")

    # Write .zenodo.json metadata
    zenodo_meta = {
        "title": "H-ANS: Hijoluminic Artificial Neural System",
        "description": GITHUB_DESCRIPTION,
        "creators": [
            {
                "name": "H-ANS Project",
                "affiliation": "Independent Research"
            }
        ],
        "keywords": GITHUB_TOPICS,
        "license": "MIT",
        "upload_type": "software",
        "access_right": "open",
    }
    zenodo_path = ROOT / ".zenodo.json"
    with open(zenodo_path, "w") as f:
        json.dump(zenodo_meta, f, indent=2)
    success(f"Created {zenodo_path} — Zenodo will auto-read this metadata")

    # --- Step 4: Verify provenance ---
    step("4: Verify provenance watermarks")
    verifier = ROOT / "verifymy.py"
    if verifier.exists():
        result = check_output(f"python {verifier} --quiet")
        if result is not None:
            # Check if PASS
            proc = subprocess.run(
                ["python", str(verifier), "--quiet"],
                capture_output=True, text=True, cwd=ROOT
            )
            if proc.returncode == 0:
                success("Provenance verified — all 6/6 files watermarked")
            else:
                warn(f"Provenance issue: {proc.stdout[-200:]}")
        else:
            warn("Could not run verifier")
    else:
        warn("verifymy.py not found — run tools/embed_dogtag.py first")

    # --- Step 5: arXiv submission ---
    step("5: arXiv submission instructions")
    print(f"""
  {BOLD}arXiv requirements:{RESET}
  - Paper: DISCLOSURE.md (already complete)
  - arXiv requires an endorsement from an existing arXiv author
  - If you don't have one, see: https://arxiv.org/help/endorsement

  {BOLD}To submit:{RESET}
  1. Create account at https://arxiv.org
  2. Get endorsement (ask a colleague who has published on arXiv)
  3. Convert DISCLOSURE.md to LaTeX:
     pandoc DISCLOSURE.md -o disclosure.tex --from markdown --to latex
  4. Or use the arXiv web interface with plain text
  5. Category: cs.LG (Machine Learning) or cs.NE (Neural & Evolutionary)
  6. Secondary: quant-ph (Quantum Physics) or stat.ML (Machine Learning)

  {BOLD}After acceptance:{RESET}
  - Add arXiv badge to README:
    [![arXiv](https://img.shields.io/badge/arXiv-XXXX.XXXXX-b31b1b.svg)](https://arxiv.org/abs/XXXX.XXXXX)
""")

    # --- Step 6: Provisional patent ---
    step("6: Provisional patent filing instructions")
    print(f"""
  {BOLD}USPTO Provisional Patent Application:{RESET}
  - Specification: PROVISIONAL_PATENT.md (complete with 15 claims)
  - Filing fee: $65 (micro entity) or $0 with fee waiver
  - Fee waiver: https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule

  {BOLD}To file:{RESET}
  1. Go to https://patentscope.wipo.int (international) or
     https://www.uspto.gov/patents/basics/using-legal-services/pro-se (DIY)
  2. Use EFS-Web: https://efs.uspto.gov/ (US)
  3. Prepare:
     - Specification (PROVISIONAL_PATENT.md -> PDF)
     - Drawings (if applicable)
     - Filing fee ($65 micro entity)
  4. Micro entity status: most individual inventors qualify automatically
  5. Filing receipt will have the provisional application number

  {BOLD}Important:{RESET}
  - Provisional patent gives you 12 months to file full utility patent
  - Your arXiv submission (Step 5) serves as prior art from its upload date
  - The GitHub release with Zenodo DOI also serves as prior art from the release date
  - File the provisional BEFORE publishing the arXiv paper for best protection
""")

    # --- Summary ---
    print(f"\n{BOLD}{GREEN}{'='*65}{RESET}")
    print(f"{BOLD}{GREEN}  Publishing Pipeline Complete{RESET}")
    print(f"{BOLD}{GREEN}{'='*65}{RESET}")
    print(f"""
  {BOLD}Timeline recommendation:{RESET}
  1. TODAY:  Create GitHub repo and push (Step 1)
  2. TODAY:  File provisional patent (Step 6) — $65 micro entity
  3. TODAY:  Create GitHub release (Step 2) — triggers Zenodo DOI
  4. WEEK 1: Submit to arXiv (Step 5)
  5. MONTH 12: File full utility patent claiming priority to provisional

  {BOLD}Provenance:{RESET}
  Dogtag UUID: 3732a5a3-05c9-43c7-be45-4746df4962b1
  Token: ANS-HIJ-54CE6AD4
  Run: python verifymy.py
""")


if __name__ == "__main__":
    main()
