#!/usr/bin/env python3
"""Add worldwide calling-code selection and bounded Firebase OTP state handling."""
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob('MainActivity.kt'))
if not files: raise SystemExit('MainActivity.kt missing')
marker='BASHA_LAGBE_GLOBAL_COUNTRY_OTP_V1'
for p in files:
 s=p.read_text(encoding='utf-8')
 if marker in s:
  print('Global country selector already applied:',p); continue
 start=s.index('    private fun phoneCallbacks()')
 end=s.index('    // BASHA_LAGBE_PHONE_AUTH_BLUE_WHITE_THEME_V4',start)
 block=r'''    private var otpStatusView: TextView? = null
    private var otpRequestInProgress = false

    private fun phoneCallbacks() = object: PhoneAuthProvider.OnVerificationStateChangedCallbacks() {
        override fun onVerificationCompleted(credential: PhoneAuthCredential) {
            otpRequestInProgress = false
            otpStatusView?.text = bn("ফোন নম্বর যাচাই হচ্ছে…", "Verifying phone number…")
            signIn(credential)
        }
        override fun onVerificationFailed(e: FirebaseException) {
            otpRequestInProgress = false
            otpStatusView?.text = bn("OTP পাঠানো যায়নি। নম্বর ও Firebase সেটিংস পরীক্ষা করুন।", "Could not send OTP. Check the number and Firebase settings.")
            toast(bn("OTP ব্যর্থ: ${e.localizedMessage ?: "অজানা সমস্যা"}", "OTP failed: ${e.localizedMessage ?: "Unknown error"}"))
        }
        override fun onCodeSent(id: String, token: PhoneAuthProvider.ForceResendingToken) {
            otpRequestInProgress = false
            verificationId=id
            resendToken=token
            otpStatusView?.text = bn("SMS পাঠানো হয়েছে। কোড লিখুন।", "SMS sent. Enter the code.")
            showOtp()
        }
        override fun onCodeAutoRetrievalTimeOut(id: String) {
            otpRequestInProgress = false
            otpStatusView?.text = bn("সময় শেষ। SMS না এলে আবার চেষ্টা করুন।", "Code auto-detection timed out. You can still enter the SMS code or resend.")
        }
    }

    private fun requestOtp(phone: String, token: PhoneAuthProvider.ForceResendingToken? = null) {
        if (otpRequestInProgress) return
        try {
            otpRequestInProgress = true
            pendingPhone = phone
            otpStatusView?.text = bn("OTP পাঠানো হচ্ছে…", "Sending OTP…")
            val builder=PhoneAuthOptions.newBuilder(auth).setPhoneNumber(phone)
                .setTimeout(60,TimeUnit.SECONDS).setActivity(this).setCallbacks(phoneCallbacks())
            if(token != null) builder.setForceResendingToken(token)
            PhoneAuthProvider.verifyPhoneNumber(builder.build())
        } catch(e:Exception) {
            otpRequestInProgress = false
            otpStatusView?.text = bn("OTP অনুরোধ করা যায়নি। আবার চেষ্টা করুন।", "Could not request OTP. Please try again.")
            toast(e.localizedMessage ?: "Firebase error")
        }
    }

'''
 s=s[:start]+block+s[end:]
 start=s.index('    private fun showLogin() {')
 end=s.index('    private fun showOtp() {',start)
 login=r'''    // BASHA_LAGBE_GLOBAL_COUNTRY_OTP_V1
    private fun showLogin() {
        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))
        body.post { applyPhoneAuthTheme() }
        note(bn("আপনার দেশ নির্বাচন করে মোবাইল নম্বর লিখুন।", "Choose your country and enter your phone number."))
        label(bn("দেশ / Country", "Country"))
        val regions = java.util.Locale.getISOCountries().mapNotNull { region ->
            try {
                val locale = java.util.Locale("", region)
                val callingCode = com.google.i18n.phonenumbers.PhoneNumberUtil.getInstance().getCountryCodeForRegion(region)
                if (callingCode <= 0) null else Triple(region, locale.getDisplayCountry(java.util.Locale.getDefault()), callingCode)
            } catch (_: Exception) { null }
        }.sortedBy { it.second.lowercase() }
        val regionNow = deviceRegion()
        val selectedStart = regions.indexOfFirst { it.first == regionNow }.coerceAtLeast(0)
        val countrySpinner = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item,
                regions.map { (region, name, code) -> "${region.flagEmoji()}  $name (+$code)" })
            setSelection(selectedStart)
        }
        body.addView(countrySpinner, LinearLayout.LayoutParams(-1, dp(54)).apply { bottomMargin = dp(8) })
        label(bn("মোবাইল নম্বর", "Phone number"))
        val phone = field(bn("01XXXXXXXXX", "Phone number"), true)
        phone.inputType = android.text.InputType.TYPE_CLASS_PHONE
        val status = TextView(this).apply { textSize = 13f; setTextColor(Color.rgb(80, 96, 115)); setPadding(dp(3),dp(6),dp(3),dp(8)) }
        otpStatusView = status
        body.addView(status)
        button(bn("OTP পাঠান", "Send OTP")) {
            if (otpRequestInProgress) return@button
            val selected = regions.getOrNull(countrySpinner.selectedItemPosition)
            if (selected == null) { toast(bn("দেশ নির্বাচন করুন", "Select a country")); return@button }
            val raw = phone.text.toString().trim()
            val util = com.google.i18n.phonenumbers.PhoneNumberUtil.getInstance()
            val parsed = try {
                if (raw.startsWith("+")) util.parse(raw, null) else util.parse(raw, selected.first)
            } catch (_: Exception) { null }
            if (parsed == null || !util.isValidNumber(parsed)) {
                toast(bn("সঠিক মোবাইল নম্বর লিখুন।", "Enter a valid phone number.")); return@button
            }
            val e164 = util.format(parsed, com.google.i18n.phonenumbers.PhoneNumberUtil.PhoneNumberFormat.E164)
            pendingPhone = e164
            requestOtp(e164)
        }
        button(bn("ফিরে যান", "Back")) { getSharedPreferences("basha_lagbe_welcome", Context.MODE_PRIVATE).edit().putBoolean("completed", false).apply(); startActivity(Intent(this, WelcomeActivity::class.java)); finish() }
    }

    private fun String.flagEmoji(): String = this.map { char -> Character.codePointAt(char.toString(), 0) + 127397 }
        .joinToString("") { String(Character.toChars(it)) }

'''
 s=s[:start]+login+s[end:]
 s=s.replace('val phone=field("+14155552671",true)', 'val phone=field("+8801XXXXXXXXX",true)')
 p.write_text(s,encoding='utf-8')
 print('Patched worldwide country selector and OTP state:',p)
for gradle in list(root.rglob('app/build.gradle.kts')) + list(root.rglob('app/build.gradle')):
 text=gradle.read_text(encoding='utf-8')
 dep='implementation("com.googlecode.libphonenumber:libphonenumber:8.13.55")'
 if dep not in text:
  if 'dependencies {' not in text: raise SystemExit(f'dependencies block missing in {gradle}')
  text=text.replace('dependencies {','dependencies {\n    '+dep,1)
  gradle.write_text(text,encoding='utf-8')
  print('Added libphonenumber dependency:',gradle)
