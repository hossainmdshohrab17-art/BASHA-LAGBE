#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
manifest=next(root.rglob("AndroidManifest.xml"),None)
activity=next(root.rglob("SplashActivity.kt"),None)
if not manifest or not activity: raise SystemExit("FAIL: splash manifest/activity missing")
m=manifest.read_text(encoding="utf-8")
s=activity.read_text(encoding="utf-8")
checks=["BASHA_LAGBE_SPLASH_ACTIVITY_V1",'android:name=".SplashActivity"','android.intent.action.MAIN','android.intent.category.LAUNCHER']
if any(x not in m for x in checks): raise SystemExit("FAIL: splash is not launcher activity")
if "basha_lagbe_welcome" not in s or "WelcomeActivity::class.java" not in s or "MainActivity::class.java" not in s: raise SystemExit("FAIL: splash routing incorrect")
print("PASS: dedicated splash launcher and first-run/returning-user routing verified.")
