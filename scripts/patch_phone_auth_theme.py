#!/usr/bin/env python3
"""Apply the approved dark-navy/white visual theme to phone sign-in and OTP screens."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
matches = sorted(root.rglob("MainActivity.kt"))
if not matches:
    raise SystemExit("PHONE THEME: no MainActivity.kt found")

login_anchor = '        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))'
otp_anchor = '        base(bn("OTP যাচাই", "Verify OTP")); label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)'
marker = "BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1"

helper = r'''    // BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1
    private fun applyPhoneAuthTheme() {
        val navy = Color.rgb(7, 24, 56)
        val fieldNavy = Color.rgb(17, 39, 77)
        val controlNavy = Color.rgb(25, 61, 105)
        body.setBackgroundColor(navy)
        (body.parent as? android.view.View)?.setBackgroundColor(navy)
        body.minimumHeight = resources.displayMetrics.heightPixels
        for (index in 0 until body.childCount) {
            when (val view = body.getChildAt(index)) {
                is Button -> {
                    view.setTextColor(Color.WHITE)
                    view.backgroundTintList = android.content.res.ColorStateList.valueOf(controlNavy)
                }
                is EditText -> {
                    view.setTextColor(Color.WHITE)
                    view.setHintTextColor(Color.rgb(196, 210, 230))
                    view.background = android.graphics.drawable.GradientDrawable().apply {
                        setColor(fieldNavy)
                        cornerRadius = 14f * resources.displayMetrics.density
                        setStroke((1.5f * resources.displayMetrics.density).toInt(), Color.rgb(108, 142, 190))
                    }
                }
                is TextView -> view.setTextColor(Color.WHITE)
            }
        }
    }

'''

updated = 0
for path in matches:
    source = path.read_text(encoding="utf-8")
    if marker in source:
        if source.count(marker) != 1 or "private fun applyPhoneAuthTheme()" not in source:
            raise SystemExit(f"PHONE THEME: duplicate or incomplete prior application in {path}")
        if source.count("body.post { applyPhoneAuthTheme() }") != 2:
            raise SystemExit(f"PHONE THEME: expected deferred styling on both auth screens in {path}")
        print("Phone sign-in navy theme already applied:", path)
        continue

    if source.count(login_anchor) != 1:
        raise SystemExit(f"PHONE THEME: phone sign-in screen anchor missing or ambiguous in {path}")
    if source.count(otp_anchor) != 1:
        raise SystemExit(f"PHONE THEME: OTP screen anchor missing or ambiguous in {path}")

    source = source.replace("    private fun showLogin() {", helper + "    private fun showLogin() {", 1)
    source = source.replace(login_anchor, login_anchor + "\n        body.post { applyPhoneAuthTheme() }", 1)
    source = source.replace(
        otp_anchor,
        '        base(bn("OTP যাচাই", "Verify OTP")); body.post { applyPhoneAuthTheme() }; label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)',
        1,
    )
    path.write_text(source, encoding="utf-8")
    updated += 1
    print("Phone sign-in and OTP navy theme applied:", path)

if updated == 0:
    print(f"Phone sign-in navy theme already applied to all {len(matches)} MainActivity.kt file(s).")
