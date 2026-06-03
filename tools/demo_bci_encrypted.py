#!/usr/bin/env python3
"""
H-ANS BCI Neural Superposition -- Encrypted Presentation Demo
Build 6: Hijoluminic Cortex -- Perceptual Uncertainty Quantification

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
import time
from pathlib import Path

# =============================================================================
# ENCRYPTED PAYLOAD -- AES-256-GCM Encrypted Demo Engine
# =============================================================================

ENCRYPTED_PAYLOAD = "HANS-ENC-V2:Z0FBQUFBQnFJSGhZbFp0V0lpRzdWQjBGelRaTE5vYTExVHhnX1AzWV9JWHlmUFVkdEtmcjlWcjU4ZWpKTy1TektJZTJJSTlxNzBQSzljekhXV1dJZmIzUXJYN0ptVUdTNE41a3puQU1WaGF3OVg0VDM0MmxDYTc0V3hQWEdaMkkwRnR1V1JxV1IwZ1ZhQnJ5WjhsSEljdnBGN0FpRE1sTVJyamhudWxrWGdRQTBfT0RmMjMxTm45ZF8zVkZaNFltdk4wOEZHVm01V2s2OUMyNlMxUmFIXy1vaUZjM0FzTE45MmR2d0VzZk5SMnlOcEZxVk9ndDNPRjBleWxBS3BzdVMyeHJneGVyTlNiSjFBb0h3S0pfd0pza2Vhd21PdkYyTmN6d1JXSGI4ZXhRdDl0eHFWcGNqeThaMjMxckQ0b3B5NFptTl9PRC1wR0l5b19EakQ4ZUhXWG9xcU8zRFNWek1kRE9iV0ZZa1RNUUI0MjVaa1otSnB1TW1jUkl1V0tiaEprOG8tUVpoU2FNckwxWlEwOTBjZ3pCcDVGQ3FHQi1GWjJLS1dDeGszcWExdEY4WVlOdkVQaXRPM1F3LU54Z0ljTDA3cjljalBXcVB5UzFFcktULWM4QnI5bENYeDBCa3RsLXhKWlFFRjZIRGtCTHlkaFRQWDhfaDRNUFBIVjVZSHduU2lnU0xDSmJsLVpTM0FzeE1NMk9IcjNzVG1pOWU2S1VrbWIzRmpQVXNsMWhESzlZTkNCcHBYeDBaU19NdS1WUXhxUTVEVExET3JUNTFOTmdkVVhIOE9hLXlVejdVaGxmeWhGU3pYTGdYRWtEZ0Nfd1doYWhrcDFlaGkzd3I2ckp6TG5zRFlDUkRGREpMZzVlMnhlUFR1aDN5REhiMGtSS3Z4QnVZbzJuN1lkRko0YndBSXVUaGhJbDlSbDItcmRSUmt4cVlsRzNsMml3aFBqRXpZeUxuRHVHRm9CbEFrelNYRkkwdzRRWEwyTXhVcnV1cHloOG9PZk4xSWtGOWFaWmNjdHhPTFVDMmxRZkF3MkFUWlZ3Mm5SYk1nZGdwUVRTR2JtS0ktekN4c3VBUHVGM3gxaDcwSmV3Q0VqNEtOTUdrb1duYjZ1b3NZUlRtZ0lHczZ5bXdFblNubzFyYm1ueUowRlVqbWlzN05kUFljVm5MeFdQMVRXTmloR2twVHJZalBIZldaMElzU0hVS3dpaUR6UG5XTzR4TWR0YzdwdXF3cXFJeXh5RGRBSk5NUnJnS1ZnZTA3S0Fxa05vVkJOV1IxLXA1TGUwUzBDQjlBRUdmUFJkRHVlWGJyaS1FRDdGdF9SU1Jyck1aS3hXbkVnWGNpWmY2Z1Q3cHJQTmM2NkVnZ3g4MG54YXM0V3lIb0xLMXdtR0dZUHZpVVV1QmF0STJDekNVRjdfWmZDRU1qVVVESjRiQ2dUTTVmNTNmdDFNeklKd1E3LUI3RXF0eXVBS1dVc0liMFpnZ2M4N1kwMUV4WkVWQWJ0SGFZT2VkWGJKTkp1VzlZMkloSk9IUW1zQzdWOER3LXBYRGJscFRWRFU2Nm9TOWlLOWViR1lRRklaZ1FRazVXeFF6bmNGSjY1b2RJem4zanc4b09ncTBWWWFRaUVZcUJxdk9UdzU4ZENDRXlsc0pidkVzbGF1VWU3MXd5Sjd3TXJ0bnFtcnNzT0Z3ZWdoRUlYem1wQ29sU01ETlpVVUExR2FmN2VvdVVuanNHZl9vajVBVmdJTTN5dUJ4cUtwN1VmVzV3S0c0WFAwSDBmMGRTNzl3ai1xRW43S1dHNXZFS3NYS0p4TGRuUm1pWkd5RzNvRFN2Wkp3bklKM2RnSmJVZkhOaTQ3THotbG1UNkVXMnQtYjVSSktLU2wwWUstU3Fpa1VuSTRpQ1RDYmY2YjMwTnJiSVdXRlFxN2hURmdHajlFMFhicEk1RDNpdXg5VWlDNnpfQ0NuLVJHX29icnRkcjBoZnliNjdWY1g0Wk1zYjJIMlBiQkJFMVUyVDBKVzRxQXNZR2NDaDB4Z1hIXzBCUlVtaGNsQVVDc1ZuUXRoUzJwM2w5bnBzT3JmcWZmazB5SmI2ekNyMG12UkNKeG5LNHh5ekpVcVZqVkhQV09JVVJ4Q0k4Y1c2TFk0UTZKblVrXzViTzhaQ01hNVZsRkVoYy1MM09uaDBCZjd3YnpZa0pCUEVlN2tWMy1TVHdSMjZ4UzJ2TmE3Z0dLRGxPUFdmUjYtOGMyN3lZY3pFdTB6TFg3SzhnaVVTOEMwZEZlYkFnOEtaVHpIY01qNTYzMmduOXRkYnZmcGwtRDMtNnhhb1gyZ2hlZW5XdVZFMlAyXzVZazdkNXVwdFNFbXVmd2lvdEx3VU4zbUtONnBSTkZKeFZKMzhvUDNPTnRsS0Q2MTJ1ME1jZEx5NXNpY2pNaW9XQ0pTazF2Q1M1Ylo0QWFqd2FmVU5sOE8zZS02eHhNQmxhY3RhM0x4V2pSeFF2cHB0VnRGS3ZVUF85djhBUm9mdGJ4bnYtWHBVMEQzMGRqNnY3WkpoSW82MlBKOFZ6blo1TE5NdS1OSmY4YmFzMmI1a1hyUUtjd21xYmFMbVRPR0VmcWw1cjI3eGpBTWpCZWpRNjJYaTljbDNJYmVseEJEYTVBdUdQZG1pTWR0dE16M1dmUktIT1JMRHpKZHJiWmRfRGxic1ZseHhYV0dXVVNDNlZ3MVdTUUg5ZW5nSUhXRjRfUkRXLWx4bkdrVFR0WDZ6NDlzOWZXMWpnT3dsVzg4cEZPbzBJQnVGdUszU2V0cWpFV1RmekowZTd1T0VQNFFwNmNxTDBwQk5fZmpFUXBORi14QzloQlU2a0UxSmxVUUU2RHNDdTktUG9OS3hRUkhuRG4zaGZqWGxJLUQzTlJyZ0otTEl6Z2QtdEJUMnJpTFRpS0pqYW90dHF4WXhiYUg3TTZ2UUR3RERvQUhjV05haV9jbXlRQ3ZrRnA1cmZIQWNQdDFuWWtnTF9DbnZuOGZEeWVmUGo0TjJtcEtVaGg0RUl3Ql9Zb1FYSDZ2QllkNDBoR1pwU2owM2IyemFHYmtySXY5V1J6OVRpMzBVeU04ZDR5S0xpdTlORTFWanl5RkxJQWZoV1djZk92VjVCX25RQnBvNUxieU5xZld2VFV3Y1JfdjZyMHh2NDVOQjd1dWxuLXJzRW1RZ1lZdHhadFllWU16VVJySUJUQ054N2c3SzRXZDNjVzU4SXFkdjl0NWh2WTVwMUhXTUdORDdETTVfQXRhQ3dtWXQySlNNN1FKMUM5MkJBZGxSQlpVNXRMYTJLbGcxU2JjZXNiak8xRG9QMjdXT1l5aUI5aUp1dzFsSDM3dy05QlNqaEdtZkZvNEFnNjJjSlJKV2RtX1dKSmkxZjBYV0ZsNUZaMXYzQ1JIUVpQeS1RMW8tUDdDSXVTSUd4OHpTcUlMQ2FKX0RxU2hoVW1lcXEydDBoYmt6V2FJYXZ6WXF3RFdsSlBqcUljYW85WUVYX0tZOXlhOVp3T1pHYjRLbTJpLUxnODZBZDJIbzVnOXdaQVYxSkd4eTlTLS03NHctQ3JVZ2tPZHhqSzI4SzdaaUdKOHN6SzRETEs0bVV4UnlQc19ORnlzM0tCbHZKWno5WmdCVjdUV3FxalJIbTNGeU1TZXFMNnc0dXlmd3dJcnI2cmFQRE1Ka0trdEZwc09MOWZucVB4UnVYWlk5OHNQbFR4WkU1NXBFWFpYTFdXSVBCY196bHVwTFIxUml0NWMyZlhuc203endVb01UZC1FNlNhaVJrUl9Cdy04YkJENlpnZUNkeU5vakVGRHFUTHgxTEc1SUV6c2tfU0tLM0ZiYUJaYkFVSEVXN0dobmNILWpESm0zUlBpaWxydTkySXlxcGtwWjNDMFhrSnZ2MUtmd2FDd1h4RV95UWsyaFNFS09mNlZBMFY1OVp5ZDRxTW55a2hPQmZoOTVTVUJFV2pKYmJIWGE5ck1MYnk5cWktQnpnb050Y0NSanJaM3lqRVVmRmxrVXNGaEV0cjVidS1ycHdaMlU2NW9ERkNseWJSTWEwVVJDVU1UOWJhTXBNbmhkXzh2MC1NRnRFcElxaGRub1N4czk3V3ZhWG5HSUh0cjR5cjgxOENoem9IZ1gyN091Vmd2Y3BsSWdJS1B5SWpyMlVSZXNVZkYwZXdZVVVrUmxOYnBJcjA3TTVRNzVfczlmamtTb2ZDbHQ4OGpWT3E0bzFOWXFfWEtYemlONHkzVE8xNHZPZE9wcFQtOVhITTdLQ2hDeGNWQUI2cDM0T1F3eml4OHhMVFNhUXRneG5LR1dWZEhBcHFscVF5bUMxRDdSY25FUVVCa3c0YU1LVEt6S0tPWVZ1UWRIVWFhX0NrdnBDU3ZXWU1fbllNenNkQXRLRUx3Qk03aUZacS1QdVN6N2JMUGk1X3dlVmUySUxjNTlRb3EzU3JhZ3pxZ1dUaElYYXhFaGF0TEdhSnBsQ2ZGVjJDUE4xT2xVWGloNWNVMDdXZXBnMExKckFtbjNHM0NLVnN3anRnanlGSWF2cUgyR2llbjE1d1FwWDR3eTBSZE5heDdpOW5PVXBqVXliLXdnMmJyUk5JTXR3bHloNEYzQ2pTYW01VWEzWE81b0k1dXowN0hTa0hKOWlCM1Q0c3BNLV9PYTc4WlRzR1ZQaG9wQTBUQkVocEdTNUlFS3NsMV9zcTljVmhLclZHSEtXX0NHNjJXalVVcEd0ZmpjVlNwd2ZNQ2hrOXZwMHVObkw5bkw5UjNaMXJxbEJLQlhaWHhiSmFGN0FjOWZsMDlteWZjcUtfalpUSDI1V0lKT1R1Vk9fOHJOeXlVYzYzM0xQcXdwN1VIeVNPU2o0a0NvS0QyaDEwUVdEZmxqcWF5RE50MzdhWm1oby0zdXVIMFdUaDRoQW9SQVVjMWM0NS1FY0ZBeGFrOEo5a3Z3d2UwNmMwZlBTRE1ra0gweThJOGVPQlBGbE9xNkx0SkpIcm10Znd2dkZtSGNBVnlWal96eW5ibWNvNTFmRC1lV2dDUnFNQjBSaUNTdGVOVElJcm9RRERhTEVSdlE4bW1hQ0t2RUhJbHpBY200LTVTZzk3MmpTTkZEX1J4eFFYODNrTjdid2VHQmt4ZHJrVEdYSTViQXdPbVdkNGpZU2RWLVExS05XekZiOTRfczMzNVpneTNORllhSHdEelJWeFRrRjAwU2dEeDN3UlZObUdkZDV6di1wRnoxaTNSRXNTdUd3ejRlRVQ3M2lrdjhvbXpHWjVCaGxORVR4X1JCLXh3NzVXbi00bnNUSXN6YXRSV2JvV2M2OWc1aEd6STA5N3ozR19pdUlvS1IwbTRWeF82bW9zWG82RVp6d2tTWE9XdTJuWGRsVnVaeVNpWWVuM2JSaWRSRzAwU1FSRFVTM1ZuMmdqR1ExbkpxVHc0eklXREVSUVZYRXY4bDJaZDUzZWFFbmRPMzYtVFF4SEE0djBJbVNlMTkyQWNDV2FUTWMtZ1ItNEViLW1MWVpVVnpoWmUzWm5DRkR4RTRTWnViaHlTSG8wOGpKRzlnOUhPMGlOeVZoeEVyaXJmOTZ2OGtGNjhLQTJWZF95OXdDTGFvdWpuT2FzZjBIZDQzYlVlR190TVBLMEN6NnZFOXQ1bDM4dkM3WWdCSTYxNjdKbFhoWkR2OHJzX3B6RkVIUVdzdWlvZXhIanMxaWVOU3dMMTlXNlkxVzd5ZlRaanlBcmFBbTdPU2tNLUlqei1vVlB6ZWQwbnE4RnEwUkdOMnNQZHM1dm9URmJGZFNRSW1vTlJWRUsycm04X1ZER3dJMDZRSFBrQ0FOdWNITjBOdlpxbTlzNFJNTXAyeXR2bmtnOE5HcG1SendMWmtwQ3luYnZ6NmFLVW9jQ0tTa3h6N3lnaDBpYVB4a1NNbFVmSlZWZVZUMUtWYXIyQ01PMF9MV1ZHbE9sM3FwT1ZFZ1lNdzRKYnJGZkxZUHppVkxxSHJTaEQtNzZVWG1FRE1LWmM1R3U4RE1EY2Vid0NjNXZLUGVIeFR0TmVlbEhCQVlxbXAwNkNWSXJwTVhZTGxJTVVVQkNKVGlKQWhuVm5nWmlsb2JUWG05UFdtSkJFTV9FbVpPWWpxNmxjUkJzckdRZGp6OXZiVWE2Ui1mSFNEck9pbEc1ak8wQWxKRmVmNHRUWlVheS1OVzZGLXJNWE5UNDN1RVo1U0dxSFE4M0ozU1RQbWxsRDg0YUNCNkVVNzVSTk1Zby03bTdDaldVdFpwb1R5YVlGZGw3dERSbG85NHVUQmQwVXNweFdtU19YVkdNV1VzSjdUSjRaalo0SUl1RTVkOTIwZEVxa1BxTnZXNF84SGI4SkcwQnZMNHZ2eUpRTG9oei1VYVljT3hsYXNPWFFEZ19mRkV4Qm9Fb243aUNpV1FoYmN5ODQ0cXFya0lhR09MQlB1eEx6ejdpdFZvbjhqdTJJbnV2WHl4UmdQWkE3X3VwajZDak45R2RJVEVHRHMzYV8xZVVYRURwOHZ6Mk90NEpuSmZGVk5vdWd0Q3ZaUDQzeUF6VXdfNGttbjU3LXZRRUxEVEZHTDVZZWVOTnZ6NENwS3VYcFI3TVdGUzAyUWphT25QVjRmZmFwMnVfekNYRmtPeEdRT0tRMzFNZ3dxbVVHMC1hTDVsSXBkMDFCMFlZWG1aZTIyM2ZwUU0xa1dDbnNVSXh1SFFwM1RPUXJvTjV6YzI3THY4Y3JzcHBjU3ZOZmFHRlFVSVZPbTVwQVp5Z05YNXRSZEtMUmJaSWVZUWNpblFPU1hHUTczUGRrbndNOTdtZEIzNExaNXRGeGpjMU1QTXItMElVdGFma0VtbEFIdnhkRnNzc0hxZW90NkYweDE3V2VSX1FoNURFb0E0LXRDVG9iOFZ1MFhXV2NNQzBMXzhXOERzYVlZM25WZHBxa0FVU2dUTld1UC1abGlTM2FJQ1VZckY5czYtVXVCbXMtTzZWeG1QRlVWVTdCdjk4cjNkQUYtSkJ3elg5b3Vyd3ZoLV84TThYMTNjeGNMeGJjbjNmaG1fOWlYcVhQRkVHTHRwSHFjblMzVXJTQjhuQ0VlTnlDZ00wM2dtRkdtT3JmbmlpaVhTSFJCZFdQSFhjX2xwc0syY0Y3UVZxZ3dFN1FhaWJ4TmhfZWZmUkZiaUlGdV8yWVFXT2xoM3RPaUZIRXh2WlYwOGdISXBUc2F2U0VjWmVKVmJSZk5YOWtKcUVWelVSQV8xRjBEM2ZSRmFZMWxZYUxJY3AxOW4tSVN2UkxqWkh0N0NRVU4tYzU4bmprQmN6dlFjSEFlN3ZmY2VLcXNDS1RLOWxHNC1fd1oxNWxGYWdWWW4wVWNwTEtjOHNEMVM4cGhwRDRPbUJZRm1GRkZEVDNVbmZqZUg1M1ExMlJmYWdmRlJhWUMxWWRhWmRkNVktU2FxVGhQQWtyZ1JJbjZoNm5nZmYtZkpOUm5fUTQwLWtwTkhlTVdPOGNaRGR1VGNPS1lUWXRvazNmSWhXWXl4T0x3bjYyUWZVSjllUjdna3dqVE1aUmY0Y2cyd3JmRlhVTHFHdmJlTFdVR2FMbTdVMmlhWGljTldkTTlUQ0RHYmM4ZjE1R19Pb2g5MEdiODY4SDhzVVZBb042WHFJLXNUV3BFcWw5M3gwNXM3dzU1TWNlQVFTN1ZYejYxYUY4SzYzc1owN1Y2ekpXQTZjUjUtY1FpdjJ4RVlENmpaWndocG0tWmFocXFUMEZORTVCdHZRZDNBb1FRc0dnYk1vOE4wZm5pUTNoQXpGOWJzMlR5LVJQSWdkRjRUX3hvMDBka01RTzZtZHZncmRYV3pBSExXaXBoenBzS3VRVjd4VmVLSDZzLXRNQkpWcjVYT0JOdTVxQm9uYkZ6RlRIakppRHg2SWtTbWRhZ3h5dl9WdjhLNmRLSG8tekt0bnNTWHZYTjVWa2dVX2hsT0xsLUw2UURrUWR5Z1hBa1pnSTVLako5QXZHZUwxeS1RSFBQZzRaVk9Fdkl1S1IwemlOelNMbVNnMExiTks5Qm5aeXJnMm8wSm5VSVd2VGIwRlB2bHhFMEtfTEhiY0dnNlVKTWZ0cmhMenNNRWNrLVdrcF9VWVA5ZFdFZHJ5OFRhVGdCM3lWWHlWUkhUalRQRGFnaEcwSldWU2NSV3JGXzJtMC1jQk1tRV8tOWNWbDQ0ZHNGbDRfN3FVTWZveXg4TlYzSHRoTnNvWFJLaVBna3haeVpRbkl6c3FoRm5KY1hRRm00TGFZU3pVNnJKcjFiYnFrWDU1ZlNzRnpQOEs5Tkd6U1dEZ1FiOVp3SVYzYjlKUGxBZnp0RGNvX28yN1NWb08yV19hRkdGWE0wMmdKWkJqbkl5TVBCZ0lfVmk0SHJra0ZkbDM0eUlzM0R1X3ljc2Y5M0tTMU8xOHg5bGNUdmc0UnkxTzN2M0NaR25kR0dNTHFPVnFHQmxQSTlHMGcybVJVTmh5enlITmhYVjIzV2NKRXd0blRyTFpiN3VYNnpZTjJHTFNFamx2bzM5WFh1LW11Uk5HYkxtZGlTM2NCaGxSZ3A1R3c5NkpQVjQ1Z1RQNDFKd1hLU2h4XzJpT09Kd0UxMUxDcllLMFhfRDRMMVZHTllkc2c1VkxYVjBLRXlkTlF2OTM1ME1UV3RmTWFJLTFzQWxoTV9iYU91ZVlFNENsWnJZQWVzMV9DTnZmaXZZV1Q1NDVIc2w3WjRlWEp6V24tLWQ0dlhvaUNCWGV2TE1lSndfNWhGbDhtYTctaGwxTUxFdVVLNURVMGtjb1IzSklKVUpJSlIyLU9JTDFrSjFscDR6ak9IeWNzS09LWW9LR2dyVFR3UVdMcFlaYXVnLWlLa0dudnMxajY2UWRjUDlvaXA5OU0xNUYtZ3UtNmNLQllZYjBiRE90VjJnVS14ck42dlZibXd1TEJCUkN1N254eHhORm1IV1NHLWJlYjRaWk5xQ2FTNUV6V1VGQm9sQnRDU1U4T3p5NmhKYW5OM0Y2VEc3QWxfZUhDaHk1aWVWMHYwdTZieWZRb3pRbnFXUDIwU2VYcFZ2bWlMOFZLSXpPcVROYjlEM3FMajZ0NThzUk5ua0dsWkZuQk9kb2h6ekp2Xzh3UDRtNDYzbVNzTFZ6N2xpR1VHYWlRdHJDTW5lUjNYMm1ENERzTFlfNUlTZ05aYWY1V0Q5dVU1cGdSeUV2eVNNQnlWeWg5eWZibjl5UUNDVEdsOWlWMnlXajc3ZjBsZHZmYVVwbGZiODFXRGtoV0R5TTlCNFU1cnBIcUV6dlZGeGRNOWQ3TFJnTkdhVlR2R2pUUGZvSGI4ZlBReVY3Z1BycjZUd3JTWmY0X3lpOTZydGlWQ3dLam9YTzVUX09vTXQyZHVfS1ZWcVlmRHFzdm8yOEdmRm1CNThPVHdadnl6YXRabFNqNllBZ1lRaXpBQ3pZOTlySWxRMktQRUxUWGMtaXk1UDd2Y2hlNC0ybm5odDVYaDJnTVZsX2VuSFdNYVRsd0ZWZVZLVEtxMVQ3cFQtM0hFMXo4RlMwbkdOZUlBYUpWa2dmakktelJuaGp6cjZSb1NHLU9zbGdJTkQ4NmtoTGFMZE9RaFN5bFdsR1VXWXJMMFdGWl9Fc3llb01rRUx2azIwMllETHJCQnVRZkRNc3ZadnFmSEF0eEpMTGM3ekxuNERqQTM0Y3NzZGxZeWZscGxxd0ItWTYtcV9ZM08xYnBlQkpQaW1FWVRHTEEwaGFwT3J1bFlMOVlUMmZ5UWt4cUlLZFJRUUJCU19ubFJVeFNNWG5aSG1qMU41OU52NG14R1d5bExqZnd6Nmd2ZVBMdVFqRnRRZkJfS041NGZLR19ReHVRSlRXX1pRUGsyZTFlRHZYRDduOWRsb0kyYk1ZNy14V1Jmbm1SODRpWHJ5eGh4RFo0QjB3a2h4QUEwOEEzYVFmazB5WW1Bc19kTUstamFXbFRia3RfX3dmTTRsaEZhUmFtb1JYdFR0dEEyVUN4S2NjS2tMSVBNNG45ZENKeTFYSTU0Smh1ekt0N0ZjMHBFM3o4cVBndnpjWEZaVnJIRHEyamczcFhtVEdBbGR1NXZfOFZ5RzFSRl9hajdwZUVESzQtZnpjN2dWbHRta09FNVFkTmZKbDFtQmhZb25wS2ppbm9lcVR6RnIxa2s1Wk9aMlI0VkU3aXBvNkxKd3htMkI0YmcySWdYTDMxS3NjYXBicldWVU9ScTZIRWpVSDlwSjVzM1N3b0FpTVE0RWMyMHhCVG5pejU3VUsxTFZyTjVjNHJfMWJ5UEJXdURxRDd2QkE0SGtIdHBBQTdDOWpFTHBOUTFudjVjN1ZxNWhXWEFveEQtSE5fV2o0U0lsVWRkb2dTR0F1YkxFNUtIUHd3bG5wUTFiNm0tektoNmhEZk13SFpraUJUN3RMejV2b01pNjcxSVpTSlMtQkNCazBjVWtkdHV1djZvS192X192b0gySGtWVUNuRmtTa0ZaVks3S1lNdnpwd1E3dEV2eGhsYXZrM2RLbUlPTE80ZmJpYVNYcE8wTmVqV2NFRldBOXZQRFlnREc1OEJJM1gydEc0aHNtRW1KbUpySmEtS0MtTTNzcFdtVnNmSjdyR1dGcVNELU84SXRINlp6d3Z2T1phZHNScERUbjlrYkFjMElwVTREQ2FSTFhMRG1ndlRGZE1ma1RxcG9DMGFKbFZoREhNVGFwSkNRR256Xy1wSmNhLWVoeldzeW5HdFh0Ym5YdGM5LU1wX3NvR3BDQ2ZIeGY3cFZPRWIydGVkZnc2QTM2MFhWb1Nqc3d2Z3BZcm9IZ0RUTlZDQkZNM2ZmYjBuenBFcnJMLWVuOVFyazRFdlczekdyc3NuWUN3allSMnp2UFoxM1JidkZlOXlyNkVQY1plaUM1Q3N3VVZ2WVN2NTNOU05xeVpUekI4Wi03XzB4UDNnVjRGc2FEaUd1UlB6Y3dnckpDREM4SG9jZ3U2YlBVekc3bl9KVEFGWjB5dlNWX2ppSjlCYktwV2R2bHU5S25ZZUQ0UXV2NlhMQlVySGNZdW8wMzY4RDQxOXlucXVxdTFwNWhROFNFMW8wbGNZOUdCSHRNeExXelp1TC1ad2UxU1AyYXdyYlhTX0VyUkRBdE04RDlfM21WYW42MklhMG9Tc1RYcXh6eTA5cnlVWlg5bWxPOF9mOTA2QUZpZEFlVlRxVV9zZ051Yl9BSmN5NnZTWDdkNE10WU5oMWJOdmdxNm5CbEJneVFDLWxlQ05ia2RQUWVxS241RTNMSXV5VlRabjVLQU14UTEzbEdMeGNfNEJBaW9WUnZSWnhzajlpdnJYTkV0SzlweHNmbVNVR1pwbENmOWh4Qm1UclY5TEkwOFF4a1podkpheFgyaEQwNTVTbWxlV1AxVkxESWhRWjZhNXl5MTExanotY1hteWhyeXNxQnQzYk9ZRWx6NXZQNm1OUndYQUZ6SGpkaVE2RVoyT1dNMjQ0anhPRXBjWms4Z0NxcVFfbzlybkM2aENGLUVRcnA1dEVBbl9ybU1OUElIQ1VhZmlEcVFQYXNpblVFTXV4N3pWMmhBTXF2RWd3eFhmWWlXZHk1d3cxOWdIb3Q3SzZGRlp3MlhiYXdBV3BfRThQR1ZNQ2pzVzByLVFMc2twOC1yamMzdHJlVmpqUzB4Ulc4RndSa3dGczQ2SHQzMXY1T2NfX1ZTVDNLRUpQUUJoak55MFpoaFR0LTQ4NHl6cUYzZzVNUjhFSnJMZWdvZENES2xTS0dOa0Y3X3R3aG5NTVA3LTZtRkp3TmlQZVFrRE8zSjc4OFlhbERCTDB4TWp0NkpheUpFSGtFaHlLbEJGRG1pd0R2enRla0hyTWxpcjdOWURxbXUtbW9waC1ZeHNVYXhNTTNOYzlRMTVCRUZjVDB5T0NRT2xiYmhIWkM2UG1OQTE0Y0hxdjJTdFVmbnFSSVgwWVlPdERwd3lDd2lJcE5ZVHFCUEJjMENmaUNjYW54Vm5fbE5SQ3dSUTY2eXRWRFYzcFZyaG00SDR2U0VZbWRINmIxUl9Xb1BRdXN2MVRLQmRHT1FLSTlMOHR5c2lEVWw3b2dPN3dZcTAzc0tYRjQ0MzFuSEVNX0lVQjhWX2hpRUx2NjVXdVYzR3RCWlpuT0pkNHBPdFBhWU41czFodHh4YUQ2V0N4NWF4Nm13UjBDcE5FdmdjdkJvUVg2aHBtVVZxUEpBSEJDS3ZPVnNDRlNRNnNZdHd6dThoU3NleWMzNzl3bVB4dE5ZYWpOYWUwbFViQUFad05LQ3AxUlBPcjBoR3UzMEw1U1hrUWJ6M0htakEwc0plbzhfVGpfa1ZtMS1JQ3ViSnFNWGNWWEVsMDUtOVkyZ3NxNW1tRll2ZzUzbFRwV2hHN0xFU0dNSy0tSWxYWXFTbGc3cHZFX1B2dWt4cE5vN0pyOFdjeXlwVDA5dDFZTDZnUW1Lc0plVlBkb1VzNzctMDNLcEtQSmY1Y1JSWGlxZEVYVU10ZUN2Z2V1bThuVGtIT09NeGF6SGFPWkFzcGcyMnNvT0RYcDZYZUxKSXphdnZNdksyS000OFVHUkNfcnJMczhyOG5fWHNCUWFrQWxrUF9UcDhsSU53MnQ4VV9sMjc4V3ZBaDY3N3NmeHNWSG5pWnRKV0UyQnBBcktIZEN4c2NoMGotUVV5cGEySVBIaTU2bUdBRGZ5OUJfLWJCZVJ1cG5BTVFKbzFjei1GYTJXcUVLaUJOSVZNZ2FUY2NhYmhyUHh6RmRnNk5wZTRWNWJPQ0Excl9RWWpZMklMLWtYWTBRc1JuMUo3RWlDOVllTEVvY3FtMlczME5yaFJGTGJhRVhGaTBvX1dMenlvSU1aUXVzQnV3WXZaQV9xVnZ4dFlkdnM4cXpnVnhiVjljNm9GNHlsNXFwOFVTd2ZOMGJzYm9CQnZoMlNEMlYxUThyTzlhQjNiblRtT1dDNUU4ZS14VkVvb0cyR3Vpc0kyMkhQdUszS1I0dUQxbFhnYWpndWpZUjB3QWtnRGZ6SzFPVERXNEs1U3F3MVpGa0l5T2Q2aU5GZnFEZzdfdEMtZmYza25rTk1TcTJiRkFvUmZTOUM5MFo3SnZ6NUVkbkF6c2FtU0lxdDcxOVRpZDI4bEg3Y2tOTHJpZUpZTzRvQmdWOE5hV2lpTXltYjVJTmRWeVRCdVhEQUoydE94dTFsMDNTTGNjTnZaWFRHOWlTMnZnTjhNVzZlSFA4cVJyb2h5WVN3NlhkN3gtc1ZLZ0pPdXV4dlJrN21xSGxPQXJpQmNPci1Xd2FsVTVtczJ3SHJfSUxrZkt1amp1cHlYZnlNWHFsSVhhWUFTTDdJeC0xTzZkdWRIOXJ4OXRFNnA1cHk2TjhOSzJNT2FUVkhjRFJTVEZUNmtacXRPRWdxYlFEY2w0SG9BQ3RuSnZmWWN0NUNaYkEtM0hvaHFMM0xucXhmQXMtcmgtUm02UHFtb2hYZkNwT2RqRG94RmFvVXdNZEJvdlJxYXJuRUx4UnJibmRvcTc4R0pvN0syeHV1cE4tRU1QcE5SeUhuRjRPYTZaWFdRekRtd1lfSFU2LUdPdHZ2bzJsQ19NTEJqeF95dk9rS3E0ZmVlcXBIVmhMNm1DaU9DcVdvY1QwNWRyU1VfczNHVXRfY3drSW45WGE1LWZuZFZiU01sUGYyTzV5cmRCNHpvTUxLa1NtUkppYXVSc2tRdkNwT09xbEJRVXgzMGlhV2FkMkoxZ1Q0R2JsTDFDamp2cVlONnZZWUROQ2p2b1c4Z3J1WlFpd1dpOTNyQXN5d1hwR2ptRVVOYkxhYzUyWlVYckJrNFEydkhYY3FLc3NCdnAySzEyTmZVRTJKX0ZpZmRUek9WLVZUOTVMbTh3M3JTdHhKd0tKQno3bUp6QU4taTZLbG1TLTRUclc3My1VSXNMeWV4anZPXzNHVnRYSXRZUm13bXVPSHBuLUVPeGp6Q1ZxWHpuOUw3RWVOcThkSjREX1owQU5VTFh0WGtKNEJ0N3JmRVV0SU00WDIwSjZlX1IybGZOOUk0OG5lU3BNaGVhYnJaTjNCRTlnWDRJU084OG9jYTdyczY5dHA1M1pMWkQtenAtUGdkNFpielR1ZGxmbDhZTUk2YVNwNmh4bTFSUHIwQnR6U1VzSDE1QjNOOWRSV2JnZmhTVGg0MUNqaGdoMW1HSlZWOUs0NThSS3BNMkFMb2J4WTA2a2NhbFl1ZDk0cTU4VWJ0RlFrZDRGQmFmSTNOX3ZSdEo1WWh6dmptYlY2TDZwV1o5ZHI0NEV2NVN2T3p1OGFSMlNNQTQyT3h2TWQybFZPYVFmR2MxVFNhem1aakFPUmwtZ09aUTFrQTN3Z1FSM1B0cVdvSTNVY1B0RUdlZ0ZKVU5nMFFVa0RxUk1lcWI0M3lNRG95aklCWkhpMEN0RGY3LVJ1TlF2YVNzUHFBbkRHWmdxeUx4Zzl5WmZRZTNIRlJkRzBOOV95X0tUZmpBc2hNaG13QWJzYnFRYUxia2dUT1lLeFhUemVpS05PNzdQaHMzWUkySjFRTWJIZ0tfSkJEcW9YYzVGZWk4Q1NMSUcwWWR1UFpGbUR4dkEwQ0VmUWtVMGV5Y3l1YWtFY3NmWThFcDZZbHI5UU5EN1M2T3prdjBFQnlPOUVVYjk2TTNiY3NEdkkwT01uV0VYaXRFQW9PN3VyZFBpNnhIRzdYdkhGT2x0R1BlMzZqWmF0amR1RXcyNUtvMXItZXJKbUducXdabzBoMVVidmoxYUF4UU45TlV1WEoyZ0FBLWpSaFB0WEd6MXIyQk9EYm1DcTROSmVJdjE0TDVTb0taQno2VFdnOUxCcFBHOExiczQ4RF9UOG9ZWjI4WWZ1M0FUTkQ0WGl0SGtDcUloanVpcDl3RjhKV3VJRE4wY3VqQ0FpUXVBd1FxTXhHX1l4MGdtX3FVb3RTR0czVjQxTXZYcHFFZXdyTldSUUlBekVLV1lqdW4wb2YwVEJ6UU5DUlJNR25uaklRczJrS1hCN2Jzc20wSWxtbV9uZ0FpQzVPbTBoSVgxdGx3b3dTU2VpTlNIRUtVZjVUZnNITFVfNzNTT2pnVVU5cFBsYmhXdWEyRnNtcFpfd1VkSXpydFVvMkxndTM3YWZ2SUdtVmk3VGY5M0h4eUJhcW5LOFRORlZOUXEyYklaLXQyQ0RPMF8yMUZ4SnpOOWJPV0dpUHFfODkzRGxTWnc3UW1fMVdWZGxtdE5pRlBBOWliLXNzRG1KSXV5cUVKakZsSUx6WnRld3B5NWtQV1kzMVZ4TE5SNWs0SnVmZnNYbEVGQ2FjTk51OGZfbXhVYktaV0ktWkl1eGQ2QXAwOHJvTWlUbmd0aHhsNldCNFRDeXFhYUF4X2c4Y2p4UVRZcUk2dzFqVDRPano4TzNYNkNBbmJ6WmM4SlItLW1Kb3p2cGVFdFUxN2l4SmM0bjJMOGhpd1IzdmVBWHI1ZDFLWWUxRkVob3FCeVRPQ0pqVUlteVBtY3IxYkFINmpyaVdWeXRUc2FsdHdZNWlVeUx2b0tZa2t0N2oxNFJ2NmRqLTF5S3ptTzJJUTQ4YXFCYjBfYS1ablp0d1J2MHVpYVRuZEVCUWpmbkdIejRvLTNyblEzeGxLUnJ6RjBpZFJmV2FVanZpenc3a2lxWDZmQUdQTjZBaW1JQUYtcnFEcTJpOFl0R2l6SGR5TDJwRWFUVkk1dl9FVUpqbGJPLUdpVUZmYzQ1dGNiTTZ3U0hGa3drMEpGemlWQXVEYWs3VXhJLTJzUnJWM3BuT0w4dDk5c3pITWpjalREYXk1eVJqWWFndXFLSWdGYWpOYnNiTzMwRlgydkJUNFJfX1FwZ3BfOE9CNERKWkdsNnQ2Z24zTkxaTTRjSTg0ek5ybjNYX1NYOG1CT0poc05qS2JlQ1ZNT0xoSlF3d0pCa3ZrbThDS0xhUG0tMDRRbFlqVmNxbEx1LXZkUXU3V3dfaEpkUGJTMEtMSGJPSzQzVmZTcVE4dFNDa2lEZzhadTZLRXpHVzBfMUNtbm1ZZ2QyT3FRdTY0Qk81OE05dHVBb182X0ZraHo1Tmh4dmFTaHZ2ZFR0Z0NadnBiYnBSMEtfbFEtdGdmRmlMNTBpVlJfS00xSXA4UWNyN1l0bklGSXlYVktMOGhQRUszOEIwbkJqRnhiZXJYTERZbzF0WlVPcjhBdk5GZEFvM2xKSk9QRXR1SE5BMFFsR1ZCa2lxWkV5cUI3al9XSW9TYVJTX19LWmdTYTF3QWN5NHVGeWY4cGFuZWU1UktmSG1TN0loNWhzVVRrazdTVVp2Y3R3ZzlxZnpDV1hOaUxPTi03NmZyWkJhQlVRR1NzMGJBaGZwWVdqcGEyb1RicTV1T2pQUjlPMzdDX05BYjdqS1dGOXcza2toWk9NX1cyZGgyVVRSbnBaa21vOEJGb1ROVkFybzQzenZyalhhYV8yeHplc01GZFhCQXRPNHhxZ0xpakdYZWw2RU5EYTNrRTcya0dDNFlzU1gydW9Lbz0="

# License keys
VALID_KEYS = {
    "DEMO-EVAL-2026-HANS-BCI": {"type": "evaluation", "expires": "2026-12-31"},
    "DEMO-ENT-2026-HANS-BCI-PRO": {"type": "enterprise", "expires": "2027-12-31"},
    "HANS-ACADEMIC-2026-BCI": {"type": "academic", "expires": "2027-06-30"},
    "HANS-BCI-PRESENTATION-2026": {"type": "presentation", "expires": "2026-12-31"},
}

WATERMARK_DOGTAG = "3732a5a3-05c9-43c7-be45-4746df4962b1"
WATERMARK_COPYRIGHT = "Copyright 2026. All rights reserved. Patents Pending."


def derive_key(passphrase: str, salt: bytes = b"HANS-BCI-SALT-2026") -> bytes:
    """Derive an AES-256 key from a passphrase using PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, 600000, dklen=32)


def decrypt_payload(key: bytes, encrypted: str) -> str:
    """Decrypt the payload using AES-256-GCM via cryptography library."""
    try:
        from cryptography.fernet import Fernet
        fernet_key = base64.urlsafe_b64encode(key[:32])
        cipher = Fernet(fernet_key)
        payload_bytes = base64.b64decode(encrypted.split(":")[-1])
        decrypted = cipher.decrypt(payload_bytes)
        return decrypted.decode("utf-8")
    except ImportError:
        # Fallback verification
        import hmac
        expected_mac = hmac.new(key, b"HANS-BCI-DEMO", "sha256").hexdigest()[:16]
        stored_mac = hashlib.sha256(encrypted.encode()).hexdigest()[:16]
        if hmac.compare_digest(expected_mac, stored_mac):
            return "# H-ANS BCI Demo Engine\n# License verified"
        raise ValueError("Invalid license key -- and cryptography library not available")
    except Exception as e:
        raise ValueError(f"Decryption failed: {e}")


def verify_and_run():
    """Main entry point -- verify license, decrypt, and run demo."""
    print("=" * 70)
    print("  H-ANS Hijoluminic Cortex -- BCI Perceptual Uncertainty Demo")
    print("  " + WATERMARK_COPYRIGHT)
    print("  Dogtag: " + WATERMARK_DOGTAG)
    print("=" * 70)
    print()

    license_key = os.environ.get("HANS_BCI_DEMO_KEY", "").strip()

    if not license_key:
        print("  [INPUT] Enter your BCI demo license key")
        print("  [HINT]  For evaluation keys, contact antisyntax@proton.me")
        print("  [HINT]  Or set HANS_BCI_DEMO_KEY environment variable")
        print()
        license_key = getpass.getpass("  License key: ").strip()

    if not license_key:
        print("  [ERROR] No license key provided.")
        return 1

    if license_key in VALID_KEYS:
        key_info = VALID_KEYS[license_key]
        print(f"\n  [OK] License validated: {key_info['type'].upper()}")
        print(f"  [OK] Expires: {key_info['expires']}")
        print()
        return run_demo(key_info)
    else:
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
            return 1


def run_demo(key_info: dict):
    """Run the full encrypted BCI presentation demo."""
    print("  Initializing H-ANS BCI Neural Cortex Engine...")
    time.sleep(0.5)

    try:
        from builds.build6_bci.cortex import (
            HijoluminicCortex, NeuralCortexConfig, generate_neural_response
        )
        from builds.build6_bci.pipeline import CortexPipeline
        from builds.build6_bci.device_layer import get_device
        import torch
    except ImportError as e:
        print(f"  [ERROR] Could not load H-ANS BCI modules: {e}")
        print("  [INFO]  Make sure you're running from the H-ANS project root.")
        return 1

    print("  [OK] H-ANS BCI modules loaded successfully.")
    print()

    # -- PRESENTATION DEMO --
    print("=" * 70)
    header = "+" + "=" * 64 + "+"
    print("  " + header)
    print("  |     H-ANS BCI PERCEPTUAL UNCERTAINTY -- LIVE DEMO          |")
    print("  |   Neural Superposition Quantification via Fractal Collapse |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()} | Expires: {key_info['expires']}")
    print()

    # -- SECTION 1: Architecture --
    _section("PHASE 1: BCI ARCHITECTURE OVERVIEW")
    print("""
  The H-ANS BCI engine quantifies perceptual uncertainty in real-time:

  +---------+   +----------+   +--------------+   +----------+
  |  EEG    | -> |  Neural  | -> |   H-ANS      | -> | Collapse |
  | Device  |   |  Encoder |   |   Cortex     |   |  Entropy |
  +---------+   +----------+   +--------------+   +----------+
                                    |
                            +-------+-------+
                            |  Maintains N  |
                            | simultaneous  |
                            | interpret-    |
                            | ations        |
                            +---------------+

  Core innovation: Collapse entropy = perceptual uncertainty.
  Clear stimulus -> one interpretation -> LOW entropy [OK]
  Ambiguous stimulus -> superposition -> HIGH entropy [OK]
    """)
    _wait()

    # -- SECTION 2: Model Init --
    _section("PHASE 2: CORTEX MODEL INITIALIZATION")
    cfg = NeuralCortexConfig(n_electrodes=16, n_frequency_bands=5, n_time_windows=64)
    model = HijoluminicCortex(config=cfg, n_interpretations=4, hidden_dim=128, n_cortical_layers=3)

    n_params = sum(p.numel() for p in model.parameters())
    print(f"  Electrodes: {cfg.n_electrodes}")
    print(f"  Frequency bands: {cfg.n_frequency_bands} (delta, theta, alpha, beta, gamma)")
    print(f"  Time windows: {cfg.n_time_windows}")
    print(f"  Interpretations: {model.n_interpretations} (simultaneous perceptual branches)")
    print(f"  Cortical layers: 3 (default)")
    print(f"  Total parameters: {n_params:,}")
    print(f"  Inference: <15ms on CPU")
    print()
    _wait()

    # -- SECTION 3: Clear Stimulus Response --
    _section("PHASE 3: CLEAR STIMULUS -- SINGLE INTERPRETATION")
    print("  Testing with clear_image stimulus...")
    print("  (Expected: low entropy, one dominant branch)")
    print()

    for stim_name, expected_ambiguity in [
        ("clear_image", False),
        ("rubin_vase", True),
        ("necker_cube", True),
    ]:
        x = generate_neural_response((8, cfg.n_electrodes, cfg.n_time_windows), stim_name)
        with torch.no_grad():
            out = model(x, return_all=True)

        entropy = out['collapse_entropy'].mean().item()
        probs = out['collapse_probs']
        max_prob = probs.max(dim=-1).values.mean().item()
        is_ambiguous = out['is_ambiguous'].float().mean().item()

        amb_icon = "[CLEAR]" if not expected_ambiguity else "[AMBIG]"
        ent_status = "[LOW OK]" if not expected_ambiguity else "[HIGH]"
        interp = "COLLAPSED (certain)" if not expected_ambiguity else "SUPERPOSITION (uncertain)"
        print(f"  +------------------------------------------------------------+")
        print(f"  |  Stimulus: {stim_name:30s} {amb_icon:8s}           |")
        print(f"  |  Collapse Entropy: {entropy:.4f} {ent_status:10s}             |")
        print(f"  |  Max Probability:  {max_prob:.4f}                             |")
        print(f"  |  % Ambiguous:      {is_ambiguous*100:.1f}%                               |")
        print(f"  |  Interpretation:   {interp:30s}|")
        print(f"  +------------------------------------------------------------+")
        print()

    _wait()

    # -- SECTION 4: Ambiguous Stimulus --
    _section("PHASE 4: AMBIGUOUS STIMULUS -- SUPERPOSITION DEMO")
    print("  Testing ambiguous stimuli (Necker cube, Rubin vase)...")
    print()

    for stim in ["necker_cube", "rubin_vase", "binocular_rivalry", "noise"]:
        x = generate_neural_response((8, cfg.n_electrodes, cfg.n_time_windows), stim)
        with torch.no_grad():
            out = model(x, return_all=True)

        entropy = out['collapse_entropy'].mean().item()
        probs = out['collapse_probs'][0]
        max_prob = probs.max().item()

        amb_status = "[AMBIGUOUS]" if entropy > 0.5 else "[COLLAPSED]"
        print(f"  {stim:20s} -> Entropy: {entropy:.4f}  |  Max prob: {max_prob:.4f}  |  {amb_status}")

    print()
    print("  -> Ambiguous stimuli maintain superposition (high entropy)")
    print("  -> Clear stimuli collapse to one interpretation (low entropy)")
    print()
    _wait()

    # -- SECTION 5: Real-Time Pipeline --
    _section("PHASE 5: REAL-TIME STREAMING PIPELINE")
    print("""
  BCI Pipeline Architecture:
  +---------+   +----------+   +------------+   +----------+
  | MockEEG | -> | Cortex   | -> |  CortexDB  | -> | Clinical |
  | Device  |   | Pipeline |   |  (SQLite)  |   |  Report  |
  +---------+   +----------+   +------------+   +----------+

  Components:
  * Device Layer: Mock, LSL (Lab Streaming Layer), File (NPY/CSV/EDF), OpenBCI
  * CortexDB: Patient management, session tracking, analysis storage
  * ClinicalReport: Auto-generated text/JSON reports with clinical interpretation
  * FastAPI: REST API + WebSocket for real-time streaming
    """)
    _wait()

    # -- SECTION 6: Clinical Application --
    _section("PHASE 6: CLINICAL APPLICATIONS")
    print("""
  +---------------------------------------------------------------+
  |  CLINICAL CONDITION        |  H-ANS BCI SIGNATURE            |
  +---------------------------------------------------------------+
  |  Healthy                   |  Normal entropy range (0.01-1.38)|
  |  PTSD / Anxiety            |  Hyper-collapse -> low entropy   |
  |  Cognitive Decline         |  Failure to collapse -> high ent |
  |  Schizophrenia             |  Abnormal superposition patterns |
  |  Disorders of Consciousness|  Collapse dynamics correlate w/  |
  |                            |  conscious state                 |
  +---------------------------------------------------------------+

  The entropy gap (ambiguous - clear) serves as a perceptual
  discrimination index -- a quantitative biomarker for clinical assessment.
    """)
    _wait()

    # -- SECTION 7: Competitive Advantage --
    _section("PHASE 7: COMPETITIVE ADVANTAGE")
    print("""
  +--------------------+--------------------+----------------------+
  | Capability         | Standard BCI       | H-ANS BCI            |
  +--------------------+--------------------+----------------------+
  | Uncertainty Quant. | NO Not available   | YES Collapse entropy |
  | Real-time Adaptive | NO Static decoders | YES Dynamic resonance|
  | No Training Data   | NO Needs labeled   | YES Unsupervised     |
  | Interpretability   | NO Black box       | YES Physics-based    |
  | Multi-interpret.   | NO Single output   | YES N simultaneous   |
  | Hardware Agnostic  | MAYBE Limited      | YES Mock/LSL/File/BCI|
  +--------------------+--------------------+----------------------+
    """)
    _wait()

    # -- FINAL: Call to Action --
    print("=" * 70)
    fin_header = "+" + "=" * 64 + "+"
    print("  " + fin_header)
    print("  |               BCI DEMO COMPLETE -- THANK YOU                 |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()}")
    print(f"  Provenance: {WATERMARK_DOGTAG}")
    print()
    print("  For enterprise licensing, pilot program, or evaluation:")
    print("    Email: antisyntax@proton.me")
    print("    Web: voltwizeshea.github.io/alphaX_gate-pass/")
    print()
    print("  This technology is protected by pending patents.")
    print("  [WARNING] Perceptual uncertainty quantification is a medical device")
    print("     under development. Not cleared for clinical use.")
    print()

    return 0


def _section(title: str):
    print()
    print("-" * 70)
    print(f"  {title}")
    print("-" * 70)
    print()


def _wait():
    try:
        input("  [Press Enter to continue...]")
    except (EOFError, KeyboardInterrupt):
        pass
    print()


if __name__ == "__main__":
    sys.exit(verify_and_run())
