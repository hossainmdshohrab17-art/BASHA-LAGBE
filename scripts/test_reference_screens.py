#!/usr/bin/env python3
"""Regression checks for the approved BASHA LAGBE reference-screen patch."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
main = next(root.rglob("MainActivity.kt"), None)
welcome = next(root.rglob("WelcomeActivity.kt"), None)
if not main or not welcome:
    raise SystemExit("FAIL: Android activities missing")
m = main.read_text(encoding="utf-8")
w = welcome.read_text(encoding="utf-8")
required = [
    "BASHA_LAGBE_REFERENCE_SCREENS_V1",
    "referenceHousePanel(",
    "referenceListingCard(",
    "showListingDetails(",
    "showBrandScreen(",
    "অ্যাকাউন্ট সেটিংস",
    "Identity status: $identityStatus",
]
missing = [token for token in required if token not in m]
if missing:
    raise SystemExit("FAIL: missing MainActivity reference elements: " + ", ".join(missing))
if "BASHA_LAGBE_REFERENCE_WELCOME_ART_V1" not in w:
    raise SystemExit("FAIL: Welcome screen hero art missing")
print("PASS: reference listing cards, details, My Posts, Account, brand screen and Welcome hero markers found.")
