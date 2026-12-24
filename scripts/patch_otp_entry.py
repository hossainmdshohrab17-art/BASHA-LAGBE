#!/usr/bin/env python3
"""Replace the OTP placeholder with a real six-digit verification entry screen."""
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if not files: raise SystemExit("MainActivity.kt missing")
for p in files:
 s=p.read_text(encoding="utf-8")
 marker="BASHA_LAGBE_REAL_OTP_ENTRY_V1"
 if marker in s:
  print("Real OTP entry screen already applied:",p); continue
 start=s.index("    private fun showOtp() {")
 end=s.index("    private fun signIn(credential: PhoneAuthCredential)",start)
 replacement=r'''    // BASHA_LAGBE_REAL_OTP_ENTRY_V1
    private fun showOtp() {
        base(bn("OTP যাচাই", "Verify OTP"))
        body.post { applyPhoneAuthTheme() }
        note(bn("আপনার মোবাইলে পাঠানো ৬ সংখ্যার কোড লিখুন।", "Enter the 6-digit code sent to your phone."))
        label(bn("SMS verification code", "SMS verification code"))
        val code = field(bn("৬ সংখ্যার OTP", "6-digit code"))
        code.inputType = android.text.InputType.TYPE_CLASS_NUMBER
        code.filters = arrayOf(android.text.InputFilter.LengthFilter(6))
        if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {
            code.setAutofillHints(android.view.View.AUTOFILL_HINT_SMS_OTP)
        }
        code.requestFocus()
        val status = TextView(this).apply {
            text = bn("SMS না এলে কিছুক্ষণ অপেক্ষা করে আবার পাঠান।", "If the SMS does not arrive, wait briefly and request another code.")
            textSize = 14f
            setTextColor(Color.rgb(62, 75, 94))
            setPadding(dp(3), dp(6), dp(3), dp(10))
        }
        body.addView(status)
        button(bn("যাচাই করে প্রবেশ করুন", "Verify and continue")) {
            val entered = code.text.toString().trim()
            val id = verificationId
            if (id.isNullOrBlank()) {
                toast(bn("OTP অনুরোধের মেয়াদ শেষ। আবার OTP পাঠান।", "OTP request expired. Send a new code."))
            } else if (!entered.matches(Regex("[0-9]{6}"))) {
                toast(bn("৬ সংখ্যার OTP লিখুন।", "Enter the 6-digit OTP."))
                code.requestFocus()
            } else {
                status.text = bn("কোড যাচাই হচ্ছে…", "Verifying code…")
                signIn(PhoneAuthProvider.getCredential(id, entered))
            }
        }
        button(bn("আবার OTP পাঠান", "Resend OTP")) {
            val phone = pendingPhone
            if (phone.isNullOrBlank()) showLogin() else {
                status.text = bn("নতুন OTP পাঠানো হচ্ছে…", "Requesting a new OTP…")
                requestOtp(phone, resendToken)
            }
        }
        button(bn("ফোন নম্বর পরিবর্তন করুন", "Change phone number")) { showLogin() }
    }

'''
 s=s[:start]+replacement+s[end:]
 p.write_text(s,encoding="utf-8")
 print("Applied six-digit OTP entry screen:",p)
