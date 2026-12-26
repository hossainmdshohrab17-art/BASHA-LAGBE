#!/usr/bin/env python3
"""Patch BASHA LAGBE's actual phone sign-in screen with a searchable country selector."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if not files: raise SystemExit("MainActivity.kt missing")
dependency="com.googlecode.libphonenumber:libphonenumber:8.13.55"
for main_file in files:
    module_dir=next((parent for parent in main_file.parents if (parent/"build.gradle.kts").is_file() or (parent/"build.gradle").is_file()),None)
    if module_dir is None: raise SystemExit("Android module Gradle file missing for "+str(main_file))
    gradle_file=module_dir/"build.gradle.kts"
    if not gradle_file.is_file(): gradle_file=module_dir/"build.gradle"
    gradle=gradle_file.read_text(encoding="utf-8")
    if dependency not in gradle:
        match=re.search(r"(?m)^\s*dependencies\s*\{",gradle)
        if gradle_file.name.endswith(".kts"):
            line='    implementation("'+dependency+'")\n'
        else:
            line="    implementation '"+dependency+"'\n"
        if match:
            gradle=gradle[:match.end()]+"\n"+line+gradle[match.end():]
        else:
            gradle=gradle.rstrip()+"\n\ndependencies {\n"+line+"}\n"
        gradle_file.write_text(gradle,encoding="utf-8")
        print("Added complete phone-number metadata dependency:",gradle_file)
replacement=r'''    // BASHA_LAGBE_SEARCHABLE_COUNTRY_V2
    private fun showLogin() {
        base(bn("মোবাইল নম্বর দিয়ে লগইন", "Phone sign-in"))
        note(bn("দেশ নির্বাচন করে মোবাইল নম্বর লিখুন। SMS-এর মাধ্যমে OTP পাঠানো হবে।", "Choose your country and enter your mobile number. An SMS verification code will be sent."))
        label(bn("দেশ / Country", "Country"))
        data class Country(val iso:String,val name:String,val dial:String,val flag:String)
        val phoneUtil=com.google.i18n.phonenumbers.PhoneNumberUtil.getInstance()
        fun flagFor(iso:String):String {
            val out=StringBuilder()
            iso.forEach { out.appendCodePoint(0x1F1E6 + it.code - 'A'.code) }
            return out.toString()
        }
        val countries=java.util.Locale.getISOCountries().mapNotNull { iso ->
            val callingCode=phoneUtil.getCountryCodeForRegion(iso)
            if(callingCode<=0) return@mapNotNull null
            Country(iso,java.util.Locale("",iso).displayCountry,"+$callingCode",flagFor(iso))
        }.sortedBy { it.name.lowercase(java.util.Locale.ROOT) }
        // Bangladesh is the first-launch default; users can still search and select any country.
        var selectedCountry=countries.first { it.iso=="BD" }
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
        val phone=field("01XXXXXXXXX",true)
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
