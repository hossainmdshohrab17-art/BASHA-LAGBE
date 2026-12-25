#!/usr/bin/env python3
"""Regression test for the native demo-style home, phone sign-in and OTP screens."""
from pathlib import Path
import subprocess, sys, tempfile
SCRIPT = Path(__file__).with_name("patch_demo_ui.py")
FIXTURE = r'''package com.bashalagbe.app
class MainActivity {
    private val navy = Color.rgb(18,59,99)
    private val green = Color.rgb(25,166,106)
    private lateinit var body: LinearLayout
    private lateinit var auth: FirebaseAuth
    private var homeVisible = false
    private var verificationId: String? = null
    private var resendToken: PhoneAuthProvider.ForceResendingToken? = null
    private var pendingPhone: String? = null
    private var language = "bn"
    private fun dp(value: Int) = value
    private fun bn(b: String, e: String) = if(language == "bn") b else e
    private fun base(title: String) {}
    private fun note(text: String) {}
    private fun label(text: String) {}
    private fun addHomeBannerAd() {}
    private fun showLogin() {}
    private fun showListings() {}
    private fun showAdForm() {}
    private fun showMyListings() {}
    private fun showAccount() {}
    private fun signIn(credential: PhoneAuthCredential) {}
    private fun requestOtp(phone: String, token: PhoneAuthProvider.ForceResendingToken? = null) {}
    private fun toast(message: String) {}
    private fun field(hint: String, phone: Boolean=false): EditText = EditText(this)
    private fun button(text: String, action: () -> Unit) {
        body.addView(Button(this).apply { this.text=text; isAllCaps=false; textSize=15f; setTextColor(Color.WHITE); backgroundTintList=android.content.res.ColorStateList.valueOf(green); setOnClickListener { action() } })
    }
    private fun showHome() {
        base("বাসা লাগবে")
        homeVisible = true
        note("demo")
    }
    // Debug builds use Google's official demo banner.
    private fun showLogin() {
        base("login")
        val phone=field("1 555 526 71",true)
    }
    private fun showOtp() {
        base("otp")
        note("enter code")
        val code = field("OTP", true)
        button("verify") { signIn(PhoneAuthProvider.getCredential(verificationId!!, code.text.toString())) }
    }
    private fun signIn(credential: PhoneAuthCredential) {}
    private fun showListings() {
        base("listings")
        label(bn("শহর দিয়ে খুঁজুন (ঐচ্ছিক)", "Filter by city (optional)")); val city=field("ঢাকা / Dhaka")
    }
}
'''
with tempfile.TemporaryDirectory() as td:
    root=Path(td); src=root/"app/src/main/java/com/bashalagbe/app/MainActivity.kt"
    src.parent.mkdir(parents=True); src.write_text(FIXTURE, encoding="utf-8")
    result=subprocess.run([sys.executable,str(SCRIPT),str(root)],check=False,capture_output=True,text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    first=src.read_text(encoding="utf-8")
    required=["BASHA_LAGBE_DEMO_NATIVE_UI_V1","demoCard(","demoBottomNavigation()","Where do you want to live?","Explore categories","Mess seats","Rooms and roommates","ColorStateList.valueOf(navy)","setTextColor(Color.WHITE)","otpFields","LengthFilter(1)","[0-9]{6}","showListings(initialCity: String = \"\")","setText(initialCity)"]
    for marker in required:
        assert marker in first, f"missing required demo UI behavior: {marker}"
    assert first.count("BASHA_LAGBE_DEMO_NATIVE_UI_V1")==1
    result=subprocess.run([sys.executable,str(SCRIPT),str(root)],check=False,capture_output=True,text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert src.read_text(encoding="utf-8")==first, "patch must be idempotent"
print("PASS: demo home dashboard/cards/navigation, dark phone sign-in style, six OTP boxes, city search handoff, repeatable patch")
