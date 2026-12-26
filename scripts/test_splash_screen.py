#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
manifests=list(root.rglob("AndroidManifest.xml"))
if not manifests: raise SystemExit("FAIL: AndroidManifest.xml missing")
checked=0
for manifest in manifests:
    m=manifest.read_text(encoding="utf-8")
    activity=manifest.parents[2]/"src/main/java/com/bashalagbe/app/SplashActivity.kt"
    if not activity.exists(): raise SystemExit(f"FAIL: SplashActivity missing for {manifest}")
    s=activity.read_text(encoding="utf-8")
    checks=["BASHA_LAGBE_SPLASH_ACTIVITY_V1",'android:name=".SplashActivity"','android.intent.action.MAIN','android.intent.category.LAUNCHER']
    if any(x not in m for x in checks): raise SystemExit(f"FAIL: splash is not launcher activity in {manifest}")
    if "basha_lagbe_welcome" not in s or "WelcomeActivity::class.java" not in s or "MainActivity::class.java" not in s: raise SystemExit(f"FAIL: splash routing incorrect in {activity}")
    if "android:theme=\"@style/AppTheme\"" in m: raise SystemExit(f"FAIL: splash references an unverified theme in {manifest}")
    checked+=1
print(f"PASS: dedicated splash launcher and first-run/returning-user routing verified in {checked} Android source copies.")
