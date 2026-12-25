#!/usr/bin/env python3
"""Regression tests for real six-digit OTP entry screen."""
from pathlib import Path
import subprocess,sys,tempfile
SCRIPT=Path(__file__).with_name("patch_otp_entry.py")
FIXTURE=r'''package com.example
class MainActivity {
    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP")); body.post { applyPhoneAuthTheme() }; label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)
        button(bn("যাচাই করুন", "Verify")) {
            val id=verificationId
            if(id.isNullOrBlank() || code.text.toString().trim().length<6) toast(bn("OTP লিখুন", "Enter the OTP"))
            else signIn(PhoneAuthProvider.getCredential(id,code.text.toString().trim()))
        }
        button(bn("আবার OTP পাঠান", "Resend OTP")) {
            val phone=pendingPhone
            if(phone.isNullOrBlank()) showLogin() else requestOtp(phone,resendToken)
        }
    }
    private fun signIn(credential: PhoneAuthCredential) {}
}
'''
with tempfile.TemporaryDirectory() as td:
 root=Path(td); src=root/"app/src/main/java/MainActivity.kt"; src.parent.mkdir(parents=True); src.write_text(FIXTURE)
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 out=src.read_text()
 for marker in ["BASHA_LAGBE_REAL_OTP_ENTRY_V1","TYPE_CLASS_NUMBER","LengthFilter(6)",'setAutofillHints("sms-otp")',"Regex(\"[0-9]{6}\")","PhoneAuthProvider.getCredential","requestOtp(phone,resendToken)","Change phone number"]:
  assert marker in out, f"missing {marker}"
 assert 'field("123456",true)' not in out
 before=out
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 assert src.read_text()==before
print("PASS: empty six-digit OTP field, numeric keyboard, length/format validation, SMS autofill hint, verify/resend/change-number actions, idempotence")
