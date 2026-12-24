#!/usr/bin/env python3
"""Apply readable navy/white styling to phone sign-in and OTP screens."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
matches = sorted(root.rglob("MainActivity.kt"))
if not matches:
    raise SystemExit("PHONE THEME: no MainActivity.kt found")

login_anchor = '        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))'
otp_anchor = '        base(bn("OTP যাচাই", "Verify OTP")); label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)'
marker = "BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V2"

helper = r'''    // BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V2
    private fun applyPhoneAuthTheme() {
        val navy = Color.rgb(7, 24, 56)
        val fieldNavy = Color.rgb(17, 39, 77)
        val controlNavy = Color.rgb(25, 61, 105)
        val density = resources.displayMetrics.density
        fun dp(value: Int) = (value * density).toInt()

        body.setBackgroundColor(navy)
        (body.parent as? android.view.View)?.setBackgroundColor(navy)
        body.minimumHeight = resources.displayMetrics.heightPixels

        fun styleTree(parent: android.view.ViewGroup) {
            for (index in 0 until parent.childCount) {
                val view = parent.getChildAt(index)
                when (view) {
                    is Button -> {
                        view.setTextColor(Color.WHITE)
                        view.textSize = 16f
                        view.typeface = android.graphics.Typeface.create("sans-serif", android.graphics.Typeface.BOLD)
                        view.minimumHeight = dp(52)
                        view.setPadding(dp(18), dp(12), dp(18), dp(12))
                        view.backgroundTintList = android.content.res.ColorStateList.valueOf(controlNavy)
                    }
                    is EditText -> {
                        view.setTextColor(Color.WHITE)
                        view.setHintTextColor(Color.rgb(196, 210, 230))
                        view.textSize = 16f
                        view.typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.NORMAL)
                        view.minimumHeight = dp(56)
                        view.setPadding(dp(16), dp(14), dp(16), dp(14))
                        view.background = android.graphics.drawable.GradientDrawable().apply {
                            setColor(fieldNavy)
                            cornerRadius = 14f * density
                            setStroke(dp(1.5f.toInt()), Color.rgb(108, 142, 190))
                        }
                    }
                    is TextView -> {
                        view.setTextColor(Color.WHITE)
                        val heading = view === body.getChildAt(0)
                        view.textSize = if (heading) 22f else 16f
                        view.typeface = android.graphics.Typeface.create(
                            if (heading) "sans-serif" else "sans-serif-medium",
                            if (heading) android.graphics.Typeface.BOLD else android.graphics.Typeface.NORMAL
                        )
                        view.letterSpacing = 0.01f
                        view.setLineSpacing(dp(3).toFloat(), 1.0f)
                    }
                }
                val params = view.layoutParams
                if (params is android.view.ViewGroup.MarginLayoutParams) {
                    params.topMargin = maxOf(params.topMargin, dp(6))
                    params.bottomMargin = maxOf(params.bottomMargin, dp(6))
                    view.layoutParams = params
                }
                if (view is android.view.ViewGroup) styleTree(view)
            }
        }
        styleTree(body)
    }

'''

updated = 0
for path in matches:
    source = path.read_text(encoding="utf-8")
    if marker in source:
        if source.count(marker) != 1 or source.count("body.post { applyPhoneAuthTheme() }") != 2:
            raise SystemExit(f"PHONE THEME: duplicate or incomplete v2 patch in {path}")
        print("Phone auth theme v2 already applied:", path)
        continue
    if "BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1" in source:
        start = source.index("    // BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1")
        end = source.index("    private fun showLogin() {", start)
        source = source[:start] + helper + source[end:]
    else:
        if source.count(login_anchor) != 1 or source.count(otp_anchor) != 1:
            raise SystemExit(f"PHONE THEME: expected sign-in/OTP anchors missing or ambiguous in {path}")
        source = source.replace("    private fun showLogin() {", helper + "    private fun showLogin() {", 1)
        source = source.replace(login_anchor, login_anchor + "\n        body.post { applyPhoneAuthTheme() }", 1)
        source = source.replace(otp_anchor, '        base(bn("OTP যাচাই", "Verify OTP")); body.post { applyPhoneAuthTheme() }; label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)', 1)
    if source.count("body.post { applyPhoneAuthTheme() }") != 2:
        raise SystemExit(f"PHONE THEME: styling must be scheduled on both auth screens in {path}")
    path.write_text(source, encoding="utf-8")
    updated += 1
    print("Phone sign-in and OTP typography/spacing updated:", path)

if updated == 0:
    print(f"Phone auth theme v2 already applied to all {len(matches)} MainActivity.kt file(s).")
