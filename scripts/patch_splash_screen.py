#!/usr/bin/env python3
"""Add the dedicated branded Splash screen to every packaged Android source copy."""
from pathlib import Path
import sys

root=Path(sys.argv[1]).resolve()
manifests=list(root.rglob("AndroidManifest.xml"))
if not manifests: raise SystemExit("Splash patch: AndroidManifest.xml missing")
activity_source=r'''package com.bashalagbe.app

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
            text = "⌂"; textSize = 104f; gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 76, 170)); typeface = Typeface.DEFAULT_BOLD
        })
        root.addView(TextView(this).apply {
            text = "BASHA"; textSize = 38f; gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 76, 170)); typeface = Typeface.create("sans-serif", Typeface.BOLD)
        })
        root.addView(TextView(this).apply {
            text = "LAGBE"; textSize = 38f; gravity = Gravity.CENTER
            setTextColor(Color.rgb(28, 150, 62)); typeface = Typeface.create("sans-serif", Typeface.BOLD)
        })
        root.addView(TextView(this).apply {
            text = "Find • Rent • Share"; textSize = 15f; gravity = Gravity.CENTER
            setTextColor(Color.rgb(20, 60, 115))
        })
        root.addView(TextView(this).apply {
            text = "A Global House Rental & Roommate Platform"; textSize = 13f
            gravity = Gravity.CENTER; setTextColor(Color.WHITE)
        }, LinearLayout.LayoutParams(-1, -2).apply { topMargin = 42 })
        setContentView(root)
        handler.postDelayed(openNext, 1200)
    }
    override fun onDestroy() { handler.removeCallbacks(openNext); super.onDestroy() }
}
'''
count=0
for manifest in manifests:
    # Android compiles Kotlin from src/main/java, not src/java.
    module_root=manifest.parents[2]
    java=module_root/"src/main/java/com/bashalagbe/app"
    java.mkdir(parents=True,exist_ok=True)
    activity=java/"SplashActivity.kt"
    if not activity.exists(): activity.write_text(activity_source,encoding="utf-8")
    s=manifest.read_text(encoding="utf-8")
    if "BASHA_LAGBE_SPLASH_ACTIVITY_V1" not in s:
        launcher_token='android.intent.category.LAUNCHER'
        pos=s.find(launcher_token)
        block='''<activity android:name=".SplashActivity" android:exported="true" >
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>'''
        if pos >= 0:
            begin=s.rfind("<activity",0,pos)
            finish=s.find("</activity>",pos)
            if begin < 0 or finish < 0: raise SystemExit(f"Could not locate launcher activity in {manifest}")
            finish += len("</activity>")
            s=s[:begin]+block+s[finish:]
        else:
            s=s.replace("</application>",block+"\n    </application>")
        s=s.replace('<activity android:name=".SplashActivity"', '<!-- BASHA_LAGBE_SPLASH_ACTIVITY_V1 -->\n        <activity android:name=".SplashActivity"',1)
        manifest.write_text(s,encoding="utf-8")
    count+=1
print(f"PASS: dedicated SplashActivity added to {count} Android source manifest(s).")
