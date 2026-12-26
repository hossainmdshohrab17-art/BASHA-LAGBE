#!/usr/bin/env python3
"""Patch OTP verification UI to six individual numeric boxes."""
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if not files: raise SystemExit("MainActivity.kt missing")
for p in files:
 s=p.read_text(encoding="utf-8")
 marker="BASHA_LAGBE_REAL_OTP_ENTRY_V2"
 if marker in s:
  print("Six-box OTP entry already applied:",p); continue
 start=s.index("    private fun showOtp() {")
 end=s.index("    private fun signIn(credential: PhoneAuthCredential)",start)
 replacement=r'''    // BASHA_LAGBE_REAL_OTP_ENTRY_V2
    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP"))
        note(bn("আপনার মোবাইলে পাঠানো ৬ সংখ্যার কোড লিখুন।", "Enter the 6-digit code sent to your phone."))
        label(bn("SMS verification code", "SMS verification code"))
        val otpBoxes = ArrayList<EditText>()
        val boxRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(dp(2), dp(8), dp(2), dp(8))
        }
        repeat(6) { index ->
            val box = field("")
            box.inputType = android.text.InputType.TYPE_CLASS_NUMBER
            box.filters = arrayOf(android.text.InputFilter.LengthFilter(1))
            box.textSize = 21f
            box.gravity = Gravity.CENTER
            box.setSingleLine(true)
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {
                box.setAutofillHints("sms-otp")
            }
            box.addTextChangedListener(object : android.text.TextWatcher {
                override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
                override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {}
                override fun afterTextChanged(editable: android.text.Editable?) {
                    if (!editable.isNullOrEmpty() && index < 5) otpBoxes[index + 1].requestFocus()
                    if (index == 5 && !editable.isNullOrEmpty()) box.clearFocus()
                }
            })
            box.setOnKeyListener { _, keyCode, event ->
                if (keyCode == android.view.KeyEvent.KEYCODE_DEL &&
                    event.action == android.view.KeyEvent.ACTION_DOWN &&
                    box.text.isNullOrEmpty() && index > 0) {
                    otpBoxes[index - 1].requestFocus()
                    otpBoxes[index - 1].text?.clear()
                    true
                } else false
            }
            otpBoxes.add(box)
            val params = LinearLayout.LayoutParams(0, dp(52), 1f)
            if (index > 0) params.leftMargin = dp(5)
            if (index < 5) params.rightMargin = dp(5)
            boxRow.addView(box, params)
        }
        body.addView(boxRow, LinearLayout.LayoutParams(-1, -2))
        val status = TextView(this).apply {
            text = bn("SMS না এলে কিছুক্ষণ অপেক্ষা করে আবার পাঠান।", "If the SMS does not arrive, wait briefly and request another code.")
            textSize = 14f
            setTextColor(Color.rgb(62, 75, 94))
            setPadding(dp(3), dp(6), dp(3), dp(10))
        }
        body.addView(status)
        button(bn("যাচাই করে প্রবেশ করুন", "Verify and continue")) {
            val entered = otpBoxes.joinToString("") { it.text.toString().trim() }
            val id = verificationId
            if (id.isNullOrBlank()) {
                toast(bn("OTP অনুরোধের মেয়াদ শেষ। আবার OTP পাঠান।", "OTP request expired. Send a new code."))
            } else if (!entered.matches(Regex("[0-9]{6}"))) {
                toast(bn("৬টি ঘরে সম্পূর্ণ OTP লিখুন।", "Enter all 6 OTP digits."))
                otpBoxes.firstOrNull { it.text.isNullOrEmpty() }?.requestFocus()
            } else {
                status.text = bn("কোড যাচাই হচ্ছে…", "Verifying code…")
                signIn(PhoneAuthProvider.getCredential(id, entered))
            }
        }
        button(bn("আবার OTP পাঠান", "Resend OTP")) {
            val phone = pendingPhone
            if (phone.isNullOrBlank()) showLogin() else {
                status.text = bn("নতুন OTP পাঠানো হচ্ছে…", "Requesting a new OTP…")
                requestOtp(phone,resendToken)
            }
        }
        button(bn("ফোন নম্বর পরিবর্তন করুন", "Change phone number")) { showLogin() }
        otpBoxes.firstOrNull()?.requestFocus()
    }

'''
 s=s[:start]+replacement+s[end:]
 p.write_text(s,encoding="utf-8")
 print("Applied six separate OTP boxes:",p)
