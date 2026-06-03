#!/usr/bin/env python3
"""
H-ANS Email Campaign System — Zero-Day Detector + BCI Commercial Outreach
══════════════════════════════════════════════════════════════════════════════

  From: antisyntax@proton.me
  Dogtag: 3732a5a3-05c9-43c7-be45-4746df4962b1

This script manages the full email outreach campaign for H-ANS:
  1. Drafts personalized emails for each target in TARGET_LIST.md
  2. Generates .eml files for manual sending via ProtonMail web/ app
  3. Manages outreach sequence and follow-up timing
  4. Tracks which targets have been contacted
  5. Supports encrypted demo attachment packaging

Usage:
  python tools/email_campaign.py --list-targets
  python tools/email_campaign.py --draft <target_id>
  python tools/email_campaign.py --draft all
  python tools/email_campaign.py --draft all --demo zeroday
  python tools/email_campaign.py --status
  python tools/email_campaign.py --mark-sent <target_id>

CONFIDENTIAL — Copyright 2026. All rights reserved.
"""

import os
import sys
import json
import datetime
import argparse
import textwrap
import csv
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# ═════════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═════════════════════════════════════════════════════════════════════════════

SENDER_NAME = "H-ANS Security Team"
SENDER_EMAIL = "antisyntax@proton.me"
SENDER_SIGNATURE = """
—
H-ANS (Hijoluminic Artificial Neural System)
Web: voltwizeshea.github.io/alphaX_gate-pass/
Provenance Dogtag: 3732a5a3-05c9-43c7-be45-4746df4962b1
DOI: 10.5281/zenodo.20510175
Patents Pending | AGPL v3 (academic) / Commercial License
"""

CAMPAIGN_DB = "tools/email_campaign_db.json"
OUTPUT_DIR = "tools/email_output"

# ═════════════════════════════════════════════════════════════════════════════
# TARGET DATABASE
# ═════════════════════════════════════════════════════════════════════════════

# Each target has:
#   id: Unique identifier
#   name: Organization name
#   demo_type: "zeroday" or "bci" or "both"
#   tier: Priority tier (1-5)
#   contact_name: Best-guess contact name
#   contact_email: Submission/demo email or portal
#   contact_method: "email", "portal", "partner-program"
#   partner_url: Direct URL for partner application
#   notes: Context for personalization

TARGETS = [
    # ─── TIER 1: PLATFORM LEADERS (Zero-Day) ───
    {
        "id": "CS-001",
        "name": "CrowdStrike",
        "demo_type": "zeroday",
        "tier": 1,
        "contact_name": "CrowdStrike Technology Alliances Team",
        "contact_email": "marketplace@crowdstrike.com",
        "alt_email": "support@crowdstrike.com",
        "contact_method": "partner-program",
        "partner_url": "https://www.crowdstrike.com/en-us/partner-program/become-a-partner/",
        "notes": "Falcon platform integration. AI-native endpoint detection. Submit tech partner application first, then Concept Document.",
    },
    {
        "id": "PAN-001",
        "name": "Palo Alto Networks",
        "demo_type": "zeroday",
        "tier": 1,
        "contact_name": "NextWave Technology Partner Team",
        "contact_email": "techpartnerportal@paloaltonetworks.com",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://technologypartners.paloaltonetworks.com/English/Onboarding/Account",
        "notes": "Cortex XSIAM marketplace. Precision AI platform. Apply as tech partner first.",
    },
    {
        "id": "MS-001",
        "name": "Microsoft Security",
        "demo_type": "zeroday",
        "tier": 1,
        "contact_name": "Microsoft Security Partner Team",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://partner.microsoft.com/en-us/partnership/security",
        "notes": "Microsoft Partner Center → ISV Connect → Azure Marketplace listing. No direct email available.",
    },
    {
        "id": "CISCO-001",
        "name": "Cisco/Splunk",
        "demo_type": "zeroday",
        "tier": 1,
        "contact_name": "Cisco Security Business Development",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://partners.cisco.com/",
        "notes": "Splunk SIEM integration. Apply through Cisco Partner Program.",
    },

    # ─── TIER 2: CATEGORY LEADERS (Zero-Day) ───
    {
        "id": "ZS-001",
        "name": "Zscaler",
        "demo_type": "zeroday",
        "tier": 2,
        "contact_name": "Zscaler Technology Partner Team",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://www.zscaler.com/partners/become-a-partner",
        "notes": "Cloud Sandbox integration. Zero Trust Exchange platform.",
    },
    {
        "id": "SN-001",
        "name": "SentinelOne",
        "demo_type": "zeroday",
        "tier": 2,
        "contact_name": "SentinelOne Technology Alliance",
        "contact_email": "partners@sentinelone.com",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://www.sentinelone.com/partners/become-a-partner/",
        "notes": "Purple AI autonomous security. Direct email available.",
    },
    {
        "id": "DT-001",
        "name": "Darktrace",
        "demo_type": "zeroday",
        "tier": 2,
        "contact_name": "Darktrace Defenders Partner Program",
        "contact_email": "partners@darktrace.com",
        "alt_email": "media@darktrace.com",
        "contact_method": "email",
        "partner_url": "https://www.darktrace.com/partners",
        "notes": "Direct email for partnership inquiries. Also +1 929 316 4384.",
    },
    {
        "id": "RPD-001",
        "name": "Rapid7",
        "demo_type": "zeroday",
        "tier": 2,
        "contact_name": "Rapid7 Partner Team",
        "contact_email": "partners@rapid7.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.rapid7.com/partners/become-a-partner/",
        "notes": "Command Platform integration. Direct email.",
    },

    # ─── TIER 3: INNOVATORS (Zero-Day) ───
    {
        "id": "OPS-001",
        "name": "OPSWAT",
        "demo_type": "zeroday",
        "tier": 3,
        "contact_name": "OPSWAT Partner Team",
        "contact_email": "partners@opswat.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.opswat.com/partners",
        "notes": "MetaDefender Aether. OEM partnership opportunity.",
    },
    {
        "id": "WIZ-001",
        "name": "Wiz (Google)",
        "demo_type": "zeroday",
        "tier": 3,
        "contact_name": "Wiz Partner Team",
        "contact_email": "partners@wiz.io",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.wiz.io/partners",
        "notes": "Cloud security leader, acquired by Google. Direct email.",
    },
    {
        "id": "TREND-001",
        "name": "Trend Micro",
        "demo_type": "zeroday",
        "tier": 3,
        "contact_name": "Trend Micro Partner Program",
        "contact_email": "partnerinfo@trendmicro.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.trendmicro.com/en/business/partners.html",
        "notes": "Trend Cybertron AI platform. Integration opportunity.",
    },
    {
        "id": "FTNT-001",
        "name": "Fortinet",
        "demo_type": "zeroday",
        "tier": 3,
        "contact_name": "Fortinet Technology Partner Team",
        "contact_email": "partnerinfo@fortinet.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.fortinet.com/partners/partner-program",
        "notes": "FortiGate NGFW integration. Mid-market leader.",
    },
    {
        "id": "CHKP-001",
        "name": "Check Point Software",
        "demo_type": "zeroday",
        "tier": 3,
        "contact_name": "Check Point Technology Partners",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://www.checkpoint.com/partners/technology-partners/",
        "notes": "Quantum NGFW, CloudGuard. Partner portal only.",
    },

    # ─── TIER 4: GOVERNMENT (Zero-Day) ───
    {
        "id": "CISA-001",
        "name": "CISA (DHS)",
        "demo_type": "zeroday",
        "tier": 4,
        "contact_name": "CISA Industry Engagement",
        "contact_email": "csd_cb.vendoroutreach@cisa.dhs.gov",
        "alt_email": "csd_cb.acqbudg@cisa.dhs.gov",
        "contact_method": "email",
        "partner_url": "https://myservices.cisa.gov/iep",
        "notes": "Must use Industry Engagement Platform. Capability meetings available.",
    },
    {
        "id": "DHS-001",
        "name": "DHS S&T Directorate",
        "demo_type": "zeroday",
        "tier": 4,
        "contact_name": "DHS S&T Office of Industry Partnerships",
        "contact_email": "SandT.Innovation@hq.dhs.gov",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.dhs.gov/science-and-technology/work-with-st",
        "notes": "SBIR/STTR funding available. R&D partnerships.",
    },

    # ─── TIER 5: CLOUD PLATFORMS (Zero-Day) ───
    {
        "id": "AWS-001",
        "name": "AWS Security",
        "demo_type": "zeroday",
        "tier": 5,
        "contact_name": "AWS ISV Partner Team",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://aws.amazon.com/partners/",
        "notes": "AWS Marketplace listing. GuardDuty integration. ISV program.",
    },
    {
        "id": "GCP-001",
        "name": "Google Cloud Security",
        "demo_type": "zeroday",
        "tier": 5,
        "contact_name": "Google Cloud Partner Team",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://cloud.google.com/partners",
        "notes": "Chronicle Security integration. Partner program.",
    },

    # ─── TIER 1: BCI COMPANIES (BCI) ───
    {
        "id": "NLK-001",
        "name": "Neuralink",
        "demo_type": "bci",
        "tier": 1,
        "contact_name": "Neuralink Business Development",
        "contact_email": "patientregistry@neuralink.com",
        "alt_email": "careers@neuralink.com",
        "contact_method": "email",
        "partner_url": "https://neuralink.com",
        "notes": "21 patients across 4 countries. 3000-electrode next-gen. Partnership inquiry to registry email.",
    },
    {
        "id": "SYN-001",
        "name": "Synchron",
        "demo_type": "bci",
        "tier": 1,
        "contact_name": "Synchron Business Development",
        "contact_email": "info@synchron.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.synchron.com",
        "notes": "Stentrode endovascular BCI. $200M Series D. Building clinical partnerships.",
    },
    {
        "id": "PREC-001",
        "name": "Precision Neuroscience",
        "demo_type": "bci",
        "tier": 1,
        "contact_name": "Precision Neuroscience Partnerships",
        "contact_email": "info@precisionneuro.io",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://precisionneuro.io",
        "notes": "Layer 7 cortical interface. Medtronic partnership. Direct email to info@.",
    },
    {
        "id": "BLK-001",
        "name": "Blackrock Neurotech",
        "demo_type": "bci",
        "tier": 1,
        "contact_name": "Blackrock Neurotech Partnerships",
        "contact_email": "info@blackrockneurotech.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://blackrockneurotech.com",
        "notes": "Neuralace 10,000 channels. $200M Tether investment. DARPA partner.",
    },

    # ─── TIER 2: BCI COMPANIES ───
    {
        "id": "NEUR-001",
        "name": "Neurable",
        "demo_type": "bci",
        "tier": 2,
        "contact_name": "Ramses Alcaide (CEO) / Neurable Partnerships",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://neurable.com",
        "notes": "OEM licensing platform. $65M total funding. OEM integration model fits our approach.",
    },
    {
        "id": "EMO-001",
        "name": "EMOTIV",
        "demo_type": "bci",
        "tier": 2,
        "contact_name": "EMOTIV Business Development",
        "contact_email": "info@emotiv.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.emotiv.com",
        "notes": "Largest consumer EEG platform. API integration opportunity.",
    },
    {
        "id": "KRN-001",
        "name": "Kernel",
        "demo_type": "bci",
        "tier": 2,
        "contact_name": "Kernel Partnerships",
        "contact_email": "info@kernel.com",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.kernel.com",
        "notes": "Non-invasive BCI (fNIRS). Cognitive measurement. Research collaboration.",
    },

    # ─── TIER 3: MEDICAL DEVICE (BCI) ───
    {
        "id": "MDT-001",
        "name": "Medtronic Neuromodulation",
        "demo_type": "bci",
        "tier": 3,
        "contact_name": "Medtronic Neuromodulation BD",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "partner-program",
        "partner_url": "https://www.medtronic.com/neuromodulation",
        "notes": "DBS market leader. Already partnered with Precision Neuroscience. Approach via Precision relationship.",
    },
    {
        "id": "BSX-001",
        "name": "Boston Scientific Neuromodulation",
        "demo_type": "bci",
        "tier": 3,
        "contact_name": "Boston Scientific BD",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://www.bostonscientific.com/neuromodulation",
        "notes": "Competitive DBS/neurostimulation. Contact via web form.",
    },

    # ─── TIER 4: RESEARCH FUNDING (BCI) ───
    {
        "id": "NIH-001",
        "name": "NIH BRAIN Initiative",
        "demo_type": "bci",
        "tier": 4,
        "contact_name": "BRAIN Initiative Program Officers",
        "contact_email": "braininitiative@nih.gov",
        "alt_email": "",
        "contact_method": "email",
        "partner_url": "https://braininitiative.nih.gov",
        "notes": "$500M+ federal initiative. SBIR/STTR funding mechanism.",
    },
    {
        "id": "DARPA-001",
        "name": "DARPA BTO",
        "demo_type": "bci",
        "tier": 4,
        "contact_name": "DARPA BTO Program Managers",
        "contact_email": "",
        "alt_email": "",
        "contact_method": "portal",
        "partner_url": "https://www.darpa.mil/work-with-us",
        "notes": "BAA process for next-gen BCI. Neuralace partnership.",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# EMAIL TEMPLATES
# ═════════════════════════════════════════════════════════════════════════════

INTRO_TEMPLATES = {
    "zeroday": {
        "subject": "Partnership Opportunity: Zero-Day Detection Without Training Data — H-ANS Technology",
        "body": """
Dear {contact_name},

I'm reaching out on behalf of H-ANS Research regarding a breakthrough in zero-day network intrusion detection that I believe aligns strongly with {company}'s security platform strategy.

Current State of Zero-Day Detection
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Signature-based systems (Snort, Suricata) → miss zero-days by definition
ML-based systems (Darktrace, Vectra) → require labeled attack data for training
→ Attackers exploit this gap: the average zero-day dwell time is 247 days

Our Solution — H-ANS Zero-Day Detector
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
H-ANS replaces traditional ML with a mathematically principled physics-based approach. Using fractal resonance collapse (inspired by path integrals in quantum mechanics), it detects anomalies by measuring the collapse entropy of network traffic:

• Normal traffic (periodic, structured) → sharp frequency peaks → LOW entropy
• Zero-day attack (noise-like, random) → flat spectrum → HIGH entropy
• No training data required
• No thresholds to tune
• <10ms inference on CPU

Validation Results (synthetic benchmarks):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Separation (anomaly - normal): +0.51
• Detection rate: 100%
• False positive rate: 6-14%
• Learnable parameters: 5 (fractal mass folds)

Provenance & IP Protection
━━━━━━━━━━━━━━━━━━━━━━━━━━
• Provisional patent filed (15 claims)
• Timestamped prior art (GitHub Release + Zenodo DOI: 10.5281/zenodo.20510175)
• Provenance-verified codebase (zero-width dogtag watermarking)
• AGPL v3 (academic) / Commercial license available

I'd like to schedule a brief demo to show you the technology in action. We have an encrypted, self-contained demo environment that runs in <5 minutes and demonstrates the full pipeline.

Would you be open to a 20-minute virtual meeting this week or next?

Best regards,
{SENDER_NAME}
{SENDER_EMAIL}
{SENDER_SIGNATURE}
""",
    },
    "bci": {
        "subject": "Partnership Opportunity: Perceptual Uncertainty Quantification for BCI — H-ANS Technology",
        "body": """
Dear {contact_name},

I'm reaching out on behalf of H-ANS Research regarding a novel approach to perceptual uncertainty quantification in brain-computer interfaces that I believe has direct application to {company}'s BCI platform.

The Challenge
━━━━━━━━━━━━
Current BCI decoders produce single-output classifications without quantifying uncertainty. This is a critical safety issue:
• A decoder that confidently outputs the wrong interpretation can cause harmful actions
• Perceptual ambiguity (Rubin vase, Necker cube) cannot be distinguished from signal noise
• No existing BCI system provides calibrated, real-time uncertainty quantification

Our Solution — H-ANS Neural Superposition Model
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
H-ANS maintains N simultaneous interpretations of neural data using a fractal resonance collapse mechanism:

• Clear stimulus → collapse to ONE interpretation → LOW entropy (= certain)
• Ambiguous stimulus → maintain SUPERPOSITION → HIGH entropy (= uncertain)
• Collapse entropy = calibrated perceptual uncertainty
• <15ms inference on CPU
• Hardware agnostic (Mock, LSL, File, OpenBCI device layers)

Validation:
━━━━━━━━
• Clear stimulus entropy: ~0.006 (collapsed)
• Rubin vase entropy: ~1.373 (superposition)
• Necker cube entropy: ~1.380 (superposition)
• 100% of test cases produce valid probability distributions

Clinical Applications:
━━━━━━━━━━━━━━━━━━━
• PTSD/anxiety monitoring (hyper-collapse biomarker)
• Cognitive decline assessment (failure to collapse)
• Disorders of consciousness evaluation
• Real-time BCI safety monitoring

Provenance & IP Protection
━━━━━━━━━━━━━━━━━━━━━━━━━━
• Provisional patent filed (Claims 7-8 cover perceptual uncertainty)
• Timestamped prior art (GitHub Release + Zenodo)
• Encrypted demo available for evaluation

I'd like to schedule a brief demo to show you the technology applied to your specific use case. Our encrypted demo environment runs in <5 minutes and demonstrates the full pipeline across multiple stimulus types.

Would you be open to a 20-minute virtual meeting?

Best regards,
{SENDER_NAME}
{SENDER_EMAIL}
{SENDER_SIGNATURE}
""",
    },
    "both": {
        "subject": "Strategic Partnership Opportunity: H-ANS AI-Native Security & BCI Technology Platform",
        "body": """
Dear {contact_name},

I'm writing to introduce H-ANS Research — a novel AI architecture based on fractal resonance collapse with applications in both cybersecurity (zero-day detection) and neurotechnology (BCI perceptual uncertainty quantification).

Our technology replaces softmax-based neural networks with a mathematically principled, physics-inspired collapse mechanism that provides:

1. For Security: Zero-day network intrusion detection requiring NO training data and NO thresholds — entropy of collapse IS the anomaly score

2. For BCI: Real-time perceptual uncertainty quantification — collapse entropy directly measures how uncertain the system is about its interpretation

Both applications share the same core innovation: a complex-valued fractal mass whose imaginary part encodes principled, learned uncertainty.

We're seeking strategic partners to integrate this technology into existing platforms. Our encrypted demo environment can show both applications in <10 minutes.

Would you be open to a 20-minute discovery call?

Best regards,
{SENDER_NAME}
{SENDER_EMAIL}
{SENDER_SIGNATURE}
""",
    },
}

FOLLOW_UP_TEMPLATES = {
    "initial": {
        "subject": "Re: Partnership Opportunity — H-ANS Technology Demo",
        "body": """
Dear {contact_name},

I wanted to follow up on my previous message regarding H-ANS's zero-day detection / BCI uncertainty quantification technology.

I understand you're busy, but I truly believe this technology could be highly valuable for {company}'s platform. The ability to detect anomalies with zero training data — or quantify perceptual uncertainty in real-time — is something our current partners have told us is "the missing piece" in their security/neurotechnology stack.

Our encrypted demo takes just 5 minutes and shows:
• {demo_highlights}

If you're not the right person for this, could you please point me to the right contact at {company}?

Thank you for your time.

Best regards,
{SENDER_NAME}
{SENDER_EMAIL}
{SENDER_SIGNATURE}
""",
    },
    "second": {
        "subject": "H-ANS Technology — Quick Question",
        "body": """
Dear {contact_name},

Quick follow-up — I know inboxes are overwhelming.

We've had positive responses from several security/neurotechnology teams who've seen our encrypted demo. The key feedback has been that H-ANS's mathematical approach to uncertainty (collapse entropy) is genuinely differentiated from anything else on the market.

If {company} is not currently evaluating new technology in this space, I completely understand. But if there's any interest, I'd be happy to:

1. Send our encrypted self-running demo (no install needed, runs in 5 min)
2. Schedule a 15-minute screen share
3. Provide benchmark data for your specific use case

Either way, I appreciate your consideration.

Best regards,
{SENDER_NAME}
{SENDER_EMAIL}
{SENDER_SIGNATURE}
""",
    },
}


# ═════════════════════════════════════════════════════════════════════════════
# EMAIL GENERATION FUNCTIONS
# ═════════════════════════════════════════════════════════════════════════════

def get_target_by_id(target_id: str) -> dict:
    """Look up a target by ID."""
    for t in TARGETS:
        if t["id"] == target_id:
            return t
    return None


def get_targets_by_demo(demo_type: str = None, tier: int = None) -> list:
    """Filter targets by demo type and/or tier."""
    results = TARGETS
    if demo_type:
        results = [t for t in results if t["demo_type"] in (demo_type, "both")]
    if tier:
        results = [t for t in results if t["tier"] == tier]
    return results


def generate_email(target: dict, template_key: str = "initial", demo_type: str = None) -> dict:
    """
    Generate a fully personalized email for a target.

    Returns dict with: to, subject, body, target_id
    """
    if not demo_type:
        demo_type = target["demo_type"]

    template_group = INTRO_TEMPLATES if template_key == "initial" else FOLLOW_UP_TEMPLATES
    if template_group is INTRO_TEMPLATES:
        template = template_group.get(demo_type, template_group["zeroday"])
    else:
        template = template_group.get(template_key, template_group["initial"])

    # Personalize
    contact_name = target.get("contact_name", "Team")
    company = target["name"]

    if demo_type == "zeroday":
        demo_highlights = "frequency analysis → collapse entropy → anomaly score (3 key charts)"
    elif demo_type == "bci":
        demo_highlights = "stimulus processing → superposition → entropy vs certainty (4 stimulus types)"
    else:
        demo_highlights = "both zero-day detection + BCI perceptual uncertainty pipelines"

    body = template["body"].format(
        contact_name=contact_name,
        company=company,
        demo_highlights=demo_highlights,
        SENDER_NAME=SENDER_NAME,
        SENDER_EMAIL=SENDER_EMAIL,
        SENDER_SIGNATURE=SENDER_SIGNATURE,
    )

    subject = template["subject"]

    return {
        "to": target.get("contact_email", ""),
        "subject": subject,
        "body": body.strip(),
        "target_id": target["id"],
        "target_name": target["name"],
        "demo_type": demo_type,
    }


def save_email_as_eml(email_data: dict, output_dir: str = OUTPUT_DIR):
    """Save an email as .eml file for sending via ProtonMail."""
    os.makedirs(output_dir, exist_ok=True)

    msg = MIMEMultipart("alternative")
    msg["Subject"] = email_data["subject"]
    msg["From"] = f"{SENDER_NAME} <{SENDER_EMAIL}>"
    msg["To"] = email_data["to"]
    msg.attach(MIMEText(email_data["body"], "plain"))

    target_id = email_data["target_id"]
    safe_name = target_id.lower().replace("/", "_").replace(" ", "_")
    filename = f"{safe_name}_{email_data['demo_type']}.eml"
    filepath = os.path.join(output_dir, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"From: {SENDER_NAME} <{SENDER_EMAIL}>\n")
        f.write(f"To: {email_data['to']}\n")
        f.write(f"Subject: {email_data['subject']}\n")
        f.write(f"MIME-Version: 1.0\n")
        f.write(f"Content-Type: text/plain; charset=utf-8\n")
        f.write(f"\n")
        f.write(email_data["body"])

    print(f"  [OK] Saved: {filepath}")
    return filepath


def save_email_batch(targets: list, template_key: str = "initial", output_dir: str = OUTPUT_DIR):
    """Generate and save emails for multiple targets."""
    results = []
    for target in targets:
        email = generate_email(target, template_key)
        fpath = save_email_as_eml(email, output_dir)
        results.append({"target": target["id"], "file": fpath})
    return results


def load_campaign_db() -> dict:
    """Load the campaign tracking database."""
    if os.path.exists(CAMPAIGN_DB):
        with open(CAMPAIGN_DB, "r") as f:
            return json.load(f)
    return {"sent": [], "pending": [], "created": datetime.datetime.now().isoformat()}


def save_campaign_db(db: dict):
    """Save the campaign tracking database."""
    os.makedirs(os.path.dirname(CAMPAIGN_DB) or ".", exist_ok=True)
    with open(CAMPAIGN_DB, "w") as f:
        json.dump(db, f, indent=2)


def mark_sent(target_id: str):
    """Mark a target as sent in the campaign database."""
    db = load_campaign_db()
    now = datetime.datetime.now().isoformat()
    entry = {"target_id": target_id, "sent_at": now}
    db["sent"].append(entry)
    db["pending"] = [t for t in db["pending"] if t != target_id]
    save_campaign_db(db)
    print(f"  [OK] Marked {target_id} as sent at {now}")


def print_status():
    """Print campaign status."""
    db = load_campaign_db()
    print("\n  H-ANS Email Campaign Status")
    print("  ═══════════════════════════")
    print(f"  Sent:    {len(db.get('sent', []))}")
    print(f"  Pending: {len(db.get('pending', []))}")
    print()

    sent_ids = {s["target_id"] for s in db.get("sent", [])}
    pending_ids = set(db.get("pending", []))

    # Show all targets and their status
    print("  Status by Target:")
    for t in TARGETS:
        status = "✅ SENT" if t["id"] in sent_ids else "⏳ PENDING" if t["id"] in pending_ids else "📋 READY"
        email_ok = "📧" if t.get("contact_email") else "🔗"
        print(f"    {status} {email_ok} [{t['tier']}] {t['id']} — {t['name']} ({t['demo_type']})")

    print()


# ═════════════════════════════════════════════════════════════════════════════
# CLI
# ═════════════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="H-ANS Email Campaign System — Commercial Outreach",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python tools/email_campaign.py --list-targets
  python tools/email_campaign.py --list-targets --demo zeroday --tier 1
  python tools/email_campaign.py --draft CS-001
  python tools/email_campaign.py --draft all --demo zeroday
  python tools/email_campaign.py --draft all --demo bci --followup
  python tools/email_campaign.py --status
  python tools/email_campaign.py --mark-sent CS-001
  python tools/email_campaign.py --generate-list
        """
    )

    parser.add_argument("--list-targets", action="store_true", help="List all targets")
    parser.add_argument("--draft", help="Target ID or 'all' to generate emails")
    parser.add_argument("--demo", choices=["zeroday", "bci", "both"], help="Filter by demo type")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3, 4, 5], help="Filter by tier")
    parser.add_argument("--followup", action="store_true", help="Generate follow-up instead of initial")
    parser.add_argument("--status", action="store_true", help="Show campaign status")
    parser.add_argument("--mark-sent", help="Mark target as sent")
    parser.add_argument("--generate-list", action="store_true", help="Generate contact CSV list")
    parser.add_argument("--output", default=OUTPUT_DIR, help="Output directory for emails")

    args = parser.parse_args()

    if not any([args.list_targets, args.draft, args.status, args.mark_sent, args.generate_list]):
        parser.print_help()
        return 0

    if args.list_targets:
        targets = get_targets_by_demo(args.demo, args.tier)
        print(f"\n  H-ANS Commercial Targets ({len(targets)} found)")
        print("  ═══════════════════════════════════════════")
        print()
        for t in targets:
            tier_tag = f"[TIER {t['tier']}]"
            demo_tag = f"[{t['demo_type'].upper()}]"
            email_tag = f"📧 {t.get('contact_email', '🔗 Portal')}" if t.get('contact_email') else "🔗 Partner Portal"
            print(f"  {tier_tag} {demo_tag} {t['id']} — {t['name']}")
            print(f"         Contact: {t.get('contact_name', 'N/A')}")
            print(f"         Email:   {email_tag}")
            print(f"         URL:     {t.get('partner_url', 'N/A')}")
            print()
        return 0

    if args.generate_list:
        # Generate CSV contact list
        csv_path = os.path.join(args.output, "target_contacts.csv")
        os.makedirs(args.output, exist_ok=True)
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Tier", "Demo Type", "Contact Name", "Email", "Alt Email", "Method", "URL", "Notes"])
            for t in TARGETS:
                writer.writerow([
                    t["id"], t["name"], t["tier"], t["demo_type"],
                    t.get("contact_name", ""),
                    t.get("contact_email", ""),
                    t.get("alt_email", ""),
                    t.get("contact_method", ""),
                    t.get("partner_url", ""),
                    t.get("notes", ""),
                ])
        print(f"  [OK] CSV generated: {csv_path}")
        return 0

    if args.status:
        print_status()
        return 0

    if args.mark_sent:
        mark_sent(args.mark_sent)
        return 0

    if args.draft:
        template_key = "followup" if args.followup else "initial"
        targets = []

        if args.draft.lower() == "all":
            targets = get_targets_by_demo(args.demo, args.tier)
        else:
            target = get_target_by_id(args.draft.upper())
            if target:
                targets = [target]
            else:
                print(f"  [ERROR] Target not found: {args.draft}")
                return 1

        if not targets:
            print(f"  [ERROR] No targets matching criteria")
            return 1

        print(f"\n  Drafting {len(targets)} email(s)...")
        results = save_email_batch(targets, template_key, args.output)
        print(f"\n  Done. {len(results)} emails saved to {args.output}/")
        print(f"\n  Next step: Open each .eml file and send via ProtonMail at")
        print(f"  https://mail.proton.me (or ProtonMail Bridge for SMTP)")
        print()

        # Print email list
        print("  Files created:")
        for r in results:
            print(f"    {r['file']}")
        print()

        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
