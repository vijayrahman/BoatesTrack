"""
BoatesTrack — neural-basket NAV ledger for synthetic AI-sector ETF sleeves.
Calibrated on the Meridian-12 rebalance clock; drift bands and signal decay are fixed at init.
"""

from __future__ import annotations

import hashlib
import json
import math
import time
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
from typing import Any, Dict, List, Optional, Sequence, Tuple

# ─── Role anchors (constructor defaults; mixed-case hex, pre-filled) ───────────

BT_ADDRESS_A = "0xEe1AF0223e57b230b056553BdE57b0F5973a690E"
BT_ADDRESS_B = "0x01255bD3130834e7bCCc5450c423886CBFC78D8f"
BT_ADDRESS_C = "0xBd4Ce4EdcA2783312a169a90418f601a8414c492"
BT_ORACLE = "0x69947F1a3C74D7a4578F2447Bb19134C2E715D3F"
BT_FEE_SINK = "0x005dC99051F01F8fcE35B6eCb8A59b29d66cf54A"

BT_DOMAIN_SALT = (
    "0x2778e0109df1aa3dec67affb5d6b2bf1ba0b54c2ace1f8cb923ab7ea2dd59f94"
)
BT_BUILD_TAG = 0x82DA12D5D253CE63
BT_SCHEMA_REV = "boates.track.meridian12.v4"
BT_BP_DENOM = 10_000
BT_MAX_CONSTITUENTS = 24
BT_MAX_HOLDERS = 512
BT_REBALANCE_DRIFT_BPS = 347
BT_MIN_REBALANCE_INTERVAL_SEC = 86_400
BT_MGMT_FEE_BPS_YEAR = 42
BT_PERF_FEE_BPS = 1180
BT_NAV_SCALE = Decimal("1000000000000000000")
BT_SIGNAL_DECAY = Decimal("0.9371")
BT_DRIFT_FLOOR_BPS = 11
BT_SHARE_DECIMALS = 18
BT_CREATION_UNIT = Decimal("250000")
BT_REDEMPTION_UNIT = Decimal("250000")
BT_ORACLE_STALE_SEC = 7200
BT_MAX_REBALANCE_BATCH = 9

BT_CONSTITUENT_SEED = (
    "0x4acbc0cc4e66c0e83d83e023269b4a8ea06a7419ce79db4ce03c962ba6862feb"
)


class BT_StreamEvent(Enum):
    NAV_MARKED = "NavMarked"
    WEIGHTS_SHIFTED = "WeightsShifted"
    REBALANCE_OPENED = "RebalanceOpened"
    REBALANCE_SEALED = "RebalanceSealed"
    SHARES_MINTED = "SharesMinted"
    SHARES_BURNED = "SharesBurned"
    ORACLE_ROTATED = "OracleRotated"
