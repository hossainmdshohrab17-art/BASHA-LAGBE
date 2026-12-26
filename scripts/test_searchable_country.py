#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys,tempfile
SCRIPT=Path(__file__).with_name("patch_searchable_country.py")
FIXTURE=r'''package com.bashalagbe.app
class MainActivity {
    private fun showLogin() {
        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))
        body.post { applyPhoneAuthTheme() }
        label(bn("মোবাইল নম্বর", "Phone number")); val phone=field("+14155552671",true)
        button(bn("OTP পাঠান", "Send OTP")) {
            val p=phone.text.toString().trim()
            pendingPhone=p
            requestOtp(p)
        }
        button(bn("ফিরে যান", "Back")) { finish() }
    }
    private fun showOtp() {}
}
'''
with tempfile.TemporaryDirectory() as td:
    root=Path(td); src=root/"app/src/main/java/com/bashlagbe/app/MainActivity.kt"
    src.parent.mkdir(parents=True); src.write_text(FIXTURE,encoding="utf-8")
    (root/"app/build.gradle.kts").write_text('plugins { id("com.android.application") }\ndependencies {\n}\n',encoding="utf-8")
    subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
    out=src.read_text(encoding="utf-8")
    for marker in ["BASHA_LAGBE_SEARCHABLE_COUNTRY_V2","AutoCompleteTextView","getISOCountries()","PhoneNumberUtil.getInstance()","getCountryCodeForRegion(iso)","setOnItemClickListener","var selectedCountry=countries.first { it.iso==\"BD\" }","field(\"01XXXXXXXXX\",true)","selectedCountry.dial+national","pendingPhone=international","requestOtp(international)"]:
        assert marker in out, "missing "+marker
    assert "val p=phone.text.toString().trim()" not in out
    gradle=(root/"app/build.gradle.kts").read_text(encoding="utf-8")
    assert "com.googlecode.libphonenumber:libphonenumber:8.13.55" in gradle
    before=out
    subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
    assert src.read_text(encoding="utf-8")==before
print("PASS: real login structure, searchable country selector, dial-code selection, OTP handoff and idempotence")
