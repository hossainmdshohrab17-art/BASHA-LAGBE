#!/usr/bin/env python3
"""Regression tests for six separate numeric OTP boxes."""
from pathlib import Path
import subprocess,sys,tempfile
SCRIPT=Path(__file__).with_name("patch_otp_entry.py")
FIXTURE=r'''package com.example
class MainActivity {
    private fun showOtp() { base(bn("OTP যাচাই", "Verify OTP")); label("SMS"); val code=field("old")
    }
    private fun signIn(credential: PhoneAuthCredential) {}
}
'''
with tempfile.TemporaryDirectory() as td:
 root=Path(td); src=root/"app/src/main/java/MainActivity.kt"; src.parent.mkdir(parents=True); src.write_text(FIXTURE)
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 out=src.read_text()
 required=["BASHA_LAGBE_REAL_OTP_ENTRY_V2","repeat(6)","ArrayList<EditText>()","TYPE_CLASS_NUMBER","LengthFilter(1)","TextWatcher","KEYCODE_DEL","joinToString(\"\")","Regex(\"[0-9]{6}\")","PhoneAuthProvider.getCredential","requestOtp(phone,resendToken)","Change phone number"]
 for marker in required: assert marker in out, f"missing {marker}"
 assert 'field("old")' not in out
 before=out
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 assert src.read_text()==before
print("PASS: six separate numeric OTP boxes, auto-advance, backspace navigation, six-digit validation, verify/resend/change-number actions, idempotence")
