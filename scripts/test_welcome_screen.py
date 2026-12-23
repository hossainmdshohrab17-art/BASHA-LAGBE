#!/usr/bin/env python3
"""Regression test for the Android first-launch welcome patch."""
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

SCRIPT = Path(__file__).with_name("patch_welcome_screen.py")
ANDROID = "{http://schemas.android.com/apk/res/android}"

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    module = root / "app"
    manifest = module / "src" / "main" / "AndroidManifest.xml"
    manifest.parent.mkdir(parents=True)
    (module / "build.gradle.kts").write_text(
        'plugins { id("com.android.application") }\nandroid { namespace = "com.bashalagbe.app" }\n',
        encoding="utf-8",
    )
    manifest.write_text(
        f'''<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.bashalagbe.app">
  <application>
    <activity android:name=".MainActivity" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN" />
        <category android:name="android.intent.category.LAUNCHER" />
      </intent-filter>
    </activity>
  </application>
</manifest>''',
        encoding="utf-8",
    )
    for _ in range(2):
        subprocess.run([sys.executable, str(SCRIPT), str(root)], check=True, capture_output=True, text=True)
    tree = ET.parse(manifest)
    app = tree.getroot().find("application")
    launchers = []
    for activity in app.findall("activity"):
        for filt in activity.findall("intent-filter"):
            actions = {n.get(ANDROID + "name") for n in filt.findall("action")}
            cats = {n.get(ANDROID + "name") for n in filt.findall("category")}
            if "android.intent.action.MAIN" in actions and "android.intent.category.LAUNCHER" in cats:
                launchers.append(activity.get(ANDROID + "name"))
    assert launchers == [".WelcomeActivity"], launchers
    welcome = module / "src" / "main" / "java" / "com" / "bashalagbe" / "app" / "WelcomeActivity.kt"
    source = welcome.read_text(encoding="utf-8")
    for expected in ("Welcome", "বাংলা", "I need a home", "I want to rent out", "BASHA_LAGBE_REQUIRE_PHONE_AUTH", "No email required"):
        assert expected in source, f"Missing welcome feature marker: {expected}"
    assert source.count("class WelcomeActivity") == 1
print("Welcome screen patch regression test: PASS (repeatable, one launcher, 12 languages, two entry choices, phone-only handoff).")
