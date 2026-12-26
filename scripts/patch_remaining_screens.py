#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if len(files)!=1: raise SystemExit(f"Expected one MainActivity.kt, found {len(files)}")
p=files[0]; s=p.read_text(encoding="utf-8")
marker="BASHA_LAGBE_REMAINING_SCREENS_V1"
if marker in s: print("Remaining screens already patched"); raise SystemExit(0)

card='val item=LinearLayout(this).apply { orientation=LinearLayout.VERTICAL; setPadding(14,14,14,14); setBackgroundColor(Color.WHITE) }'
card_new='''val item=LinearLayout(this).apply {
                        orientation=LinearLayout.VERTICAL; setPadding(dp(16),dp(14),dp(16),dp(14))
                        background=android.graphics.drawable.GradientDrawable().apply {
                            setColor(Color.WHITE); cornerRadius=dp(16).toFloat()
                            setStroke(dp(1),Color.rgb(222,230,239))
                        }
                        elevation=dp(2).toFloat(); isClickable=true; isFocusable=true
                        setOnClickListener { showListingDetails(x) }
                    }'''
if card not in s: raise SystemExit("Search result card line missing")
s=s.replace(card,card_new,1)

contact='''item.addView(Button(this).apply { text=bn("যোগাযোগের নম্বর দেখুন", "View contact number");'''
details_button='''item.addView(Button(this).apply {
                        text=bn("বিস্তারিত দেখুন","View details"); isAllCaps=false
                        setTextColor(Color.WHITE); backgroundTintList=android.content.res.ColorStateList.valueOf(navy)
                        setOnClickListener { showListingDetails(x) }
                    })
                    item.addView(Button(this).apply { text=bn("যোগাযোগের নম্বর দেখুন", "View contact number");'''
if contact not in s: raise SystemExit("Search contact button line missing")
s=s.replace(contact,details_button,1)

anchor="    private fun showReportDialog(listingId: String) {"
details=r'''    // BASHA_LAGBE_REMAINING_SCREENS_V1
    private fun showListingDetails(listing: JSONObject) {
        val id=listing.optString("id")
        base(bn("বিজ্ঞাপনের বিস্তারিত","Listing details"))
        demoCard(listing.optString("title"),listing.optString("listingType")+" • "+listing.optString("city")+" • "+listing.optString("area"),navy) {}
        label(bn("মাসিক ভাড়া","Monthly rent"))
        note(formatMoney(listing.optString("rentAmount"),listing.optString("currency","BDT"))+" / "+bn("মাস","month"))
        label(bn("অবস্থান","Location"))
        note(listing.optString("city")+", "+listing.optString("area"))
        label(bn("বিজ্ঞাপনের ধরন","Listing type"))
        note(listing.optString("listingType"))
        label(bn("বিস্তারিত","Description"))
        note(listing.optString("description").ifBlank { bn("বিস্তারিত দেওয়া হয়নি।","No description provided.") })
        button(bn("যোগাযোগের নম্বর দেখুন","View contact number")) {
            if(auth.currentUser==null) showLogin()
            else runApi("/api/listings/$id/contact") { code,data ->
                if(code==200) android.app.AlertDialog.Builder(this)
                    .setTitle(bn("যোগাযোগ","Contact"))
                    .setMessage(data.optString("contactPhoneE164").ifBlank { bn("নম্বর পাওয়া যায়নি।","Contact unavailable.") })
                    .setPositiveButton("OK",null).show()
                else toast(data.optString("error",bn("যোগাযোগ পাওয়া যায়নি","Contact unavailable")))
            }
        }
        button(bn("বিজ্ঞাপনটি রিপোর্ট করুন","Report this listing")) {
            if(auth.currentUser==null) showLogin() else showReportDialog(id)
        }
        button(bn("ফলাফলে ফিরে যান","Back to results")) { showListings(listing.optString("city")) }
        demoBottomNavigation()
    }

'''
if anchor not in s: raise SystemExit("Detail insertion anchor missing")
s=s.replace(anchor,details+anchor,1)

mycard='''val item=LinearLayout(this).apply { orientation=LinearLayout.VERTICAL; setPadding(12,10,12,10); setBackgroundColor(Color.WHITE) }'''
mycardnew='''val item=LinearLayout(this).apply {
                orientation=LinearLayout.VERTICAL; setPadding(dp(16),dp(14),dp(16),dp(14))
                background=android.graphics.drawable.GradientDrawable().apply {
                    setColor(Color.WHITE); cornerRadius=dp(16).toFloat()
                    setStroke(dp(1),Color.rgb(222,230,239))
                }; elevation=dp(2).toFloat()
            }'''
if mycard not in s: raise SystemExit("My listings card line missing")
s=s.replace(mycard,mycardnew,1)

s=s.replace('''        button(bn("নতুন বিজ্ঞাপন", "New listing")) { showAdForm() }; button(bn("হোম", "Home")) { showHome() }
    }

    private fun showAccount()''',
'''        button(bn("নতুন বিজ্ঞাপন", "New listing")) { showAdForm() }
        demoBottomNavigation()
    }

    private fun showAccount()''',1)
s=s.replace('''        button(bn("হোম", "Home")) { showHome() }
    }
    private fun setLanguage''',
'''        demoBottomNavigation()
    }
    private fun setLanguage''',1)
s=s.replace('''        button(bn("খুঁজুন", "Search")) { load() }; load()
        button(bn("হোম", "Home")) { showHome() }
    }

    // BASHA_LAGBE_REMAINING_SCREENS_V1''',
'''        button(bn("খুঁজুন", "Search")) { load() }; load()
        demoBottomNavigation()
    }

    // BASHA_LAGBE_REMAINING_SCREENS_V1''',1)
s=s.replace('''        button(bn("পরিচয় যাচাইয়ের অবস্থা", "Identity status")) { showIdentity() }
        button(bn("হোম", "Home")) { showHome() }
    }

    private fun promptSuperAdminPassword()''',
'''        button(bn("পরিচয় যাচাইয়ের অবস্থা", "Identity status")) { showIdentity() }
        demoBottomNavigation()
    }

    private fun promptSuperAdminPassword()''',1)

s=s.replace('''        base(bn("অ্যাকাউন্ট", "Account")); val u=auth.currentUser
        note(if(u==null) bn("লগইন করা হয়নি", "Not signed in") else "__DOLLAR__{u.phoneNumber ?: ""}\\nIdentity: $identityStatus")''',
'''        base(bn("অ্যাকাউন্ট", "Account")); val u=auth.currentUser
        demoCard(bn("আপনার অ্যাকাউন্ট","Your account"),if(u==null) bn("লগইন করা হয়নি","Not signed in") else (u.phoneNumber ?: ""),navy) {}
        note(if(u==null) bn("লগইন করা হয়নি", "Not signed in") else "__DOLLAR__{u.phoneNumber ?: ""}\\nIdentity: $identityStatus")''',1)

s=s.replace("__DOLLAR__","$")
account_anchor='''        note(if(u==null) bn("লগইন করা হয়নি", "Not signed in") else "${u.phoneNumber ?: ""}\\nIdentity: $identityStatus")'''
account_new='''        note(if(u==null) bn("লগইন করা হয়নি", "Not signed in") else "${u.phoneNumber ?: ""}\\nIdentity: $identityStatus")
        demoCard(bn("আপনার অ্যাকাউন্ট","Your account"),if(u==null) bn("লগইন করা হয়নি","Not signed in") else (u.phoneNumber ?: ""),navy) {}'''
if account_anchor not in s: raise SystemExit("Account header anchor missing in patch script")
s=s.replace(account_anchor,account_new,1)
s=s.replace('''        button(bn("নতুন বিজ্ঞাপন", "New listing")) { showAdForm() }; button(bn("হোম", "Home")) { showHome() }
    }

    private fun showAccount()''','''        button(bn("নতুন বিজ্ঞাপন", "New listing")) { showAdForm() }
        demoBottomNavigation()
    }

    private fun showAccount()''',1)
s=s.replace('''        button(bn("হোম", "Home")) { showHome() }
    }
    private fun setLanguage''','''        demoBottomNavigation()
    }
    private fun setLanguage''',1)
s=s.replace('''        button(bn("খুঁজুন", "Search")) { load() }; load()
        button(bn("হোম", "Home")) { showHome() }
    }

    // BASHA_LAGBE_REMAINING_SCREENS_V1''','''        button(bn("খুঁজুন", "Search")) { load() }; load()
        demoBottomNavigation()
    }

    // BASHA_LAGBE_REMAINING_SCREENS_V1''',1)
p.write_text(s,encoding="utf-8")
print("Patched search results, listing details, My Listings, Account and navigation:",p)
