#!/usr/bin/env python3
"""Add the dedicated branded Splash screen from the approved 10-screen reference."""
from pathlib import Path
import sys

root=Path(sys.argv[1]).resolve()
manifest=next(root.rglob("AndroidManifest.xml"),None)
if not manifest: raise SystemExit("Splash patch: AndroidManifest.xml missing")
base=manifest.parent.parent
java=next((root/"app/src/main/java/com/bashalagbe/app").glob("*.kt"),None)
if not java: raise SystemExit("Splash patch: Android source folder missing")
activity=java.parent/"SplashActivity.kt"
if not activity.exists():
    activity.write_text(r'''package com.bashalagbe.app

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView

class SplashActivity : Activity() {
    private val handler = Handler(Looper.getMainLooper())
    private val openNext = Runnable {
        val prefs = getSharedPreferences("basha_lagbe_welcome", MODE_PRIVATE)
        val target = if (prefs.getBoolean("completed", false)) MainActivity::class.java else WelcomeActivity::class.java
        startActivity(Intent(this, target))
        finish()
        overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out)
    }
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(190, 220, 250)
        window.navigationBarColor = Color.rgb(12, 63, 160)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(24, 32, 24, 28)
            background = GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
                intArrayOf(Color.rgb(205, 229, 252), Color.WHITE, Color.rgb(15, 78, 190)))
        }
        root.addView(TextView(this).apply {
            text = "⌂"
            textSize = 104f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 76, 170))
            typeface = Typeface.DEFAULT_BOLD
        })
        root.addView(TextView(this).apply {
            text = "BASHA"
            textSize = 38f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 76, 170))
            typeface = Typeface.create("sans-serif", Typeface.BOLD)
        })
        root.addView(TextView(this).apply {
            text = "LAGBE"
            textSize = 38f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(28, 150, 62))
            typeface = Typeface.create("sans-serif", Typeface.BOLD)
        })
        root.addView(TextView(this).apply {
            text = "Find • Rent • Share"
            textSize = 15f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 60, 115))
        })
        root.addView(TextView(this).apply {
            text = "A Global House Rental & Roommate Platform"
            textSize = 13f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
        }, LinearLayout.LayoutParams(-1, -2).apply { topMargin = 42 })
        setContentView(root)
        handler.postDelayed(openNext, 1200)
    }
    override fun onDestroy() {
        handler.removeCallbacks(openNext)
        super.onDestroy()
    }
}
''',encoding="utf-8")
s=manifest.read_text(encoding="utf-8")
if "BASHA_LAGBE_SPLASH_ACTIVITY_V1" not in s:
    s=s.replace('<application ', '<application ',1)
    s=s.replace('<activity android:name=".MainActivity" android:exported="true">','<activity android:name=".MainActivity" android:exported="false">')
    s=s.replace('<activity android:name=".WelcomeActivity" android:exported="true" label="BASHA LAGBE">\n            <intent-filter>\n                <action android:name="android.intent.action.MAIN" />\n                <category android:name="android.intent.category.LAUNCHER" />\n            </intent-filter>\n        </activity>',
'''<activity android:name=".WelcomeActivity" android:exported="false" label="BASHA LAGBE" />
        <!-- BASHA_LAGBE_SPLASH_ACTIVITY_V1 -->
        <activity android:name=".SplashActivity" android:exported="true" android:theme="@style/AppTheme">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>''')
manifest.write_text(s,encoding="utf-8")
print("PASS: dedicated SplashActivity created and set as launcher.")
