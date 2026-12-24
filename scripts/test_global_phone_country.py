#!/usr/bin/env python3
"""Regression tests for worldwide phone-country selection and OTP status handling."""
from pathlib import Path
import subprocess, sys, tempfile
SCRIPT=Path(__file__).with_name('patch_global_phone_country.py')
FIXTURE=r'''package com.example
import android.app.Activity
import android.widget.*
class MainActivity: Activity() {
 private lateinit var auth: Any
 private lateinit var body: LinearLayout
 private var verificationId: String? = null
 private var resendToken: Any? = null
 private var pendingPhone: String? = null
 private var language = "en"
 private fun bn(a:String,b:String)=b
 private fun base(s:String) {}
 private fun note(s:String) {}
 private fun label(s:String) {}
 private fun field(s:String, phone:Boolean=false)=EditText(this)
 private fun button(s:String, action:()->Unit) {}
 private fun deviceRegion()="BD"
 private fun applyPhoneAuthTheme() {}
 private fun showOtp() {}
 private fun signIn(c:Any) {}
 private fun toast(s:String) {}
    private fun phoneCallbacks() {}
    private fun requestOtp(phone:String, token:Any?=null) {}
    // BASHA_LAGBE_PHONE_AUTH_BLUE_WHITE_THEME_V4
    private fun showLogin() { base("Phone sign-in") }
    private fun showOtp() {}
}
'''
with tempfile.TemporaryDirectory() as td:
 root=Path(td); src=root/'app/src/main/java/MainActivity.kt'; src.parent.mkdir(parents=True); src.write_text(FIXTURE)
 gradle=root/'app/build.gradle.kts'; gradle.write_text('dependencies {\n}\n')
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 patched=src.read_text()
 required=['BASHA_LAGBE_GLOBAL_COUNTRY_OTP_V1','getISOCountries','getCountryCodeForRegion','PhoneNumberFormat.E164','onVerificationFailed','onCodeAutoRetrievalTimeOut','otpRequestInProgress','01XXXXXXXXX']
 missing=[x for x in required if x not in patched]
 assert not missing, f'missing markers: {missing}'
 assert '14155552671' not in patched
 assert 'libphonenumber:libphonenumber:8.13.55' in gradle.read_text()
 before=patched
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 assert src.read_text()==before, 'patch must be idempotent'
print('PASS: worldwide country list, calling-code lookup, E.164 validation, OTP failure/timeout state, dependency and idempotence')
