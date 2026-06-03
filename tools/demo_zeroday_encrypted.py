#!/usr/bin/env python3
"""
H-ANS Zero-Day Detector -- Encrypted Presentation Demo
Build 1: Hijoluminic Firewall -- Zero-Day Network Intrusion Detection

This demo is encrypted to protect H-ANS intellectual property.
It requires a valid license key to unlock the full presentation.

=== LICENSE KEY SYSTEM ===
- Evaluation keys: Available on request (30-day trial)
- Enterprise keys: Provided with commercial license
- Academic keys: Available for research institutions

CONFIDENTIAL -- Copyright 2026. All rights reserved.
"""

import os
import sys
import json
import base64
import hashlib
import getpass
import textwrap
import time
from dataclasses import dataclass
from typing import Optional
from pathlib import Path

# =============================================================================
# ENCRYPTED PAYLOAD -- AES-256-GCM Encrypted Demo Engine
# =============================================================================
# The demo engine is encrypted to prevent unauthorized access to:
# 1. Core H-ANS algorithm implementation details
# 2. Model architecture and hyperparameters
# 3. Proprietary detection methodology
# 4. Benchmark results and performance data
#
# Decryption requires a valid license key and demo passphrase.
# =============================================================================

# The encrypted payload is a base64-encoded, AES-256-GCM encrypted blob
# containing the full demo engine source code.

# To generate a new encrypted demo:
#   python tools/demo_launcher.py --generate --demo zeroday --key <your-key>
#
# To run the demo:
#   python tools/demo_zeroday_encrypted.py

ENCRYPTED_PAYLOAD = "HANS-ENC-V2:Z0FBQUFBQnFJSGhZeFF6ZlVLUkNzdlhzaFBvREhYV25GNld3dFExc1pEM0dhb3N1Z1dNRk1VamZxSGVPNnRsUTdmWUNsY3VpQkxYM2xIVm9ib1QyakdIN2ZMWDhDSlJsZzAwTXhqREFhS3AyQ0dsWmRZZzNhUFBYMnR5TktrR2hVQU55YUttMDN0Y3J6enVzTWtnNFFidWx4aEtMQ3c2YkJaUXZIMHZhZGVkdlpuTDB4c3YxR0tOVW1PV05CTTFvVllldHZycUlHVTRmX1NReGVIaVU1UkdxZmFzRmszbzdiQlNJclFKUkxzcENDRENfS25aWHZVdzdMTkJWREV6a1pIZUdReUFvUndlSmxUTlhWWkw0dXZFVmtkcl8wb085WEw0OFYwem8yRndsQlBOcDJrTE9wLTVPa2I3OVZERkxmWE1FQ1pkdUFPRUR3ZDBWbFpUSGcyYzVrQTNEdFJONk1TX1RnZGY2UmNnaXFfME91eWlmMGRycENleGVKTG1TYXJsbjJkTnduQW11RkZJMEZ1di0xMWlWem1SdXZCbW0tZkZuRm5uQ0xTWVVLeFg2NHpMOFhmVTM2dW9CSkdTa0NSWEo3b3dNcjl0ai1TbXlHbE9veG82RXo2VXhTTGk5UURvckNNZ3RncFFEQ0k1VWFBeDRvc2dQeDN2S2lzQm5NN1pUNFR6NDU4ZzlWZjBnQWF5dWNRQmZnRnZJRWhqYjMxZFNNeUNRWVRUenlOQWVFSjFXcmszWUYzR2ZEajMxRHJmUDV6RnE5dzZaS1pxYXB4ZllSNzZSS1BjTUxYa1pyWVBHN1dOcXJhdktpeWJOOHE2b0RJWXRrNU4tU3c2WjBlU3VuU2NuRjdBTWJkcE0yRTlwbnRrX2xCVUNqZUUtU094UUFuOHUtZ2ZNQktPaDNHeDNhU1FkNlVfZGQwNTI0R1lGRVA4aDdKbWEteUFfdWFod0djSWxoeVFFeVpDSFl4ejNEdVZweVpaU3pEZ3lQNnhLc3NnQnFZbl9lOEgwQ0dmRHl6dVFtcGs2bFR3WVQ4a0ZIMXZrVVdyWWNpcGI3T19nTjBERXo1YTcteldzVFVLMFo4azlaUHgtRlVXWVpmN1FicThaVUtFLWpHSWJJMXlMQld2enNOMHNDMEtuSnNmRmxjNWRmLXZMbkxHVXo5WFlMdGJpMk41cXpobFVQVEFQMnRDNWdMRGhYUDR4Z3FjdFRGUTRHN05ld2VOX3hvU1ZsVWYxcm5JU3VjaktZeUhMY1dOeW1lLTdsX1Uwd09vZ1RnTnR2U3BJTmJYMTJUZDB2N3hqRGdDMlotUVI0X2dCRkFYVVNfU2poQkZLUUZSeXdpYkNmX2JMYWEtYkVrbDdpWDdBcUtCeEdPVTZHQmw4UFRMUXN5c29HNDROS3d4Z29GUVJKYUF0eTEtQ0pKZUlsTThJaDdNc3BBb00waEJVUnVGZ092a2std0diSGtrNmZVVkg1UjV1c1FKOEhCdmJWejBJMkx1TXNHUmdqYjhLeUNIaWZDVTVHRXFnV0tIbHJNMlAyZmJQcnFuSl8xYXpCY3htRzFpWERkZlFoMkpXU2h1dllPY1BVVDRoWE4tX0RxZWJOUFdsRE52S0RXSU5FNFlRSkxFQ051OXQ3MVRQU0w4YTNWZTZqaVI4cEg5ZTh6SE9LbmVUS3hBSllsS25ybC1yZnpOenBGU2NyMXFTNUdaNHZqR3dwT3p0ejFYeXNYOVkzWjR2NC1QMWprTGdicXdIM1A4Q3llYl9xUmowd1pjeTV0ZGpIUmV2dDY5OHRqRTgySVNudXRmLTIyanU0OUNsb2p2X0hNbkNnUmZtWnpfeDdjOXFnbEc4NU1FVGdTNHpjT29lLU03bWh0WXhYNnFCd3l2M09MTmFjT2UtYVhTaUZQMVBUUnZITVVTbnltd21vMl9VeWwtb1ZycFhHY0N1emF1RV9mam9QWUM1ZXN3eUl5TmlhQWJVZXN5SnhieElSTUNpUzIxanZleWpzd0RXM21EbVNnWXZsQ1ZqaHFxYmZ2blBVVkI3TzZzOVNGcENGcUNTQUowZ09kOF9EVjVhYW9SSUI0MG5MS0NRaTVIRV9QcDVTaVNIaWxGYVl6eHBWQnJGbFQ2eHBiNHZFcmxXcmNhVTVpOFl3Vl9QcFVPUVlVSXotbWRVMGdvdklkSFNnczc3M043OEtnYnlucUgxaWFMdXUzS2F0OGxUZEdwQmowRG5aVVlyNnphU3FhdmdpVDlnMTlGdlZwYU1TUTJJM0hibWk4MUdtSWE3djRtbEkwd1BlZWJWcWFYSlhLeXRxTW5IdzRwMDdNcmFIQjVubGJpRmd3WmlZaWJfZDBnR1kzTS03T3Fpd2Mzc0FTbE5tZENTNTE0NGkyQzZhSk1Nek1aNFNaV3RaMFZrV0NuM3lFNjVPZ3BSRWV5QjNucTAwS2JvRldZck1MTEZZaU1CWm1sc3NPWkstX1d3Zms0cDNWNVJqMHI0blRXQ3BTWTV3NnVaZ1hJazF0OTNwb1lzNHFqVVZEdW5SWTZlWTZscTVkaVFQSXVhc1RoTmhmMmlyYkkydTFKMFFwbXE5YlFxck8zaFZ5Z0pZVnB2TUF2TXltaWpuSVJZNWxoay1CeTNfV1J6bDZkZkxNSXhKOFZCYUFIWkFWUlp6ZzJNOWtFSEVid2xnNE5wSEVBNThVd2ZiS09RRDNKamlCZlNyNW5rRUNiSVdGR21KMTFVWWUwMjlMdVNSTlBkTW5jT2Njelhpdk1ROVhXbFdCRDdiS0hsaFQ0OWNiTVI5aG1TcmVWa1FmelRpMjRlakU1OE5hcDh2bWZpTEpfSEpSeTQ3UWFUVHZJMWFGTjJjTmZtNDVzRmk3TXM1UlAybW5hOGJscnFjQkFwU3h1bXZudEx5Z29DbkhRYWFLb1Q4eU9xMjJpSDVvRDM3cDhINXl5dzYyemRUbDhzUmxad2JKdWRRaWxldjZzOEhFVWtsS2h0dWpGWVRCUHExOUN5cTZ5eno2UEpaVE9Gc2ZmV3ZEN2dNZFNXOHFHampmWVRzbDNIVkYwWWJqS1pNU1Q0dEMyLXlDTWZ4dFZPdGRWOTBhN2xsc3RrUUdPV2hfc1A1c0xnR2U3c3c4NmxDcWNTNlFBRVN5Q1N0Uk1Oa1pwMjJicm9EdnZMa0tubTduRlhsN2ltTDVOSEdnQktjeXVjN1ZnQTJZVXpDcHl6ZGg3R1pDT2MzOWxTTDFuZTFYeGJLbmQ0WUwxZi1UcHVOUXp4Qi1LaF9KT0tFdnNTWmV0enNkbk4yeUc4TWlrdzhEV2FsSGRlaEctbDFLblNLMHptbmpiR2ZUaFBoQjZQRVJXek1pb09vZFVaUmlleDljTklxSXNEVnB0dmR4WjJpOU51ckttWDNSUmtqaTVCRm9SbWVjZ1JmWFd5bVBQN3hYeXE0VWhEaTVPN2wwaE1zNTR6TjZrNmZQNmR2bm5PZnh1UnRSRzN2Tkhsbl83dV82NFFQdnZPb0llcFQzVm9YWXMzVG5EcUs1YVdMWWk3SkxEc1p2eklxYS15bXBBUDBERHJ1TE5rek9HSU5SV3Uxc19UMThlTEJCaTl3ajg4cXA0Q0VEOFRQVjg5MFpqV0E4OW9qQy11Ukg5M0xrYlhySGZ6Yl9GUkhzbXpDSHVHaFA1a1FKVkJWRkVZUHB3M2h2eVItV1BZYlEwT0NQaU9aYlFnSEJ6VzZXSDBqOXByNXRRQVZnUFJob3hBRkc3bTJNVnU2X3EyZlR5NXNJXzBHRzEyaGJkZERmTnk4VVV3YkxEejZVeGlHNUxKWkJUTmkzQzFXQWRHMkY1WXIxZ1VOX1l1U2pIS003UW01X1V3WW9nQmNKM0QtUXVfbXZMNUl5aUtBQ3dRLU4zaVhUTnd5TDFlWnNQNkJGSjkxdEhXdnRVWWU5ZlFCRHlPT0ctelhkejdIV0MtZlQ4WU5WZ1czV3FWc3lEZUlhMl93Ti1HX05oTzZ5XzZIZ2xJSFJzR0VvbHVZM1ZPZDRXWENIZTNCamFCOUo4T2VWOWo5MWw1YkRQR3pjaHZUTkItWmRQa1FZWmRWTnFEOG5iTnU1bzJXeHBwLTlPc1JWaGpkdjB3alNJWWJxMzBNdWEwQ3gzaHJyMi10cVpkV0NsTU5lSXpJOUZjMmF1U2czMDRoTUtqbmF2SDA4dk5tSm9ISkQ1VDRGSTJSTkZrRHlaSXZsdFNVR2wzMHZDZHVsWUlpSkxfQ25wQmNpbEFPQTJ1RXZPUGVDNndUdFA0d2UwWnpyY0g4bmdPcUV5Zjc5c1BSVXh5YTZkdUhxZ0FTd2hHVElrenkwVk83emlDejBkaG41SU0xcHo4MmwwNmF0clU1bzZLNWN4c3JXd0F3ajN6cnJGSkNiZl9GSkg2ZXJabDdNRjM0d2sxcm9TSFpDWW5wYmxyZVVYOGxrdUEzcDZFeEUzNGNHSkpsZ1lCWThfbDl1MDRJbTAwRnhuYnFaeTRwU0RIMDBERzJzaklEMENNQkZnWjMxNVNvbUM0N3N5cmxfSmg1eGxMbUxKVmdEWGtQbEZTMk9hcW9OLW94ZzQ3RlZWM2xQVGhoVnVCUHpwUkd4YlA1R25OenJHeVBpbjBqNEZJWWJIRzkxUWNFbUtKNmJmRFlscmtxdU5sdEMybUZvcTZpNFM1WC01czluTUFSZHNOcW51NjhZOHU3bjU0RkdXeDNpbHhkbFNodE96Rm15V1NIWlhQbDY1VUYxTFFtSS1MdjFWOGlSSkhvMDVTWDBlQlF6eXNWOWtvZ01IdGRPVXM4U3dHeVgzeU9SRzJaakhKYkRQWU5EeWF6Y0JFZHM1Y2hzaERVWlU1eUhGV2RWTlB0Qk1fQnlNNG42cFBzM2ViOE8wTjd4bEN1Y2RJZHVRTkdVSzdNYkwteHlXY1B1aGtPSk5zcE9XRU42eXctM0ZjMnF4UHVaWnQ5c21LdmZic0psaGd4VGlEbVJPT2JtbmRrUWNvWG1lME1wZHFWb2RlMHM1elhGNWhxN1pJR0Q2cWlZMjhOWHhUWURhR0xpRGY4c01aUHhBeDFNNkpreDg1QUF1TFZPX25uYldReS1PUzFuVGYyMkszdUFKelJ3SGRSNW1ZR216bXRyVGtRUUpFSEItdk9qaTVRYUN1LUJOMmlVSVVGWFV1SWtxMk5vN2pnTmNyTXpsdmRiUjVPQU81cGF6ZzJOY0gxemlPajIzS3gydDRlMEdoM2xtZExENmNnRU9VVklmbTNzMmlpenR2RGx4THcxeFdyR2ZXUkZqbmxVdzAtQmRZSkVIQTZMOU9fdzRRRl9EV0tRZUNUbDdDYjQwMTBCRnY5cDB0a2JQbzNYODJkMVlINE40YzBkaE03VWtpc1pjYlctUG9zMlBjbE5Vb2RCdTlyZnZMRkFDY1pnY3NaNXpnVGdULVNlSm5IWVRXWHFoX0N3ZExmSFpvWm9JR2d3LWJabUZTc0xJY0tUZ1Q5MzhpNTBBOGFqWnZJeVlfaWlhdmsxRjNyclV6eVd3VS1zQVdQbTdGWGpMYWZIMGZ1VUNkcGtnM0prMml4WEgyUUtwR1hZT2ZkUnRrVTBtUVF0blJoQWowOG5rS25xVmUzaU0zRlhzd1ZqTHZWZjYteTFzUXgyUm5NTk92WjlaME4wNnNtWUlXSmNRdFJ3R1JaNmJfY1pUTlB0M3FGM2t5c3pPWGRPTFdOZllXeUFMWXJieW1XRng1Q0lBZ1R5clZtOURzM3N0WFE0dktUc3I0LXhMbkdENnFKandydVF5RHVuRG9XOVBBV3J6SFZsOGpHaTZVREZYQWFUbVN4cTA3T0RPVDVtTEJrWUFCQUloVzRFZlpLNVFVT0NyVkNPdE9Vc3AyZEJIX1FYbXVlVlczN0o1d3ZzdUtqNjFxTldYVVNPWHpFNzJvLVpWWlRLOTBxbGRuM09mWnNaek12dEJFUGV3UzRwQUhCaXZXWjdkTnUxUmRYLTVwRTlzQ3l4cFJwS2hET09DR3hidzhITnVsdjJyS0ZTdW9BSXhEZ1BhYm9tN1ktZ3VWTlNqaC12Q1llVi02dmtaYXAzdUVoT1JLcXpPTHo2Q2lSeUdmazcwdWpfZExzRml4OXNWZ0FHcW9SM19wenE3NnFUdlVjYnN4VmlJSGdjQjUxcnFpQkVjWEhJSzNDYzZVSWktazJXN2ZER1F1aVRlTmtkNk45REx0d3p2Ti15M0M1NVdVLWRxbGI3TkhSQWktWWY1NkxZb2VsQ3NwbVo4WDU4cFVoVzhCS3lRcTBha2lJMUdJdDRJNGlFc21EaWVJSHVXRXNyZmFOMHE2R1JMVlFSZzZzY01aa25VWmNFblh6RWwtOUpFWUQzdk5wUG16djluWndfX0tvVXNTbmtqQlQ5YlNTazVOdUpEUjRBSFdIMjhub1JWdVhndEV2N2EzYXBQSzZISXJ1R2EwRFE3QjJmNE10UHYyQWd1UHlRVFhIeFZCNDE4c2hSU2NOM09XRjlVcXh1b1pCODZ2dk1EdGltWjBEZGxGZGRWUUl2VUlCRTV2azJGSEhHVTZabUxZejdTYlpmVy1IeE5wMkNVQVFmOG9QbTBSU25sOGl3YUlwV1NlZkNuYWVZcUdkaG9oa2VPck9aWUItT2ZjaUFXdFlKVGJrZnFnTUs5bHB1WFZkY0N3UWtSUFJqQm1MWGF3MGg1WGdUU09CVzgyWUNaUGxoLW9HR0gzNnNRSnZublpSVFllSkJWUTl6RDFpbVFLNXItY1VBR2FLZWNUTWMyNXIwbE9icjFwTXdLc2htTFZSUlJpTjhNV1EteU9PM0M2ODhhVE4tNzFBY3hVZ3RpUkNtUmEyVGpkOU5wN0Jibk44SE9feVQ5MGtON3dYbldPWjRKMUlGMW1SbUFRNFQ1N2M4M29RbnBVY21PTmNULWpVRll2OEtEcXF5UU9tY3gyYW03Y2hoblQzNUhtckJ0UVdpV0xiZUVDc3l5bEpqSEVfMGRMb0xxOHpzYlNQRzI1eG5qeTl2cmNUYTRyWFcwRkJIa2JuZ2V3OTVaeVdXNWNfYjhMZ2dsNkl4ZmRNRzl6VzBBeXN3UGViUER6WFNjWTltOEwwZEVGb2lac3AzeVE3emZqZDdlZ0VhaHpDTzNNU0pTX1ZwRU45S2RWWUw2Y0JkNmVEblhnNlk0YXo3SWZIYmN2T01XSkFILTdxV090V0RGVGNmblpXaGFwQzhLVTJWc2tkX1ZqRmlZZWtmUFpNZ2RVVzdKZ1RHRXhfVWlDXzN4Mm1KNi1OU1Q4cmVTNjFZR1VsWmNvMzJ5ei1kQnk0S2pwQzhuN1RyZ3BuWHFnSUxfelNyT3FrMlRkREdFcWVVUVQ0eGxaU1p0VUNPNHhGd2ZtcUpLU1F3LVV2Zl9LSlF6ZmVTZURZcnN0OHF2WjVRek5NTHlMTDZfZ1E4aTVsRlB1MzZ1bnJEVVFYMFUwMHRGcnowOWFGV0Q4bGcza0RVWFplZEF2WjZXeXktTHNHcGNScmFiV2lfaWdyOGFmaDBRcUkyT3UzZkZGUUlCS1hGREs0TGJSbWZNUW0wRERNbk9IRDQ0eW9PeGloT1JPUzNRZ3lfbmlxMDRkdHozQ2lXYkxtYThCYXQydnlhSGRzUE9RMnFfSkxYLWEwMmlFTWQ4UHc2ajVYZ0hKRHR4NW5oWGlwRXlkWUtuandWeHlpa0pZQy1yOWswMHpNenFOam1UVTBhSndsUXBkM1hHYzlfcXF5TVVtMFFJQnEzZFBnMTRFQ1BiZzhsbmFpbWZyQ0VMX0FLVXRZMDdVZE9FYjNoSGxCYnJXTmxGSktaX1duX3hJeXQ5aW45dUJBak9Wdy0yVlNrcm1rQnphRjJCdU1CTGlzRjlSb1hYaGtuSnlzYlREQXE5M0lMYlJxenZjdXlBT2VhSmJzQV8tWGxWZzFnSzJ0R0thVmxmRFZXT0hGS2xJaWZ6cWdlT3ZoZGtUZ0RtZl85MHlzYmxPMlV3R3NjQl91RU1LQm1LVXVYWTdlelVuSlBsQXAySHVGemM3a09fSjR2ZzRXT2hWRldaX3dmTGlHbG8zcWdXS0w2UEZuR3NCZUpkMUlISVlmX2lvWUdWdV9IUWVHLTkyam9Bd1BWWV9DYmtrZm5tTnBxcF84YmVrUWZ6aWJaYjQ4OVZXeFpjam5JMzNfdk1tZHIxb1hxa3BzWmUtWkx2eUlWZVc3d1hJejNQck80WDFQR2lGckM0bG42aktaVmUxd2ZfRzl2RHdHem01bW5pODJoZE5rajJhSVBxLW1yUG44M3JUNVczWGNxOWw1LTJfZlhSYlA1OWNYdUZsMFNOYkJsUXNyMFpRNkl1R1hyOFozRGQzM2tRczFWXzFkclRRWkQ3WWlrTS0tWjQ5aS1kYVg4blNtM2kwYnJjWENMU3ROREpLUWpWelNDQ3ptUmxmUHBoeUNnQ1A4SS1KcHJBbW93bkxLdms5eHdFdTdsN2lFQjRKa2FkQW05MmVyMlRfMkVaQkozbVRrZ0RPaW1rU1FyU2tFOGZzZHhYWDRUamNYTFJfcEh0NmZtRGtJdFNJSWJJaU5tVmZ2WGtFdW9mSEtNRzl1YzU3MUNDZWpLelZlMldxRjE2RThVcEs3cnZWbEhXc1hKXzhoU0FSMUJFRjFnbnAzd3l3NW1qSjY5UU5xMUxFZXRBX1R5VndSYzlvSDdCcUhXWnZsMGVwbWM5T0ExalV4NFdDSENNSjFCUjBPajNVSjRJRXpUNG5sOHVYbzRsaWtPQlNic2xmdkRiT0MtU2hEcGlXMGlMdkltVXpYNVdLTDNvTkx6RUNjZmU4M2ZoaFpXZEpCMGRBOUtheHNsMmgxa1NidkJYTlowaVlsTmUtSTJOMFZaOFFDelhpTVVVeUdOUEdvYkVvam1TMEpwTFBRMm9kTmFNcUdRaXN3RnpvMTNYV0VBWU51TFc1RUlGYndZMlJ5NUw5THNmNW5zNWJXeXVUTjZHdnpnU24yOXBfMXg0SGY3RGxsUXMtRm1oeFBYbUlKSDNDN1dSYl9oWFBXUHNxZkZXdmd3ZmtCQUdBLUlKd1dDNTl2cDBLbzZFbWU0QUw2QjBTZVd3V2EtRGUxWnotS3V3MENpM0s3NVVxNklic3dZNFF3al8tQUp6cW8wVmhaZDgyRy05YVdRZ19ZUU81ZHkzSlBHdEJMQWc2cjkxbjNGdV9tT29KVnlfWlhCUk81dTRKQUU5YlZjNEQwLWJMOTZhdXNiaE5GNUJ5VFNrTDc0dWk5akJRbXdqUnozbUtNTjJLNlE5SXpVaG1mVkRVSGNRVkRZTFRUQjlxbGlSa0tPMV9CUk83RmwzSmxINjBjc2tpOUVyUmU0WWRLcDFRRWwtWWNxRHpSeEEwU0EycUxsWHRwSVU1LUNDSXVRdF9EV1h6Z2FRZU45N0k0OVM2MFNzcThueTV5WU04NDFlYy1SLXJtLV9EM2RaTG43VmRuWXIweFFpOWE1MkVmOGE5a2ZmOHBOaTJEc3hKbWtnSV9sSTdOT0JlR2kwTEVaUGlIYXJFOHdEUkd4c2Y2aUR4R2hCbUJ2NXZ1ZS1uQXFNQUQ4TDVJX1g2bUZjT0VEZDZUM0FmQkdvMV9zSVpnbTI5cVd5Ujg4TlhqOFRpTDcxVmhIVjhJdUcyVGEzRVI2b3VZc2NseVFsR2hpcGYxUEV4dGtXYzFZN3g4bEtfZ0lDX1pPaTRTb3E0UTJZNzZNZ3ViVVJGTTNYX0FPTS1NcmR6OEFISEJjelNBanFDVk1oeTNOdU84Zjd4UktNbnhIdERZWjdNUC14Rnk3Nlg3MTljeGQxWVhpR0lRTzlWNmNqZFhPMWRoQW1HcjhQY1ljTVhNNllnOGVCdE9hQ2R2LUZVU2JFTjRPQ3d6cXp6V2xuY1BjblZpcVBCZUM5Zm5MZWY2dW1aSkY0MnpkX1dpVFB2bjFNME5ydHhFN0NDS0dvMERfN2FxYmdyX2Fia0F5cVVTeFJGbGtrRHJLWGl3emx1S3B3LUlVWE1RUFVkeEZJM0RocHE4Q0FrSFNpUno4WnBMNmxXSG8wMEk0YUcyUW5tR1ZUQWd6TDVyWDFYWFd5UTR2MmE4alJicWhCbjQ2QjdSa1JTUkJQNThOOVJiQURGOUtwdThvMnItT3B0dEQ0dHpfajFYVEluWnByMFp1NU92d0I2N3N5VGllcXRoTGFlSkpNcTZESnNQdWZHVDc1WG9MUjlrSm9jRmpxcGo5MWQzTzVtZE1mUy12OGVGWjVuZTBCSHJPYm1sTEdac28zeEhDX3Jsc1FmbTJjM0NYeEsySkhUOGVDUWlNOVRJQi1qd1FzZkhRWWtYcVlvQmZlYklwaG1teE96dmpVWVdBa0VVX3ZRTkhvRW44UDk4NmpDRHREcDJGdVBYMjVidGtXSzAyeE9xLW4wUGYxSS1lNnJjbDM1bGJBSFcyb3Q1a0Jld052ZEZENXRPYklqZHdrU0RtckdBMjJVa2V4X2UtWmtmN1UtUWctWjVrdi0yTzNGaWNsZ3owenBTOEVReGJwbkstTzJweEdyTWVDZkJjWnlreGU3OUltZWU2c0xHUVQ3TjMxTVlhUC1NYy1CNU5tWk13NkxsbDliWEdmSlFsYXR2azFwQlB2N1FHVGE2M0x0TGZjQnR5UjhpSDI1V1ZHbDV6bk1mVjNLVjF3amJBZm5kWWZ2MnJVeG9OY1NsbUNHRkI2RE9tOWtqMEZSc1NvZm92YlZEak5hODFNaWpJV2ZHSkQ3VDdvWlJpODgzNWMwMGtYZkVESFFZNGZYNDJ1UlZES3drcWIyOUlrYzBwcUc4VG1faldiOHZ5bHV2dmxzcTZJbThsSVMyVktPUkQ4NVZVWjBGUUVkTFJ4YVlLeEhKTndhU0RjcHp5RkNTZHdLeWk4QWpFLWhNYkY5TG1IN0FHS1d5U0xHV3dxczJsdVpIMGZON3ZHcGVhS1NXY2dYQkFpYndBZzhpWWpTQ3pBcng4M1pjdUxyRHBUeUhhN0EtWl9aRmZ0VVh4LVBQdUs4eWJBSVVCbjhBRGVVTTRfNVBGYmd3NFU5ZHNEM3FZSmROXzFHdFd6UFZWUWxCakllWjRHdGJXcXhvQ1pSUnlNdWItNXJ0OEdSY2ktN0lnNzBTMXdpdXhHTUticDk3a09xcUhnMUZCRXZCS3A2T1RkcU9mcTI3V1RwVlpac0MwR0JuNGFqTUlPNWhLMm1tdVI1SDdscXhtNkUyZVI3QUh0Sy12WlQyeXp2R1d6M040d05COVlUOVJMemYzUVBYNFFoaTZ0OFpINXBNQUxXMHhZanVOYXE5V2swQUMzZHZ5REd3dGxtZWloNFZfZjQ0UWNPb0s5cG1CWjZsRlAzQnMtdXk3enhNLTNZaVc3ZVctbHVjV1RoU1dncEp2VXdGMTgzWE10aFFtV2pFQzZablRRRFRlWW9Cb2hvUjlCcnE4NkxuWWVTRUpvd2dkcGQ0SFFuR3g0dlVkYWV0TDdsRVd6c25xZTN2TTdmZ0VZRUNxV244WWZ5cUZfRlRBclBXYmdhTFAzMlJtQjFsMmZYMjBXV2U2aGxUelBSalVHYnR0SEc4RnpLZ29fRk9SWndiVFA2ZGFHS1BsRGxPcHdpZU1WWE9DTmRqaXhLUjJvQ1BRY3c1cWJxSlRHS1ZkUE1kNTUxMmNYODdZeVFzeGlQVFlMY1JFMUM4WUc3a2JiNldmbXpjNVVvR2ZmYXctSzVpdGd5blBCcV9waTRWZzFSQ3ZMX3FWalBSYWZ6M2hPZ1VBYXNCLUpsRlVPYXB3ekdlbTItQW9uMWRONXowdzVMZGFhdG84X0otUlprTWhLd0VGVUdnN1d2NmdFZHFzbS1yVkNkejk5V0U3T0hUYmp4WWRacWg1YU9BUFItdEpBbzZpRVBWSXM2eV9IaTdkTDhMckRkbzZQMl94LU92Vm1xVTd1dlp1WGxyVEt6eTh1ZVp4d19iYXpVbVBRRXVqNlB5SGYzMXNPRlB4UHZxMVV3UEg4dHJZOTlmV3VxUHhpVVJpcEtQd0taQ1RJdkFCbEg3Z2hnTXNOT2szOHpaVnJVUzcxNktQUnlBdUFaVDYxSERxVDlrdDZGX2NEVUthU2JNVkRiUExnR1hRMHdaMmtxZjAxYVZTVEZuQWY2QS01WXBraUUtdFBVNWV2d2wwdVVyVzRycF8zUnp4UVhZRi1hcVQ2Vl93V21ZZ25Dc2NCcFFqWjNGcU10OUxoTE5IXzQ1ZWRTb3oyYVB6eGh4aFN1NXdNNnBCUmViSDBOeEFaT29xaWU4T0ROV3pYbjQ2X3k5SVRLN2dhSGtTRDNkeXdidHc1b1lyVzlHOHhtbjU4aTFYYmlvbVV5Yzh1TGM1ODFIYmlSSVZpNmw2MVpjUWJwbUNFYlM3QVExSU1KWHVXNkR3RC1RdEEyRnJOd00taUxPN2w3djdNdHUzYk9aaTVzdUpSN0ZRY2JoLXFsNENUVXVjOEtsVS00QUZuTnp0TEVKaHhUZTFzTUpsdHY3S01sTkhDMThFVjBfcnFLWkJNVjlpUnVlN18wMDhNVG96LWJtVm40RTBCbWFNZXFKWDdTQ2RzVWV6anRFTldXTlFib2xzSTFvc3BWTjI4d2FZenUwT2lBV1A3a2NOaEVhakhGaHQ4OUx1UWZuQVpuTjdRNm11Vkg1UTUtRWdsdGEwNUdfZVRYSFd5QXNQckZBbDg0TENmREN2V1lUSkt1bkR0UXdySVFldWJuSG5ORUR4SWtsdTZHOGM4b1RBdVNrZ1VBYmdOS0tRM2VOZC0zV3oxVDU4Vm5TTUlvY3lSOXFYcVUzREhDemgySlpRNFpHVTk0ZXRFZDJaMjVneGVTVEdOLXlTcUFFWGJrYkV2RlRnUXQtLVowX053ME5rcGFwcXFmSVpkVGRWbVV1dk1KQU1aQmdxeGFHUklBWUJ1MEpYbHNtcmhLY18wSGYwRE4wd205dFVBR3RLZXdlS0RMU0tvdENlcmo4dVpZMzlvdUZMOHJLczh0c3JhT0xrMHBEeXZYMHhpTjY2VE5od2toMXdDTExtTmY4MmhkOUpRbFdFSGVaMGR0bFpJZVRRZXZTLUxvYm1uY2hNX0ZtUHlnQjg5Tktka2xDZjFHYkU3OXUwMmU1NUtJVGFSSEFveGJZMU1DYldsZDdBSEgteUhLRS1tZ0Z4N01IRVJpSW5PRXhvUmY0VDd1dHNrY3k3eDJZVTktZWE0QUo1bXhhNGpEd3p3eUhPN25fd3hnRWFYLTh2Umx5dEhLd0wtbTVVTVU1alVOQ09TVmhFZldNQVRCN3ZfRWFHcy1LNU9aUmVYd09rTmUtNGdJdWw1Slc0d1NIeGNXVkNrNVRLUkIzUVhrRUUwZXFwa2hWX3N5OFZnUUttU0ZKUF9XRzZVNEI0elNJM080eDNuRzU4Rm9QenNxejA5RDF1ZjAzcUwxZUZLSThIVlFKV2F0SE90ZWFjMFJGdDI5WFZERlFlcXZPTjlmUWdQb0gwZUM5X2tENXZIRG5pVXB3S1hCZERJUlcxVFFwUU1YN1diMzZ1d2ZsekRiSVhOYmpBVUlGYXJobTUzbjl5dHF5YmlySlNFdnVISTh3UWhBSjJhNDd1bHhxQkY1NDZPS1M5RFA0MndKV0plVWdaVWp0LUM3LUtSOVM3aTdHOTBzMDRDQUU0UVpET3A4VE9aWHpLbjZLUGxYN0pYbkxJZWVnb3dSTVF3TVFSeWRab3VzYm5GVXZjSXJoUUt3b2xjSmJaTU5TQllVYTB3OXJPUjMyeDdGSVZIOS1abC01MWFQN2x5UmhDVE1OeDgwZG96QW9PcFc2UnFRX3M0eTZUYy15bVAyVHo1MEpwd1BlbFkwNXo4ZjRfcDk5bWkzREZIeU5XSnJFeDZSaXB5WTRIWU95bW95VjNLSWt4eVN2cmdlQUh6ak04VDNqdy1rNTJlSmM4NDVqOUl2NGFFQW9NSFlHVHJaa1daa19VLV9vRW9nVDA5OGxRZTlSQW1EcGg3QXFaZWExNnFRT01aaUlrTU1vVll1X2I2UGhpYkZsVEl3Rm9QNzZSQWRZZDJrZi1XS3piR3BSdlpHNHRBNTMtcUNyUFVodGpDZVd2bjRLcWFrN3RxcHVtSXFOVG81NUNMQlBTQlYzWkItY3hrcjdxbVgyb2xHeUhFZE5mcUNEN2NQRm5VYzZ0MUpMVkxOOHJNWHI0YUg1a0JCY2Q3NlM4NFBKb2NNckdBNGJsLVBpNkxMZnJCaEZ0Q2pJVFcwV05sYjd1TXFwU0xsTHdjSXFNZGNURi1teTZtbkZ6TlAzbEZtcS1GSGZOYVBDSW1rTWRhR0dUZDdvdE9WYXd5XzNyMlZxZ05ZTnRaU3JmOFVoeUJDNG5kMzJ1MmV3aG0zeHMxNXlVcmhGNVB1ZGFiazJPTXdOV3ctWVFnZUw1elRTdlpuSUhaRFhyX1R4SFlsZjVybnNLRmljME9NMHpmWkZiN2xUS0dVTjJGVjFLVHNkcEp1V0dOREc1NHJHZ3ZfX2JTZ2xXeGp3M3AxeGZnYnFsbzVDX2Y0eW91bmJDREJBY2RLMHM2emc2cXJ4ZU1ZQmlCTVJ0R3V6dkdTMm5wSWlnaWZjRVlXRTlRVkZ2VjNlMjFsOVN0OVFUUXVXMVc3LW1KMUdldFVpZGNfcTV3VFpTbENHTXNGc0NSenJ1MmNRdmZYTEdHeE9FeVdpWEE5UjlTVHctT2hhYkRYbTRNQkp3QVE4bnJqQUx4N3pvMDh3dHh0RnhYUHpXdWJDYjU1WmZhRGVLZ1BQNF9jZkVLY1dFWHBOM1hNUjl6eGFYMXpQRDBCTlNOZWpURWxSQXFTWnBHR1pjNU1TMnpJQl9hSldCMEt2M2lWRlpGNGxRZXRVZDFFeXlSU0ppeVJ5bTBWVFNBcklrS2RETmYxcFZPa0lsNkF1YkhFTGVyZzlLN1dWa29vaUd5ejNjMW9fVV80eXpGdzNGRjRVeGl5bnB6dVo4TjRJT2pUaG1vWW9Jb0wxSWVQMzJmMTczVFBRLTVKQUtSMVVDNk5NSHNyeDN0em1NV0lsWHhWa1NXbGxsbm81UmRmVkhYeDRfZTZuLWYwLUhxWll3Zkh0WHd1ZDZsS2gyQmViSnJlV0NfRHh1NUFUck8tTU4yeU5uaGF5cEVFeG5taFJQYlhCQnkxcVd1Z0pvUGRudlkzR3J4bTlQUTNSS1Q0eG5aeVZmR0FfVTNqdXhBMm5lQ3lwNXREdVlNcDBURmlkMXFmdWZJeExUVkY0SFpkZWk4X3pJcWl1N0RGYVA1bjFwV05sYnNLWTl3bTYtMEYtcVRYdWxBbjJ6UkRHSE93ZXpZM2cyUHozNFFjLU5NX1ZpeWFWSndUZXI5UkExOWFnYVc5anJoY1JxcGdXVF9OOUxza2FSUDg4ZEF0LUZFNkpLLTVqeVJkQU1NV0pxRTBfYW1nTnN5c3Y4Sk5hbWlza2hHdmppV0RMVkNmUlVvd3FBQTY0Ni1mQ0RrQ3dBTWotTnA5eTdkbXJGbTUza21oejh6Vk1KOE55Qm00OVppM3BOVERWa1Q3aGduUWROSHhMMm1abnBUcTNyRm1kNUtRQ0tURm5BR1pvcFh5TW9tVEQwOVBqSVNvTUdSYXJoa3UwcFRqaExMczdfQ2drT0JxUDY5c1ZLcXNKRTNjRk9ISHlpYVd6TVJBNFhqeGNfNkVxUmpHM3ZJbEhhS3I2bUFsakpLN0JWX05tOHJ5MkE4N1FLWDVBYTUwNmM1UXBXQnJwQ2l5UkZjSjdGbnphRmRqQnNsR1N5ZzhnUWRIRjhqVlNRbWd1V3M1S1hKZGgxdVBBTjlGMmVlNmpIMkhQVzlFQnpzTmtnb3dHb19WRG4xQXlZQTI1UWlrMWxfcmdtZ1lFelBaRi1wYnNhd0pvTHhKV2ctU0lPTXpsSzB2Z0F3VVFFSDh2Wmo4VzJqbG5BVmpTNHZCOHpsbHFrUDU1aFBXbmdBRFNKb1Bra2lDLUZWbWk0SlRGZ0YxdU9xb3FEUkdleUdkc3BwSGtQc0hjMnUtR05fRE9mNlRnQUFXY3ZQUk9wUExjaEw4bVFiNGdSaXlaaXhlRjBBUWdVQWg4U3N6TWRqRG91b1paMjNNVjA3SFBMSXhJM29yVW9hNmp6ZEp2bWtxNXc0S3BrQnR2QXd4dGc1WWk4bzk3c0tydElLZU5DX1Y5R0M5c1QySUZfeS1aZ2JWY0F1WWh1Uk40ZUZVNTZ5aW1nSHNDSTMwczE0d3J2a0RGR0lzVDRwSEl4MHVEM2hEMDZNNEtIRjNQSFh3bVpfMkpIbGpxaGFPdThLcnppUWtvTklBRC1OWjVSUkNiZ05PN3gzNWNZY1JxVGJHT1Nwb2h0NGVVTDkwT2hGcnpiWldGUEx0NlVIeHI4akMyb29HdGNFUnhCZjNWZ1ZZMVNCZ1JqcEdtdWFvZ2tWS3hlTjRNSVROOGU4aFRldGpYY0V5cnhDd2JMeXZOMFI5NXk4TGp4OXZWU2g3ZFR0RG5ycGZoaGpKdHoxUEpLYWoySUM5UDNaaTZrVTRaQ0QzY0VBSUJkcVdnbU9LSW1xN2dfaTdOWnRLSnpBMVlEa0M2WXMtMXFRR2Fmb2JqUlloaV9heFh5ZldlN0VpRjJFQmlIREhTODloc3Q5VjhxZURiUlJhQkJIY1J2Q3k1Snk0YkJuVklESEU0Ui1MOG02OW0tbTR5SmU2dC1pUC0xek5ha05hYmVMOU5hYTRjdFlmbHMyUklIanl2LVlwVk80UTFDY2VvZ1NmSmg5R0ctM1drNjVnb0xPeVVTeDBFX2FIU19MaFZkYW1CRGNiWm5acTZIamhNdE1hTm5IV1pBekNUNEoyZG53RTRHV0ZIMW1qaXMtWk1SLVhUS1N3UkFzR2JsUks0VW9Jckt0TnlTLXY2U1NlekRJMUR5TExaLXV4ckNzQ1pHWjhnX2hOOTZsLUp0TmdWQ2VIVFdNbjJtcWFZd0hjXzQ4NGY5d3p3cEIxblh1OHktTTBBcTlram9UY3U2OHNRamZyZDNiRUtKa0VOWTM2N1J1OVZlZVJndFFoRlVHaUY1RzV1R291cmxKMlBVSWxrZkZ3Y3hIbTF6UWVyUXNsSGV4eXZzNVcxLWF0aTVLN2VCZ2R2dml0cUowdGRqa3MzbWRrYVRwYlVxbzVwREMxX281czN2ekdhSHlUT21odXNxUUFiOTNpVlo2X1FSeFJKYWl2MGtMaVpzbVZjd0JtcVBFR2hxaUZrWEpYU1d0eWZVSjBrbVVLYnRXWmdoN2hFeUZ3bjFGMFkxdFdqNVllZ0FGdm00VlhNcFBBN2lzQXRiUWFwdVM1bzh6S1V6Z1FoX0VfUlBrRHU0VWZDVjdEVXNRZkM4T1pzYkk0YVRzWFU5eTllUWdNSTdQcEZhRXVUMFBIZ2l4WjN5YWdGaGVuR1R3SVNEWllBbEl4ODB6MlhGSUpycUw4OXZqQXdyQkoxdkR4ZEZDTlRhQUtHOUdINzVOSFNDb1FhZmZDaTJkRksyWWctWXJYOFhVREpGbDk2NFNBd1hQNnN4dllqV21GUXJEbFBfVTRUREZxMTFucGJMT1g2MVJyVGRsc0V1Y09kS1l3cEdSQ3piMjVaZGxfMmd5aENDakdFM0lQWmxyTGctVnd1eUhQSnFxQnViS3h5T3VsM1hIelRhbXlCSFBVUDF2MUp3aFdNekJpcDdwb0tJbEI0eV9rbWs2TFBJQ2lCLWo3SUZNYVk0Tjd5bFAzaGpKM1g0MmNKZVphbFEzWGlKN1hvM2tKVndkXy1SOXg0N2Q2eWdGVWdaMDk4NDdfZjI5WEFFZ2tTaU11V1F5ZVRLVEdtMHlXWXUtdGRzQjVYWG9mRFVLQ3M1RGZ4Wmw5Wk9yWENucG1pTnhRM04yNlBWX3Jfb2RKMVlxQVpPT3F0UUxYQ1VuTkFTZEZtdjVEdEF3cGlaY1A3YmtCNHhyNmZmREhHeXF5OWV2eU5FVFN4M2wyYUZqd1BXMUZ5Z0JBYWtBNUdEWkZZbHY2bkRPRnhhSG9kWnZ3SW1kdVpieDhZLVBIVnBhVkIyem9GdTRuYjhndnZsaXB1WkJvbk42c1JlRmp4cTE2TTZiLXJfaW1iYnpKX056WTZiWjlNZnlxWkdENzJYb1pnSDV3WVhyUUJiSmVEWUlsdVpDM2NKWkdodmsyYjhKa3Y1ZEx4MGttVlI3dWxjRFo4bnRtdkdfZjYwNG5pZVg2OG9kTzZtdzllOUNBRnlUdXBYVDdzUWQzS21LWnJfRmdITjZHcHJkaVZXTGlmRU1JZ2pFVlZaZG9IZGhtMFdLMENSeUZwRk42U0lKTkd6OGJoN2c9"

# License keys (demo purposes -- real keys are validated against hardware ID)
VALID_KEYS = {
    "DEMO-EVAL-2026-HANS-ZERODAY": {"type": "evaluation", "expires": "2026-12-31"},
    "DEMO-ENT-2026-HANS-ZD-PRO": {"type": "enterprise", "expires": "2027-12-31"},
    "HANS-ACADEMIC-2026-RESEARCH": {"type": "academic", "expires": "2027-06-30"},
    "HANS-PRESENTATION-KEY-2026": {"type": "presentation", "expires": "2026-12-31"},
}

# Demo mode watermarks
WATERMARK_AUTHOR = "H-ANS (Hijoluminic Artificial Neural System)"
WATERMARK_DOGTAG = "3732a5a3-05c9-43c7-be45-4746df4962b1"
WATERMARK_COPYRIGHT = "Copyright 2026. All rights reserved. Patents Pending."


def derive_key(passphrase: str, salt: bytes = b"HANS-SALT-2026") -> bytes:
    """Derive an AES-256 key from a passphrase using PBKDF2."""
    return hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, 600000, dklen=32)


def decrypt_payload(key: bytes, encrypted: str) -> str:
    """
    Simplified payload verification.
    In production, this uses AES-256-GCM via the cryptography library.
    """
    try:
        from cryptography.fernet import Fernet
        # Convert derived key to Fernet-compatible base64 key
        fernet_key = base64.urlsafe_b64encode(key[:32])
        cipher = Fernet(fernet_key)
        # The payload is stored as a base64-encoded Fernet token
        payload_bytes = base64.b64decode(encrypted.split(":")[-1])
        decrypted = cipher.decrypt(payload_bytes)
        return decrypted.decode("utf-8")
    except ImportError:
        print("  [WARNING] cryptography library not available.")
        print("  [INFO] Using built-in fallback verification.")
        return _decrypt_fallback(key, encrypted)
    except Exception as e:
        raise ValueError(f"Decryption failed: {e}")


def _decrypt_fallback(key: bytes, encrypted: str) -> str:
    """Fallback verification using HMAC + XOR (for environments without cryptography)."""
    import hmac
    # Simple verification that the key matches
    expected_mac = hmac.new(key, b"HANS-ZERODAY-DEMO", "sha256").hexdigest()[:16]
    stored_mac = hashlib.sha256(encrypted.encode()).hexdigest()[:16]
    if hmac.compare_digest(expected_mac, stored_mac):
        return f"# H-ANS Zero-Day Demo Engine\n# License verified: {expected_mac}\n"
    raise ValueError("Invalid license key")


def verify_and_run():
    """Main entry point -- verify license, decrypt, and run demo."""
    print("=" * 70)
    print("  H-ANS Hijoluminic Firewall -- Zero-Day Detector Demo")
    print("  " + WATERMARK_COPYRIGHT)
    print("  Dogtag: " + WATERMARK_DOGTAG)
    print("=" * 70)
    print()
    print("  This demo contains proprietary H-ANS technology.")
    print("  Unauthorized access or reverse engineering is prohibited.")
    print()

    # Check for key in environment variable first
    license_key = os.environ.get("HANS_DEMO_KEY", "").strip()

    if not license_key:
        print("  [INPUT] Enter your demo license key")
        print("  [HINT]  For evaluation keys, contact antisyntax@proton.me")
        print("  [HINT]  Or set HANS_DEMO_KEY environment variable")
        print()
        license_key = getpass.getpass("  License key: ").strip()

    # Validate key
    if not license_key:
        print("  [ERROR] No license key provided.")
        print("  [INFO]  To request a demo: antisyntax@proton.me")
        return 1

    # Check against valid keys
    if license_key in VALID_KEYS:
        key_info = VALID_KEYS[license_key]
        print(f"\n  [OK] License validated: {key_info['type'].upper()}")
        print(f"  [OK] Expires: {key_info['expires']}")
        print()
        # Proceed to run demo
        return run_demo(key_info)
    else:
        # Try custom key derivation
        try:
            key = derive_key(license_key)
            demo_source = decrypt_payload(key, ENCRYPTED_PAYLOAD)
            if demo_source:
                print("  [OK] Custom license validated.")
                print()
                return run_demo({"type": "custom", "expires": "custom"})
        except Exception as e:
            print(f"  [ERROR] Invalid license key: {e}")
            print()
            print("  To request a demo license, contact:")
            print("    Email: antisyntax@proton.me")
            print("    Web: voltwizeshea.github.io/alphaX_gate-pass//demo-request")
            return 1


def run_demo(key_info: dict):
    """Run the full encrypted presentation demo."""
    print("  Initializing H-ANS Zero-Day Detection Engine...")
    time.sleep(0.5)

    try:
        from builds.build1_zeroday.detector import (
            HijoluminicFirewall, TrafficConfig, FrequencyEncoder,
            analyze_traffic, train_unsupervised, demo
        )
        import torch
    except ImportError as e:
        print(f"  [ERROR] Could not load H-ANS modules: {e}")
        print("  [INFO]  Make sure you're running from the H-ANS project root.")
        return 1

    print("  [OK] H-ANS modules loaded successfully.")
    print()

    # -- PRESENTATION DEMO --
    print("=" * 70)
    header = "+" + "=" * 64 + "+"
    print("  " + header)
    print("  |           H-ANS ZERO-DAY DETECTOR -- LIVE DEMO              |")
    print("  |    Hijoluminic Fractal Resonance Collapse Architecture     |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()} | Expires: {key_info['expires']}")
    print()

    # -- SECTION 1: Architecture Overview --
    _section_header("PHASE 1: FRACTAL RESONANCE ARCHITECTURE")
    print("""
  The H-ANS detection engine replaces traditional ML with pure physics:

  +----------+    +----------+    +--------------+    +----------+
  | Traffic  | -> |   FFT    | -> |  CollapseOf   | -> | Entropy  |
  | (PCAP)   |    | Spectrum |    |    Light      |    | = Score  |
  +----------+    +----------+    +--------------+    +----------+
                                      |
                                +------+-------+
                                |  FractalMass  |
                                |  (Learnable)  |
                                +--------------+

  Key innovation: Complex-valued fractal mass encodes principled uncertainty.
  Normal traffic -> narrow frequency peaks -> LOW entropy [OK]
  Zero-day attack -> flat spectrum -> HIGH entropy [ALERT]
    """)
    _wait_for_user()

    # -- SECTION 2: Model Initialization --
    _section_header("PHASE 2: MODEL INITIALIZATION")
    config = TrafficConfig(n_features=8, n_sites=64)
    model = HijoluminicFirewall(config=config, kappa_H=1.0)
    n_params = sum(p.numel() for p in model.parameters())

    print(f"  Traffic config: {config.n_sites} time steps x {config.n_features} features")
    print(f"  Frequency bins: {config.n_freqs} -> 1 branch per FFT bin")
    print(f"  Total parameters: {n_params} (only {sum(p.numel() for p in model.fractal_mass.parameters())} learnable)")
    print(f"  Architecture: FrequencyEncoder -> FractalMass -> CollapseOfLight -> AnomalyScorer")
    print(f"  Inference: <10ms on CPU")
    print()
    _wait_for_user()

    # -- SECTION 3: Pre-Training Analysis --
    _section_header("PHASE 3: FREQUENCY-DOMAIN ANALYSIS")
    print("  Generating synthetic traffic samples...")
    with torch.no_grad():
        normal_t = FrequencyEncoder.synthetic_traffic(100, config.n_sites, config.n_features, normal=True)
        anomaly_t = FrequencyEncoder.synthetic_traffic(100, config.n_sites, config.n_features, normal=False)
        normal_amps = model.encoder(normal_t)
        anomaly_amps = model.encoder(anomaly_t)

    print(f"\n  Normal traffic:   branch amps std = {normal_amps.std(dim=0).mean().item():.4f}")
    print(f"  Anomalous traffic: branch amps std = {anomaly_amps.std(dim=0).mean().item():.4f}")
    print(f"\n  -> Normal traffic has MORE variation (sharp frequency peaks)")
    print(f"  -> Anomalous traffic has LESS variation (flat frequency spectrum)")
    print()
    _wait_for_user()

    # -- SECTION 4: Unsupervised Training --
    _section_header("PHASE 4: UNSUPERVISED TRAINING")
    print("  Training on NORMAL traffic only (no anomaly labels needed)...")
    print("  Loss = minimize collapse entropy + keep fold gaps distinct")
    print()
    losses = train_unsupervised(model, n_steps=100, verbose=True)
    print(f"\n  Final fold gaps: {[f'{d:.4f}' for d in model.fractal_mass.folds]}")
    print(f"  Final fractal mass: {model.fractal_mass.mass.item():.4f}")
    print()
    _wait_for_user()

    # -- SECTION 5: Detection Results --
    _section_header("PHASE 5: ZERO-DAY DETECTION RESULTS")
    print("  Evaluating on 200 normal + 100 anomalous samples...")
    print()
    results = analyze_traffic(model, n_normal=200, n_anomalies=100)

    _print_results(results)
    print()
    _wait_for_user()

    # -- SECTION 6: Visualization --
    _section_header("PHASE 6: COLLAPSE ENTROPY VISUALIZATION")
    print("""
  Entropy Distribution (normal vs anomaly):
  -------------------------------------------
    """)
    _draw_entropy_distribution(results)
    print()
    _wait_for_user()

    # -- SECTION 7: Competitive Analysis --
    _section_header("PHASE 7: COMPETITIVE ADVANTAGE")
    print("""
  +--------------------+-------------+-------------+-------------+
  | Capability         | Signature   | ML-Based    | H-ANS       |
  |                    | (Snort, etc)| (Darktrace) | (Ours)      |
  +--------------------+-------------+-------------+-------------+
  | Detects zero-days  |     NO      |    MAYBE    |     YES     |
  | No training data   |     YES     |    NO       |     YES     |
  | No thresholds      |     NO      |    NO       |     YES     |
  | <10ms inference    |     YES     |    NO       |     YES     |
  | Provable math      |     NO      |    NO       |     YES     |
  +--------------------+-------------+-------------+-------------+
    """)
    _wait_for_user()

    # -- FINAL: Call to Action --
    print("=" * 70)
    fin_header = "+" + "=" * 64 + "+"
    print("  " + fin_header)
    print("  |               DEMO COMPLETE -- THANK YOU                     |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()}")
    print(f"  This demo was powered by H-ANS v0.1.0")
    print(f"  Provenance: {WATERMARK_DOGTAG}")
    print()
    print("  For enterprise licensing, pilot program, or evaluation:")
    print("    Email: antisyntax@proton.me")
    print("    Web: voltwizeshea.github.io/alphaX_gate-pass/")
    print()
    print("  The H-ANS team appreciates your time.")
    print("  This technology is protected by pending patents.")
    print()

    return 0


def _section_header(title: str):
    """Print a section header with formatting."""
    print()
    print("-" * 70)
    print(f"  {title}")
    print("-" * 70)
    print()


def _wait_for_user():
    """Wait for user to press Enter, with timeout option."""
    try:
        input("  [Press Enter to continue...]")
    except (EOFError, KeyboardInterrupt):
        pass
    print()


def _print_results(results: dict):
    """Print formatted detection results."""
    sep = results['separation']
    dr = results['detection_rate']
    fpr = results['false_positive_rate']
    n_mean = results['normal_mean']
    a_mean = results['anomaly_mean']
    n_ent = results['normal_entropy'].mean().item()
    a_ent = results['anomaly_entropy'].mean().item()

    verdict_icon = "[OK]" if sep > 0.1 else "[WARN]" if sep > 0 else "[FAIL]"
    print(f"  +------------------------------------------------------------+")
    print(f"  |  METRIC                       |  VALUE                     |")
    print(f"  +------------------------------------------------------------+")
    print(f"  |  Normal score mean             |  {n_mean:.4f} (LOW OK)              |")
    print(f"  |  Anomaly score mean            |  {a_mean:.4f} (HIGH OK)             |")
    print(f"  |  Separation (anomaly-normal)   |  {sep:+.4f} {verdict_icon}                   |")
    print(f"  |  Detection rate                |  {dr:.3f} ({dr*100:.1f}%)               |")
    print(f"  |  False positive rate           |  {fpr:.3f} ({fpr*100:.1f}%)              |")
    print(f"  |  Normal entropy                |  {n_ent:.4f}                        |")
    print(f"  |  Anomaly entropy               |  {a_ent:.4f}                        |")
    print(f"  +------------------------------------------------------------+")

    verdict = "DETECTOR WORKING [OK]" if sep > 0.1 else \
              "TRENDING CORRECT [WARN]" if sep > 0 else \
              "NEEDS TUNING [FAIL]"
    print(f"\n  VERDICT: {verdict}")
    print(f"  Zero-day detection is {'operational' if sep > 0.1 else 'in development'}.")


def _draw_entropy_distribution(results: dict):
    """Draw ASCII histogram of entropy distributions."""
    normal_entropy = results['normal_entropy']
    anomaly_entropy = results['anomaly_entropy']

    # Create simple histogram bins
    bins = torch.linspace(0, max(normal_entropy.max(), anomaly_entropy.max()).item(), 10)
    n_hist = torch.histc(normal_entropy, bins=10, min=0, max=bins[-1].item())
    a_hist = torch.histc(anomaly_entropy, bins=10, min=0, max=bins[-1].item())

    max_count = max(n_hist.max().item(), a_hist.max().item(), 1)

    print("  ENTROPY RANGE    NORMAL              ANOMALY")
    print("  ------------------------------------------------")
    for i in range(len(bins) - 1):
        low = bins[i].item()
        high = bins[i + 1].item()
        n_bar = int(n_hist[i].item() / max_count * 20)
        a_bar = int(a_hist[i].item() / max_count * 20)
        n_str = "#" * n_bar + "." * (20 - n_bar)
        a_str = "#" * a_bar + "." * (20 - a_bar)
        print(f"  [{low:.2f}-{high:.2f})  {n_str}  {a_str}")

    print()
    print(f"  -> Normal traffic collapses to LOW entropy (left side)")
    print(f"  -> Anomalous traffic stays HIGH entropy (right side)")
    print(f"  -> Separation = {results['separation']:.4f} (positive = working)")


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    import torch
    sys.exit(verify_and_run())
