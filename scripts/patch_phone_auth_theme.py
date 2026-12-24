#!/usr/bin/env python3
"""Apply the blue/white BASHA LAGBE design to phone sign-in and OTP screens."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
matches = sorted(root.rglob("MainActivity.kt"))
if not matches:
    raise SystemExit("PHONE THEME: no MainActivity.kt found")

login_anchor = '        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))'
otp_anchor = '        base(bn("OTP যাচাই", "Verify OTP")); label(bn("SMS-এ পাওয়া কোড", "SMS verification code")); val code=field("123456",true)'
marker = "BASHA_LAGBE_PHONE_AUTH_BLUE_WHITE_THEME_V4"

helper = r'''    // BASHA_LAGBE_PHONE_AUTH_BLUE_WHITE_THEME_V4
    private fun applyPhoneAuthTheme() {
        val page = Color.rgb(246, 249, 252)
        val navy = Color.rgb(18, 54, 112)
        val blue = Color.rgb(20, 82, 220)
        val density = resources.displayMetrics.density
        fun dp(value: Int) = (value * density).toInt()
        fun rounded(fill: Int, stroke: Int = 0) = android.graphics.drawable.GradientDrawable().apply {
            setColor(fill)
            cornerRadius = 14f * density
            if (stroke > 0) setStroke(dp(1), stroke)
        }
        body.setBackgroundColor(page)
        (body.parent as? android.view.View)?.setBackgroundColor(page)
        fun styleTree(parent: android.view.ViewGroup) {
            for (index in 0 until parent.childCount) {
                val view = parent.getChildAt(index)
                when (view) {
                    is Button -> {
                        view.setTextColor(Color.WHITE)
                        view.textSize = 16f
                        view.typeface = android.graphics.Typeface.create("sans-serif", android.graphics.Typeface.BOLD)
                        view.gravity = android.view.Gravity.CENTER
                        view.setPadding(dp(18), dp(12), dp(18), dp(12))
                        view.background = rounded(blue)
                    }
                    is EditText -> {
                        view.setTextColor(navy)
                        view.setHintTextColor(Color.rgb(112, 128, 148))
                        view.textSize = 16f
                        view.typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.NORMAL)
                        view.setPadding(dp(16), dp(14), dp(16), dp(14))
                        view.background = rounded(Color.WHITE, Color.rgb(190, 207, 230))
                    }
                    is TextView -> {
                        val title = view.text?.toString()?.trim().orEmpty()
                        val heading = title == "Phone sign-in" || title == "Verify OTP" || title == "মোবাইল নম্বর দিয়ে লগইন" || title == "OTP যাচাই"
                        view.setTextColor(if (heading) navy else Color.rgb(62, 75, 94))
                        view.textSize = if (heading) 24f else 16f
                        view.typeface = android.graphics.Typeface.create("sans-serif", if (heading) android.graphics.Typeface.BOLD else android.graphics.Typeface.NORMAL)
                        view.letterSpacing = 0.01f
                    }
                }
                val lp = view.layoutParams
                if (lp is android.view.ViewGroup.MarginLayoutParams) {
                    if (view is Button) {
                        lp.width = android.view.ViewGroup.LayoutParams.MATCH_PARENT
                        lp.height = dp(52)
                        lp.topMargin = maxOf(lp.topMargin, dp(10))
                        lp.bottomMargin = maxOf(lp.bottomMargin, dp(10))
                    } else if (view is EditText) {
                        lp.width = android.view.ViewGroup.LayoutParams.MATCH_PARENT
                        lp.height = dp(56)
                        lp.topMargin = maxOf(lp.topMargin, dp(6))
                        lp.bottomMargin = maxOf(lp.bottomMargin, dp(10))
                    }
                    view.layoutParams = lp
                }
                if (view is android.view.ViewGroup) styleTree(view)
            }
        }
        styleTree(body)
        body.requestLayout()
        body.invalidate()
    }

'''

updated = 0
for path in matches:
    source = path.read_text(encoding="utf-8")
    if marker in source:
        if source.count(marker) != 1 or source.count("body.post { applyPhoneAuthTheme() }") != 2:
            raise SystemExit(f"PHONE THEME: duplicate or incomplete v4 patch in {path}")
        print("Phone auth blue/white theme already applied:", path)
        continue
    old_markers = ["BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V1", "BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V3"]
    old = next((m for m in old_markers if m in source), None)
    if old:
        start = source.index("    // " + old)
        end = source.index("    private fun showLogin() {", start)
        source = source[:start] + helper + source[end:]
        source = source.replace("BASHA_LAGBE_PHONE_AUTH_NAVY_THEME_V3", marker)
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
    print("Phone sign-in and OTP use blue buttons, white fields and light page:", path)

if updated == 0:
    print(f"Phone auth blue/white theme already applied to all {len(matches)} MainActivity.kt file(s).")
