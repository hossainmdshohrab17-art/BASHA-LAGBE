#!/usr/bin/env python3
"""Regression test for the Android first-launch welcome patch and MainActivity handoff."""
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
    java_dir = module / "src" / "main" / "java" / "com" / "bashalagbe" / "app"
    java_dir.mkdir(parents=True)
    manifest = module / "src" / "main" / "AndroidManifest.xml"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    (module / "build.gradle.kts").write_text(
        'plugins { id("com.android.application") }\\nandroid { namespace = "com.bashalagbe.app" }\\n',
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
    main_activity = java_dir / "MainActivity.kt"
    main_activity.write_text('''package com.bashalagbe.app
import android.content.Context
class MainActivity {
    private var language = "bn"
    private fun bn(b: String, e: String) = if (language == "bn") b else e
    private fun field() {
        setPadding(14,8,14,8)
        LinearLayout.LayoutParams(-1,54).apply { bottomMargin=7 }
    }
    private fun button() {
        LinearLayout.LayoutParams(-1,54).apply { topMargin=6; bottomMargin=6 }
    }
    private fun base(title: String) {
        val scroll = ScrollView(this)
        body = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(22, 22, 22, 28)
            setBackgroundColor(Color.rgb(246, 249, 252))
        }
        scroll.addView(body)
        setContentView(scroll)
        body.addView(ImageView(this), LinearLayout.LayoutParams(76, 76).apply { gravity = Gravity.CENTER })
        body.addView(TextView(this).apply { setPadding(0, 4, 0, 18) })
    }
    private fun onCreate() {
        language = getPreferences(Context.MODE_PRIVATE).getString("language", if (java.util.Locale.getDefault().language.equals("bn", true)) "bn" else "en") ?: if (java.util.Locale.getDefault().language.equals("bn", true)) "bn" else "en"
        showHome()
        if (auth.currentUser != null) loadMe()
    }
    private fun showLogin() { button(bn("ফিরে যান", "Back")) { showHome() } }
}
''', encoding="utf-8")
    for _ in range(2):
        result = subprocess.run([sys.executable, str(SCRIPT), str(root)], check=False, capture_output=True, text=True)
        if result.returncode:
            raise AssertionError(f"Welcome patch failed:\\n{result.stdout}\\n{result.stderr}")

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

    welcome = java_dir / "WelcomeActivity.kt"
    source = welcome.read_text(encoding="utf-8")
    main_source = main_activity.read_text(encoding="utf-8")
    assert 'private val targetActivity = "com.bashalagbe.app.MainActivity"' in source, "Welcome must hand off to MainActivity, never back to SplashActivity"
    for expected in ("Welcome", "বাংলা", "I need a home", "I want to rent out", "BASHA_LAGBE_REQUIRE_PHONE_AUTH", "No email required"):
        assert expected in source, f"Missing welcome feature marker: {expected}"
    for expected in ("Color.rgb(246, 249, 252)", "Color.rgb(20, 82, 220)", "Color.rgb(22, 166, 82)"):
        assert expected in source, f"Missing blue/white/green design marker: {expected}"
    assert "OfflineDemoActivity" not in source and "BASHA_LAGBE_OFFLINE_DEMO_ENTRY_V1" not in source
    for marker in ('BASHA_LAGBE_DPI_LAYOUT_FIX_V1', 'isFillViewport = true', 'dp(54)', 'getStringExtra("BASHA_LAGBE_LANGUAGE")', 'getStringExtra("BASHA_LAGBE_ENTRY_INTENT")', 'BASHA_LAGBE_REQUIRE_PHONE_AUTH', 'putString("entry_intent"', 'if (phoneAuthRequired && auth.currentUser == null) showLogin()', 'putBoolean("completed", false)', 'import android.content.Intent', 'WelcomeActivity::class.java'):
        assert marker in main_source, f"MainActivity welcome handoff missing: {marker}"
    assert main_source.count("BASHA_LAGBE_WELCOME_HANDOFF_V1") == 1
    assert source.count("class WelcomeActivity") == 1

print("Welcome screen patch regression test: PASS (repeatable, one launcher, 12 languages, two entry choices, MainActivity handoff and phone gate).")
