#!/usr/bin/env python3
"""Bring Android listing, detail, My Posts and Account screens closer to the approved 10-screen reference."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
main = next(root.rglob("MainActivity.kt"), None)
welcome = next(root.rglob("WelcomeActivity.kt"), None)
if not main or not welcome:
    raise SystemExit("Reference screen patch: Android activities not found")
s = main.read_text(encoding="utf-8")
marker = "BASHA_LAGBE_REFERENCE_SCREENS_V1"
if marker not in s:
    anchor = "    private fun showHome() {"
    helper = r'''
    // BASHA_LAGBE_REFERENCE_SCREENS_V1
    private fun referenceHousePanel(caption: String, height: Int = 118): LinearLayout {
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(dp(10), dp(10), dp(10), dp(10))
            background = android.graphics.drawable.GradientDrawable(
                android.graphics.drawable.GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.rgb(190, 222, 250), Color.rgb(232, 244, 255), Color.rgb(20, 82, 180))
            ).apply { cornerRadius = dp(14).toFloat() }
        }
        panel.addView(TextView(this).apply {
            text = "⌂"
            textSize = 58f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(18, 59, 99))
            setTypeface(null, Typeface.BOLD)
        })
        panel.addView(TextView(this).apply {
            text = caption
            textSize = 12f
            gravity = Gravity.CENTER
            setTextColor(Color.rgb(18, 59, 99))
            setTypeface(null, Typeface.BOLD)
        })
        panel.layoutParams = LinearLayout.LayoutParams(-1, dp(height))
        return panel
    }

    private fun referenceListingCard(x: JSONObject, onOpen: () -> Unit): LinearLayout {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(10), dp(10), dp(10), dp(10))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(Color.WHITE); cornerRadius = dp(15).toFloat()
                setStroke(dp(1), Color.rgb(220, 229, 239))
            }
            isClickable = true; isFocusable = true; setOnClickListener { onOpen() }
        }
        card.addView(referenceHousePanel(bn("বাসার ছবি", "Property photo"), 104))
        card.addView(TextView(this).apply {
            text = x.optString("title")
            textSize = 16f; setTextColor(navy); setTypeface(null, Typeface.BOLD)
            setPadding(dp(2), dp(8), dp(2), dp(2))
        })
        card.addView(TextView(this).apply {
            text = formatMoney(x.optString("rentAmount"), x.optString("currency", "BDT")) + " / " + bn("মাস", "month")
            textSize = 17f; setTextColor(green); setTypeface(null, Typeface.BOLD)
        })
        card.addView(TextView(this).apply {
            text = "⌖ " + x.optString("area") + ", " + x.optString("city") +
                "   •   " + x.optString("listingType")
            textSize = 12f; setTextColor(Color.DKGRAY); setPadding(0, dp(3), 0, dp(3))
        })
        return card
    }

    private fun showListingDetails(x: JSONObject) {
        base(bn("বিস্তারিত পাতা", "Listing details"))
        body.addView(referenceHousePanel(bn("বাসার ছবি", "Property photo"), 220))
        note(x.optString("title"))
        body.addView(TextView(this).apply {
            text = formatMoney(x.optString("rentAmount"), x.optString("currency", "BDT")) + " / " + bn("মাস", "month")
            textSize = 23f; setTextColor(green); setTypeface(null, Typeface.BOLD)
        })
        demoCard(bn("এলাকা", "Location"), x.optString("area") + ", " + x.optString("city"), navy) {}
        demoCard(bn("ধরন", "Type"), x.optString("listingType"), navy) {}
        demoCard(bn("বিস্তারিত", "Description"), x.optString("description").ifBlank { bn("বিজ্ঞাপনদাতার দেওয়া অতিরিক্ত তথ্য নেই।", "No additional description supplied.") }, navy) {}
        val id = x.optString("id")
        button(bn("কল করুন", "Call")) {
            if (auth.currentUser == null) showLogin()
            else runApi("/api/listings/$id/contact") { code, data ->
                if (code == 200) android.app.AlertDialog.Builder(this@MainActivity)
                    .setMessage(data.optString("contactPhoneE164").ifBlank { data.optString("advertiserPhoneE164") })
                    .setPositiveButton("OK", null).show()
                else toast(data.optString("error", bn("যোগাযোগ পাওয়া যায়নি", "Contact unavailable")))
            }
        }
        button(bn("মেসেজ করুন", "Message")) { toast(bn("যোগাযোগের নম্বর দেখুন ব্যবহার করুন।", "Use View contact number to reach the advertiser.")) }
        button(bn("ফিরে যান", "Back")) { showListings() }
    }

    private fun showBrandScreen() {
        base("BASHA LAGBE")
        body.addView(referenceHousePanel(bn("সবার জন্য ঘর, সবার জন্য বাসা", "A better home for everyone"), 260))
        note(bn("Find • Rent • Share", "Find • Rent • Share"))
        note(bn("Together for a Better Home", "Together for a Better Home"))
        button(bn("হোমে ফিরুন", "Return home")) { showHome() }
    }

'''
    if anchor not in s:
        raise SystemExit("Reference screen patch: showHome anchor missing")
    s = s.replace(anchor, helper + anchor, 1)

# Replace plain text result cards with image-led cards and detail navigation.
old = '''                    val item=LinearLayout(this).apply { orientation=LinearLayout.VERTICAL; setPadding(14,14,14,14); setBackgroundColor(Color.WHITE) }
                    item.addView(TextView(this).apply { text="${x.optString("title")}\\n${x.optString("city")} • ${x.optString("area")}\\n${formatMoney(x.optString("rentAmount"), x.optString("currency", "BDT"))} / ${bn("মাস", "month")}\\n${x.optString("listingType")}"; textSize=16f; setTextColor(navy) })
'''
new = '''                    val item=referenceListingCard(x) { showListingDetails(x) }
'''
if old in s:
    s = s.replace(old, new, 1)
elif "referenceListingCard(x)" not in s:
    raise SystemExit("Reference screen patch: listing card anchor missing")

# Add My Posts reference-style image cards and make the listing itself open details.
old2 = '''                item.addView(TextView(this).apply { text="${x.optString("title")} • ${x.optString("city")} • ${formatMoney(x.optString("rentAmount"), x.optString("currency", "BDT"))} • ${x.optString("status")}"; textSize=15f; setTextColor(navy) })
'''
new2 = '''                item.addView(referenceHousePanel(bn("বাসার ছবি", "Property photo"), 92))
                item.addView(TextView(this).apply { text="${x.optString("title")} • ${x.optString("city")} • ${formatMoney(x.optString("rentAmount"), x.optString("currency", "BDT"))} • ${x.optString("status")}"; textSize=15f; setTextColor(navy); setTypeface(null, Typeface.BOLD); setOnClickListener { showListingDetails(x) } })
'''
if old2 in s: s = s.replace(old2, new2, 1)
elif "referenceHousePanel(bn(\"বাসার ছবি\"" not in s:
    raise SystemExit("Reference screen patch: My Posts card anchor missing")

# Account page uses the reference's profile header and menu rows.
old3 = '''        note(if(u==null) bn("লগইন করা হয়নি", "Not signed in") else "${u.phoneNumber ?: ""}\\nIdentity: $identityStatus")
'''
new3 = '''        val profile = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER; setPadding(dp(12), dp(14), dp(12), dp(14)); setBackgroundColor(Color.WHITE) }
        profile.addView(TextView(this).apply { text = "●"; textSize = 48f; setTextColor(Color.rgb(35, 139, 231)); gravity = Gravity.CENTER })
        profile.addView(TextView(this).apply { text = u?.phoneNumber ?: bn("লগইন করা হয়নি", "Not signed in"); textSize = 16f; setTextColor(navy); setTypeface(null, Typeface.BOLD); gravity = Gravity.CENTER })
        profile.addView(TextView(this).apply { text = bn("পরিচয় যাচাই: $identityStatus", "Identity status: $identityStatus"); textSize = 12f; setTextColor(if (identityStatus == "verified") green else Color.DKGRAY); gravity = Gravity.CENTER })
        body.addView(profile, LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(12) })
        note(bn("অ্যাকাউন্ট সেটিংস", "Account settings"))
'''
if old3 in s: s = s.replace(old3, new3, 1)
elif "অ্যাকাউন্ট সেটিংস" not in s:
    raise SystemExit("Reference screen patch: Account profile anchor missing")

# Brand screen is reachable from Account.
if 'button(bn("ব্র্যান্ড স্ক্রিন", "Brand screen"))' not in s:
    anchor4 = '        button(bn("হোম", "Home")) { showHome() }\n    }\n    private fun setLanguage'
    replacement4 = '        button(bn("ব্র্যান্ড স্ক্রিন", "Brand screen")) { showBrandScreen() }\n        button(bn("হোম", "Home")) { showHome() }\n    }\n    private fun setLanguage'
    if anchor4 in s: s = s.replace(anchor4, replacement4, 1)

main.write_text(s, encoding="utf-8")

w = welcome.read_text(encoding="utf-8")
wmarker = "BASHA_LAGBE_REFERENCE_WELCOME_ART_V1"
if wmarker not in w:
    anchor = '        root.addView(brand, matchWrap())'
    art = '''
        // BASHA_LAGBE_REFERENCE_WELCOME_ART_V1
        val hero = TextView(this).apply {
            text = "⌂\\n🏢  🏠  🏢"
            textSize = 42f
            gravity = Gravity.CENTER
            setTextColor(navy)
            setPadding(dp(8), dp(12), dp(8), dp(12))
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.rgb(190, 222, 250), Color.WHITE, Color.rgb(215, 235, 255))
            ).apply { cornerRadius = dp(18).toFloat() }
        }
        root.addView(hero, LinearLayout.LayoutParams(-1, dp(170)).apply { topMargin = dp(12) })
'''
    if anchor not in w: raise SystemExit("Reference screen patch: Welcome brand anchor missing")
    w = w.replace(anchor, anchor + art, 1)
welcome.write_text(w, encoding="utf-8")
print("Reference screen patch applied to:", main, "and", welcome)
