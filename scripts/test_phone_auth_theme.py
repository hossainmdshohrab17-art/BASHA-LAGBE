#!/usr/bin/env python3
"""Regression test for the phone sign-in and OTP navy theme patch."""
from pathlib import Path
import subprocess
import sys
import tempfile

SCRIPT = Path(__file__).with_name("patch_phone_auth_theme.py")
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    target = root / "app/src/main/java/com/bashalagbe/app/MainActivity.kt"
    target.parent.mkdir(parents=True)
    target.write_text(r'''package com.bashalagbe.app
import android.app.Activity
import android.graphics.Color
import android.widget.*
class MainActivity : Activity() {
    private lateinit var body: LinearLayout
    private fun bn(a: String, b: String) = b
    private fun base(title: String) {}
    private fun field(hint: String, phone: Boolean=false): EditText = EditText(this)
    private fun label(text: String) {}
    private fun showLogin() {
        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))
        label("Phone number"); val phone=field("+14155552671",true)
    }
    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP")); label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)
    }
}
''', encoding="utf-8")
    for _ in range(2):
        result = subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True)
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)
    source = target.read_text(encoding="utf-8")
    assert source.count("BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1") == 1
    assert source.count("applyPhoneAuthTheme()") == 3
    assert "Color.rgb(7, 24, 56)" in source
    assert "Color.rgb(17, 39, 77)" in source
    assert "view.setTextColor(Color.WHITE)" in source
    assert "view.setHintTextColor(Color.rgb(196, 210, 230))" in source
print("Phone auth navy theme regression test: PASS (idempotent; phone sign-in + OTP; white text; navy controls).")
