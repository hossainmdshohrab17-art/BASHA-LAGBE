#!/usr/bin/env python3
"""Patch BASHA LAGBE's actual phone sign-in screen with a searchable country selector."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if not files: raise SystemExit("MainActivity.kt missing")
replacement=r'''    // BASHA_LAGBE_SEARCHABLE_COUNTRY_V2
    private fun showLogin() {
        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))
        body.post { applyPhoneAuthTheme() }
        note(bn("দেশ নির্বাচন করে মোবাইল নম্বর লিখুন। SMS-এর মাধ্যমে OTP পাঠানো হবে।", "Choose your country and enter your mobile number. An SMS verification code will be sent."))
        label(bn("দেশ / Country", "Country"))
        data class Country(val iso:String,val name:String,val dial:String,val flag:String)
        val dialCodes=mapOf(
            "BD" to "+880","US" to "+1","CA" to "+1","GB" to "+44","SA" to "+966","AE" to "+971",
            "IN" to "+91","PK" to "+92","QA" to "+974","KW" to "+965","OM" to "+968","BH" to "+973",
            "AF" to "+93","AU" to "+61","NZ" to "+64","SG" to "+65","MY" to "+60","ID" to "+62",
            "JP" to "+81","CN" to "+86","HK" to "+852","KR" to "+82","LK" to "+94","NP" to "+977",
            "TH" to "+66","VN" to "+84","PH" to "+63","TR" to "+90","IR" to "+98","IQ" to "+964",
            "JO" to "+962","LB" to "+961","IL" to "+972","YE" to "+967","EG" to "+20","ZA" to "+27",
            "NG" to "+234","KE" to "+254","GH" to "+233","ET" to "+251","TZ" to "+255","UG" to "+256",
            "DE" to "+49","FR" to "+33","IT" to "+39","ES" to "+34","PT" to "+351","NL" to "+31",
            "BE" to "+32","CH" to "+41","AT" to "+43","SE" to "+46","NO" to "+47","DK" to "+45",
            "FI" to "+358","IE" to "+353","GR" to "+30","PL" to "+48","CZ" to "+420","RO" to "+40",
            "UA" to "+380","RU" to "+7","KZ" to "+7","UZ" to "+998","BR" to "+55","AR" to "+54",
            "MX" to "+52","CL" to "+56","CO" to "+57","PE" to "+51","VE" to "+58","EC" to "+593",
            "CR" to "+506","PA" to "+507","DO" to "+1","JM" to "+1","TT" to "+1","CU" to "+53",
            "MA" to "+212","DZ" to "+213","TN" to "+216","LY" to "+218","SD" to "+249","SN" to "+221",
            "CI" to "+225","CM" to "+237","ZW" to "+263","ZM" to "+260","MU" to "+230","FJ" to "+679"
        )
        fun flagFor(iso:String):String {
            val out=StringBuilder()
            iso.forEach { out.appendCodePoint(0x1F1E6 + it.code - 'A'.code) }
            return out.toString()
        }
        val countries=java.util.Locale.getISOCountries().mapNotNull { iso ->
            val dial=dialCodes[iso] ?: return@mapNotNull null
            Country(iso,java.util.Locale("",iso).displayCountry,dial,flagFor(iso))
        }.sortedBy { it.name.lowercase(java.util.Locale.ROOT) }
        var selectedCountry=countries.firstOrNull { it.iso==deviceRegion() } ?: countries.first { it.iso=="US" }
        fun countryLabel(c:Country) = c.flag + "  " + c.name + " (" + c.dial + ")"
        val picker=AutoCompleteTextView(this).apply {
            setSingleLine(true); threshold=1; textSize=16f
            setPadding(dp(14),dp(8),dp(14),dp(8))
            setTextColor(Color.WHITE); setHintTextColor(Color.rgb(205,218,232))
            background=android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.rgb(18,59,99)); cornerRadius=dp(14).toFloat()
                setStroke(dp(1),Color.rgb(105,137,170))
            }
            setAdapter(ArrayAdapter(this@MainActivity,android.R.layout.simple_dropdown_item_1line,countries.map { countryLabel(it) }))
            setText(countryLabel(selectedCountry),false)
            setOnItemClickListener { parent,_,position,_ ->
                val value=parent.getItemAtPosition(position).toString()
                countries.firstOrNull { countryLabel(it)==value }?.let { selectedCountry=it }
            }
        }
        body.addView(picker,LinearLayout.LayoutParams(-1,dp(54)).apply { bottomMargin=dp(8) })
        label(bn("মোবাইল নম্বর", "Mobile number"))
        val phone=field("1 555 526 71",true)
        button(bn("OTP পাঠান", "Send OTP")) {
            val national=phone.text.toString().filter { it.isDigit() }.trimStart('0')
            val international=selectedCountry.dial+national
            if(national.length<6 || national.length>12 || !international.matches(Regex("^\\+[1-9]\\d{7,14}$"))) {
                toast(bn("সঠিক মোবাইল নম্বর লিখুন।","Enter a valid mobile number.")); return@button
            }
            pendingPhone=international
            requestOtp(international)
        }
        button(bn("ফিরে যান","Back")) {
            getSharedPreferences("basha_lagbe_welcome",Context.MODE_PRIVATE).edit().putBoolean("completed",false).apply()
            startActivity(Intent(this,WelcomeActivity::class.java)); finish()
        }
    }

'''
count=0
for p in files:
    s=p.read_text(encoding="utf-8")
    if "BASHA_LAGBE_SEARCHABLE_COUNTRY_V2" in s: count+=1; continue
    m=re.search(r'(?m)^    private fun showLogin\(\) \{',s)
    if not m: print("showLogin missing:",p); continue
    n=re.search(r'(?m)^    private fun [A-Za-z0-9_]+\(',s[m.end():])
    if not n: raise SystemExit("Could not locate showLogin end: "+str(p))
    end=m.end()+n.start()
    s=s[:m.start()]+replacement+s[end:]
    p.write_text(s,encoding="utf-8"); count+=1
    print("Patched:",p)
if not count: raise SystemExit("No MainActivity.kt patched")
