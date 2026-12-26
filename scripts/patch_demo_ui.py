#!/usr/bin/env python3
"""Apply the BASHA LAGBE demo-style native Android screens to the actual build input."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
files = sorted(root.rglob("MainActivity.kt"))
if not files:
    raise SystemExit("DEMO UI PATCH: MainActivity.kt not found")
p = files[0]
s = p.read_text(encoding="utf-8")
marker = "BASHA_LAGBE_DEMO_NATIVE_UI_V1"
if marker in s:
    print("Demo native UI already applied:", p)
    raise SystemExit(0)

s = s.replace(
'''setTextColor(Color.WHITE); backgroundTintList=android.content.res.ColorStateList.valueOf(green); setOnClickListener { action() }''',
'''setTextColor(Color.WHITE); backgroundTintList=android.content.res.ColorStateList.valueOf(navy); setOnClickListener { action() }''',
1)

needle = "    private fun showHome() {"
helpers = r'''    // BASHA_LAGBE_DEMO_NATIVE_UI_V1
    private fun demoCard(title: String, subtitle: String, accent: Int = navy, action: () -> Unit) {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(14), dp(16), dp(14))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.WHITE)
                cornerRadius = dp(16).toFloat()
                setStroke(dp(1), Color.rgb(222, 230, 239))
            }
            elevation = dp(2).toFloat()
            isClickable = true
            isFocusable = true
            setOnClickListener { action() }
        }
        card.addView(TextView(this).apply {
            text = title; textSize = 16f; setTextColor(accent)
            setTypeface(null, Typeface.BOLD)
        })
        card.addView(TextView(this).apply {
            text = subtitle; textSize = 12f; setTextColor(Color.rgb(91, 105, 124))
            setPadding(0, dp(5), 0, 0)
        })
        body.addView(card, LinearLayout.LayoutParams(-1, -2).apply {
            bottomMargin = dp(10)
        })
    }

    private fun demoBottomNavigation() {
        val bar = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(dp(4), dp(8), dp(4), dp(4))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.WHITE)
                cornerRadius = dp(16).toFloat()
                setStroke(dp(1), Color.rgb(220, 229, 239))
            }
        }
        val tabs = listOf(
            bn("⌂\nহোম", "⌂\nHome") to { showHome() },
            bn("⌕\nখুঁজুন", "⌕\nExplore") to { showListings() },
            bn("＋\nপোস্ট", "＋\nPost") to { if (auth.currentUser == null) showLogin() else showAdForm() },
            bn("▤\nআমার", "▤\nMy ads") to { if (auth.currentUser == null) showLogin() else showMyListings() },
            bn("☻\nঅ্যাকাউন্ট", "☻\nAccount") to { showAccount() }
        )
        tabs.forEach { (caption, action) ->
            bar.addView(TextView(this).apply {
                text = caption; textSize = 10f; gravity = Gravity.CENTER
                setTextColor(navy); setPadding(dp(2), dp(5), dp(2), dp(5))
                isClickable = true; isFocusable = true; setOnClickListener { action() }
            }, LinearLayout.LayoutParams(0, dp(54), 1f))
        }
        body.addView(bar, LinearLayout.LayoutParams(-1, -2).apply {
            topMargin = dp(10); bottomMargin = dp(8)
        })
    }

'''
if needle not in s:
    raise SystemExit("DEMO UI PATCH: showHome anchor not found")
s = s.replace(needle, helpers + needle, 1)

start = s.index("    private fun showHome() {")
end = s.index("    // Debug builds use Google's official demo banner.", start)
home = r'''    private fun showHome() {
        base("BASHA LAGBE")
        homeVisible = true
        val user = auth.currentUser
        note(bn("আপনার নতুন ঠিকানা খুঁজে নিন", "Find a place that feels like home"))
        val searchPanel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(14), dp(12), dp(14), dp(14))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.WHITE); cornerRadius = dp(16).toFloat()
                setStroke(dp(1), Color.rgb(220, 229, 239))
            }
        }
        searchPanel.addView(TextView(this).apply {
            text = bn("কোথায় বাসা খুঁজছেন?", "Where do you want to live?")
            textSize = 16f; setTextColor(navy); setTypeface(null, Typeface.BOLD)
        })
        val searchCity = EditText(this).apply {
            hint = bn("শহর বা এলাকা লিখুন", "Enter city or area")
            textSize = 15f; setSingleLine(true); setPadding(dp(12), dp(8), dp(12), dp(8))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.rgb(246, 249, 252)); cornerRadius = dp(12).toFloat()
                setStroke(dp(1), Color.rgb(210, 220, 232))
            }
        }
        searchPanel.addView(searchCity, LinearLayout.LayoutParams(-1, dp(50)).apply { topMargin = dp(10) })
        searchPanel.addView(Button(this).apply {
            text = bn("বাসা খুঁজুন", "Search homes"); isAllCaps = false
            setTextColor(Color.WHITE); backgroundTintList = android.content.res.ColorStateList.valueOf(navy)
            setOnClickListener { showListings(searchCity.text.toString().trim()) }
        }, LinearLayout.LayoutParams(-1, dp(48)).apply { topMargin = dp(8) })
        body.addView(searchPanel, LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(14) })

        label(bn("ক্যাটাগরি", "Explore categories"))
        demoCard(bn("ভাড়ার বাসা", "Rental homes, flats and houses"), bn("ফ্ল্যাট, বাড়ি ও সম্পূর্ণ বাসা", "Flats, houses and entire homes"), navy) { showListings() }
        demoCard(bn("মেস সিট", "Mess seats"), bn("ছাত্র ও চাকরিজীবীদের থাকার জায়গা", "Shared rooms for students and workers"), green) { showListings() }
        demoCard(bn("রুম ও রুমমেট", "Rooms and roommates"), bn("রুম খুঁজুন অথবা রুমমেট খুঁজুন", "Find a room or a roommate"), Color.rgb(20, 105, 160)) { showListings() }

        label(bn("আপনি কী করতে চান?", "Quick actions"))
        demoCard(bn("বাসা ভাড়া দিতে চাই", "Post your property"), bn("বিনামূল্যে আপনার বিজ্ঞাপন প্রকাশ করুন", "Publish your listing for free"), green) {
            if (user == null) showLogin() else showAdForm()
        }
        demoCard(bn("আমার বিজ্ঞাপন", "My listings"), bn("আপনার বিজ্ঞাপন দেখুন ও পরিচালনা করুন", "View and manage your listings"), navy) {
            if (user == null) showLogin() else showMyListings()
        }
        note(if (user == null) bn("ফোন নম্বর দিয়ে লগইন করলে বিজ্ঞাপন দিতে ও যোগাযোগ করতে পারবেন।", "Sign in with your phone to post listings and contact advertisers.") else bn("লগইন: " + (user.phoneNumber ?: ""), "Signed in: " + (user.phoneNumber ?: "")))
        note(bn("বাসা খোঁজা, বিজ্ঞাপন দেওয়া ও বিজ্ঞাপন বন্ধ করা সম্পূর্ণ ফ্রি।", "Searching, posting and closing listings are completely free."))
        addHomeBannerAd()
        demoBottomNavigation()
    }

'''
s = s[:start] + home + s[end:]

old_candidates = [
    '        val phone=field("1 555 526 71",true)\\n',
    '        val phone=field("01XXXXXXXXX",true)\\n',
]
old = next((candidate for candidate in old_candidates if candidate in s), None)
new = '''        val phone=field("01XXXXXXXXX",true).apply {
            setTextColor(Color.WHITE)
            setHintTextColor(Color.rgb(205, 218, 232))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.rgb(18, 59, 99)); cornerRadius = dp(14).toFloat()
                setStroke(dp(1), Color.rgb(105, 137, 170))
            }
        }
'''
if old is None:
    # The searchable-country patch owns the field; style it in-place without changing its validation.
    pattern = r'(?m)^        val phone=field\\("01XXXXXXXXX",true\\)\\s*

s = s.replace("    private fun showListings() {", "    private fun showListings(initialCity: String = \"\") {", 1)
s = s.replace('label(bn("শহর দিয়ে খুঁজুন (ঐচ্ছিক)", "Filter by city (optional)")); val city=field("ঢাকা / Dhaka")', 'label(bn("শহর দিয়ে খুঁজুন (ঐচ্ছিক)", "Filter by city (optional)")); val city=field("ঢাকা / Dhaka").apply { setText(initialCity) }', 1)

start = s.index("    private fun showOtp() {")
end = s.index("    private fun signIn(credential: PhoneAuthCredential)", start)
otp = r'''    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP"))
        note(bn("আপনার মোবাইলে পাঠানো ৬ সংখ্যার কোড লিখুন।", "Enter the 6-digit code sent to your phone."))
        label(bn("৬ সংখ্যার OTP", "6-digit verification code"))
        val otpRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        val otpFields = ArrayList<EditText>()
        repeat(6) { index ->
            val box = EditText(this).apply {
                textSize = 22f; gravity = Gravity.CENTER
                setTextColor(navy); setHintTextColor(Color.LTGRAY)
                inputType = android.text.InputType.TYPE_CLASS_NUMBER
                isSingleLine = true
                filters = arrayOf(android.text.InputFilter.LengthFilter(1))
                background = android.graphics.drawable.GradientDrawable().apply {
                    setColor(Color.WHITE); cornerRadius = dp(10).toFloat()
                    setStroke(dp(1), Color.rgb(125, 151, 183))
                }
                hint = "•"
                setPadding(0, dp(8), 0, dp(8))
            }
            otpFields.add(box)
            otpRow.addView(box, LinearLayout.LayoutParams(0, dp(54), 1f).apply {
                if (index > 0) marginStart = dp(6)
            })
            box.addTextChangedListener(object : android.text.TextWatcher {
                override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
                override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                    if (s?.length == 1 && index < 5) otpFields[index + 1].requestFocus()
                }
                override fun afterTextChanged(s: android.text.Editable?) {}
            })
            box.setOnKeyListener { _, keyCode, event ->
                if (keyCode == android.view.KeyEvent.KEYCODE_DEL && event.action == android.view.KeyEvent.ACTION_DOWN && box.text.isNullOrEmpty() && index > 0) {
                    otpFields[index - 1].requestFocus(); otpFields[index - 1].text?.clear(); true
                } else false
            }
        }
        body.addView(otpRow, LinearLayout.LayoutParams(-1, dp(60)).apply { bottomMargin = dp(12) })
        val status = TextView(this).apply {
            text = bn("SMS না এলে কিছুক্ষণ অপেক্ষা করে আবার পাঠান।", "If the SMS does not arrive, wait briefly and request another code.")
            textSize = 13f; setTextColor(Color.rgb(62, 75, 94))
            setPadding(dp(3), dp(6), dp(3), dp(10))
        }
        body.addView(status)
        otpFields.first().requestFocus()
        button(bn("যাচাই করে প্রবেশ করুন", "Verify and continue")) {
            val entered = otpFields.joinToString("") { it.text.toString().trim() }
            val id = verificationId
            if (id.isNullOrBlank()) {
                toast(bn("OTP অনুরোধের মেয়াদ শেষ। আবার OTP পাঠান।", "OTP request expired. Send a new code."))
            } else if (!entered.matches(Regex("[0-9]{6}"))) {
                toast(bn("৬টি ঘরেই OTP লিখুন।", "Enter all 6 OTP digits."))
                otpFields.firstOrNull { it.text.isNullOrEmpty() }?.requestFocus()
            } else {
                status.text = bn("কোড যাচাই হচ্ছে…", "Verifying code…")
                signIn(PhoneAuthProvider.getCredential(id, entered))
            }
        }
        button(bn("আবার OTP পাঠান", "Resend OTP")) {
            val phone = pendingPhone
            if (phone.isNullOrBlank()) showLogin() else {
                status.text = bn("নতুন OTP পাঠানো হচ্ছে…", "Requesting a new OTP…")
                otpFields.forEach { it.text?.clear() }
                requestOtp(phone, resendToken)
            }
        }
        button(bn("ফোন নম্বর পরিবর্তন করুন", "Change phone number")) { showLogin() }
    }

'''
s = s[:start] + otp + s[end:]

p.write_text(s, encoding="utf-8")
print("Applied BASHA LAGBE demo-style home, dark phone sign-in, six separate OTP boxes:", p)

    s, count = re.subn(pattern, new.rstrip(), s, count=1)
    if count != 1:
        raise SystemExit("DEMO UI PATCH: searchable-country phone field anchor not found")
else:
    s = s.replace(old, new, 1)

s = s.replace("    private fun showListings() {", "    private fun showListings(initialCity: String = \"\") {", 1)
s = s.replace('label(bn("শহর দিয়ে খুঁজুন (ঐচ্ছিক)", "Filter by city (optional)")); val city=field("ঢাকা / Dhaka")', 'label(bn("শহর দিয়ে খুঁজুন (ঐচ্ছিক)", "Filter by city (optional)")); val city=field("ঢাকা / Dhaka").apply { setText(initialCity) }', 1)

start = s.index("    private fun showOtp() {")
end = s.index("    private fun signIn(credential: PhoneAuthCredential)", start)
otp = r'''    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP"))
        note(bn("আপনার মোবাইলে পাঠানো ৬ সংখ্যার কোড লিখুন।", "Enter the 6-digit code sent to your phone."))
        label(bn("৬ সংখ্যার OTP", "6-digit verification code"))
        val otpRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        val otpFields = ArrayList<EditText>()
        repeat(6) { index ->
            val box = EditText(this).apply {
                textSize = 22f; gravity = Gravity.CENTER
                setTextColor(navy); setHintTextColor(Color.LTGRAY)
                inputType = android.text.InputType.TYPE_CLASS_NUMBER
                isSingleLine = true
                filters = arrayOf(android.text.InputFilter.LengthFilter(1))
                background = android.graphics.drawable.GradientDrawable().apply {
                    setColor(Color.WHITE); cornerRadius = dp(10).toFloat()
                    setStroke(dp(1), Color.rgb(125, 151, 183))
                }
                hint = "•"
                setPadding(0, dp(8), 0, dp(8))
            }
            otpFields.add(box)
            otpRow.addView(box, LinearLayout.LayoutParams(0, dp(54), 1f).apply {
                if (index > 0) marginStart = dp(6)
            })
            box.addTextChangedListener(object : android.text.TextWatcher {
                override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
                override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                    if (s?.length == 1 && index < 5) otpFields[index + 1].requestFocus()
                }
                override fun afterTextChanged(s: android.text.Editable?) {}
            })
            box.setOnKeyListener { _, keyCode, event ->
                if (keyCode == android.view.KeyEvent.KEYCODE_DEL && event.action == android.view.KeyEvent.ACTION_DOWN && box.text.isNullOrEmpty() && index > 0) {
                    otpFields[index - 1].requestFocus(); otpFields[index - 1].text?.clear(); true
                } else false
            }
        }
        body.addView(otpRow, LinearLayout.LayoutParams(-1, dp(60)).apply { bottomMargin = dp(12) })
        val status = TextView(this).apply {
            text = bn("SMS না এলে কিছুক্ষণ অপেক্ষা করে আবার পাঠান।", "If the SMS does not arrive, wait briefly and request another code.")
            textSize = 13f; setTextColor(Color.rgb(62, 75, 94))
            setPadding(dp(3), dp(6), dp(3), dp(10))
        }
        body.addView(status)
        otpFields.first().requestFocus()
        button(bn("যাচাই করে প্রবেশ করুন", "Verify and continue")) {
            val entered = otpFields.joinToString("") { it.text.toString().trim() }
            val id = verificationId
            if (id.isNullOrBlank()) {
                toast(bn("OTP অনুরোধের মেয়াদ শেষ। আবার OTP পাঠান।", "OTP request expired. Send a new code."))
            } else if (!entered.matches(Regex("[0-9]{6}"))) {
                toast(bn("৬টি ঘরেই OTP লিখুন।", "Enter all 6 OTP digits."))
                otpFields.firstOrNull { it.text.isNullOrEmpty() }?.requestFocus()
            } else {
                status.text = bn("কোড যাচাই হচ্ছে…", "Verifying code…")
                signIn(PhoneAuthProvider.getCredential(id, entered))
            }
        }
        button(bn("আবার OTP পাঠান", "Resend OTP")) {
            val phone = pendingPhone
            if (phone.isNullOrBlank()) showLogin() else {
                status.text = bn("নতুন OTP পাঠানো হচ্ছে…", "Requesting a new OTP…")
                otpFields.forEach { it.text?.clear() }
                requestOtp(phone, resendToken)
            }
        }
        button(bn("ফোন নম্বর পরিবর্তন করুন", "Change phone number")) { showLogin() }
    }

'''
s = s[:start] + otp + s[end:]

p.write_text(s, encoding="utf-8")
print("Applied BASHA LAGBE demo-style home, dark phone sign-in, six separate OTP boxes:", p)
