#!/usr/bin/env python3
"""Apply a functional blue/white/green dashboard matching the approved home-screen concept."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
files = sorted(root.rglob("MainActivity.kt"))
if not files:
    raise SystemExit("HOME DASHBOARD: MainActivity.kt not found")

replacement = r'''    // BASHA_LAGBE_HOME_DASHBOARD_V1
    private fun showHome() {
        base("")
        homeVisible = true
        val blue = Color.rgb(25, 82, 220)
        val ink = Color.rgb(18, 54, 112)
        val muted = Color.rgb(100, 116, 139)
        val white = Color.WHITE

        val top = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL }
        top.addView(TextView(this).apply {
            text = "📍 " + bn("ঢাকা", "Dhaka") + "  ▾"
            textSize = 16f; setTextColor(ink); typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(12), dp(9), dp(12), dp(9))
            background = android.graphics.drawable.GradientDrawable().apply { setColor(white); cornerRadius = dp(22).toFloat() }
        }, LinearLayout.LayoutParams(0, -2, 1f))
        top.addView(TextView(this).apply { text = "🔔"; textSize = 21f; gravity = Gravity.CENTER; setTextColor(ink) },
            LinearLayout.LayoutParams(dp(48), dp(44)))
        body.addView(top, LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(14) })

        val hero = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; setPadding(dp(18), dp(18), dp(18), dp(18))
            background = android.graphics.drawable.GradientDrawable(
                android.graphics.drawable.GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.rgb(18, 75, 166), Color.rgb(35, 119, 226))
            ).apply { cornerRadius = dp(18).toFloat() }
        }
        hero.addView(TextView(this).apply {
            text = bn("সুন্দর বাসা\\nএখন আরও সহজে!", "A better home\\nis easier to find!")
            textSize = 23f; setTextColor(white); typeface = Typeface.DEFAULT_BOLD
        })
        hero.addView(TextView(this).apply {
            text = bn("আপনার প্রয়োজনের বাসা, মেস সিট ও রুমমেট খুঁজুন।", "Find homes, mess seats and roommates.")
            textSize = 14f; setTextColor(white); setPadding(0, dp(8), 0, dp(10))
        })
        hero.addView(Button(this).apply {
            text = bn("খুঁজুন এখনই  →", "Explore now  →"); isAllCaps = false
            setTextColor(ink); backgroundTintList = android.content.res.ColorStateList.valueOf(Color.rgb(255, 213, 64))
            setOnClickListener { showListings() }
        }, LinearLayout.LayoutParams(-1, dp(48)))
        body.addView(hero, LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(14) })

        val search = EditText(this).apply {
            hint = bn("কোথায় বাসা খুঁজছেন?", "Where do you need a home?")
            textSize = 15f; isSingleLine = true; setTextColor(ink); setHintTextColor(muted)
            setPadding(dp(14), dp(8), dp(14), dp(8))
            background = android.graphics.drawable.GradientDrawable().apply {
                setColor(white); cornerRadius = dp(14).toFloat(); setStroke(dp(1), Color.rgb(213, 223, 237))
            }
            setCompoundDrawablesWithIntrinsicBounds(android.R.drawable.ic_menu_search, 0, 0, 0)
            setOnEditorActionListener { _, _, _ -> showListings(); true }
        }
        body.addView(search, LinearLayout.LayoutParams(-1, dp(52)).apply { bottomMargin = dp(14) })

        val categories = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER }
        fun category(label: String, glyph: String, color: Int) {
            val tile = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER; setPadding(dp(4), dp(10), dp(4), dp(10))
                background = android.graphics.drawable.GradientDrawable().apply { setColor(color); cornerRadius = dp(14).toFloat() }
                isClickable = true; isFocusable = true; setOnClickListener { showListings() }
            }
            tile.addView(TextView(this).apply { text = glyph; textSize = 25f; setTextColor(white); gravity = Gravity.CENTER })
            tile.addView(TextView(this).apply { text = label; textSize = 13f; setTextColor(white); typeface = Typeface.DEFAULT_BOLD; gravity = Gravity.CENTER })
            categories.addView(tile, LinearLayout.LayoutParams(0, dp(88), 1f).apply { marginStart = dp(4); marginEnd = dp(4) })
        }
        category(bn("বাসা", "Home"), "⌂", Color.rgb(224, 77, 69))
        category(bn("মেস সিট", "Mess seat"), "▤", blue)
        category(bn("রুমমেট", "Roommate"), "♧", Color.rgb(24, 166, 105))
        body.addView(categories, LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(18) })

        body.addView(TextView(this).apply {
            text = bn("আপনার BASHA LAGBE", "Your BASHA LAGBE")
            textSize = 19f; setTextColor(ink); typeface = Typeface.DEFAULT_BOLD
        })
        body.addView(TextView(this).apply {
            text = bn("বাসা খুঁজুন, বিজ্ঞাপন দিন—সবই বিনামূল্যে।", "Find a place or post a listing—always free.")
            textSize = 13f; setTextColor(muted); setPadding(0, dp(4), 0, dp(8))
        })
        val user = auth.currentUser
        body.addView(Button(this).apply {
            text = if (user == null) bn("ফোন নম্বর দিয়ে লগইন করুন", "Sign in with phone") else bn("＋ নতুন পোস্ট করুন", "＋ Create a listing")
            isAllCaps = false; setTextColor(white)
            backgroundTintList = android.content.res.ColorStateList.valueOf(if (user == null) blue else Color.rgb(24, 166, 105))
            setOnClickListener { if (auth.currentUser == null) showLogin() else showAdForm() }
        }, LinearLayout.LayoutParams(-1, dp(50)).apply { topMargin = dp(5) })

        val nav = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER; setPadding(0, dp(8), 0, dp(4)) }
        fun navItem(label: String, glyph: String, action: () -> Unit) {
            nav.addView(TextView(this).apply {
                text = "$glyph\\n$label"; textSize = 11f; gravity = Gravity.CENTER; setTextColor(blue)
                typeface = Typeface.DEFAULT_BOLD; setPadding(dp(2), dp(6), dp(2), dp(6)); setOnClickListener { action() }
            }, LinearLayout.LayoutParams(0, dp(54), 1f))
        }
        navItem(bn("হোম", "Home"), "⌂") { showHome() }
        navItem(bn("আমার পোস্ট", "My posts"), "▤") { if (auth.currentUser == null) showLogin() else showMyListings() }
        navItem(bn("বার্তা", "Messages"), "✉") { toast(bn("বার্তা সুবিধা শিগগিরই আসছে।", "Messaging is coming soon.")) }
        navItem(bn("অ্যাকাউন্ট", "Account"), "●") { showAccount() }
        body.addView(nav, LinearLayout.LayoutParams(-1, -2).apply { topMargin = dp(14) })
        addHomeBannerAd()
    }
'''
for path in files:
    src = path.read_text(encoding="utf-8")
    if "BASHA_LAGBE_HOME_DASHBOARD_V1" in src:
        print("Home dashboard already present:", path)
        continue
    start = src.find("    private fun showHome() {")
    end = src.find("    // Debug builds use Google's official demo banner.", start)
    if start < 0 or end < 0:
        raise SystemExit(f"HOME DASHBOARD: safe showHome boundaries missing in {path}")
    path.write_text(src[:start] + replacement + "\n" + src[end:], encoding="utf-8")
    print("Applied home dashboard:", path)
