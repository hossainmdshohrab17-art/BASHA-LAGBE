#!/usr/bin/env python3
"""Static regression checks for the offline demo source patch."""
from pathlib import Path
import sys
root = Path(sys.argv[1]).resolve()
manifest = next(root.rglob("src/main/AndroidManifest.xml"), None)
if manifest is None:
    raise SystemExit("OFFLINE TEST: manifest missing")
module = manifest.parents[2]
activity = module / "src/main/java/com/bashalagbe/app/OfflineDemoActivity.kt"
welcome = module / "src/main/java/com/bashalagbe/app/WelcomeActivity.kt"
if not activity.is_file() or not welcome.is_file():
    raise SystemExit("OFFLINE TEST: activity or welcome source missing")
a, w, m = activity.read_text(encoding="utf-8"), welcome.read_text(encoding="utf-8"), manifest.read_text(encoding="utf-8")
checks = {
    "offline activity class": "class OfflineDemoActivity" in a,
    "no network/auth/ad calls": not any(x in a for x in ("HttpURLConnection", "FirebaseAuth", "MobileAds", "AdLoader", "URL(")),
    "local sample data": "private val samples = listOf(" in a and "মোহাম্মদপুর" in a,
    "search and category filter": "setOnEditorActionListener" in a and 'filter == "সব"' in a and "filter = value" in a,
    "details screen": "showDetails(item)" in a,
    "welcome entry": "BASHA_LAGBE_OFFLINE_DEMO_ENTRY_V1" in w and "OfflineDemoActivity::class.java" in w,
    "manifest registration": ".OfflineDemoActivity" in m,
}
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL") + ": " + name)
if not all(checks.values()):
    raise SystemExit("OFFLINE TEST FAILED")
print("Offline demo static regression checks: PASS")
