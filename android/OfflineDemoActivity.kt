package __PACKAGE__

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.Gravity
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast

/** Fully local sample-data mode: no network, Firebase or ad SDK calls. */
class OfflineDemoActivity : Activity() {
    private val navy = Color.rgb(7, 24, 56)
    private val blue = Color.rgb(25, 105, 210)
    private val ink = Color.rgb(24, 39, 58)
    private lateinit var body: LinearLayout
    private var filter = "সব"
    private var query = ""

    private data class Listing(val title: String, val area: String, val type: String, val rent: String, val details: String)
    private val samples = listOf(
        Listing("২ রুমের ফ্যামিলি বাসা", "মোহাম্মদপুর, ঢাকা", "পরিবার", "৳ ১২,০০০ / মাস", "২টি বেডরুম, ১টি বাথরুম, রান্নাঘর ও বারান্দা। এটি শুধু পরীক্ষার নমুনা বিজ্ঞাপন।"),
        Listing("মেসে ১টি সিট", "মিরপুর ১০, ঢাকা", "মেস সিট", "৳ ৩,৫০০ / মাস", "শিক্ষার্থী/চাকরিজীবীদের জন্য নমুনা সিট।"),
        Listing("রুমমেট প্রয়োজন", "উত্তরা, ঢাকা", "রুমমেট", "৳ ৫,০০০ / মাস", "শেয়ারড ফ্ল্যাটে একজন রুমমেটের জন্য নমুনা পোস্ট।"),
        Listing("ছোট পরিবারের বাসা", "আগ্রাবাদ, চট্টগ্রাম", "পরিবার", "৳ ৯,০০০ / মাস", "২ রুমের নমুনা বাসা; বাস্তব ঠিকানা বা মালিকের তথ্য নয়।"),
        Listing("মেস সিট available", "সিলেট শহর", "মেস সিট", "৳ ২,৮০০ / মাস", "শুধু অফলাইন ডেমোর জন্য কাল্পনিক বিজ্ঞাপন।")
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        showList()
    }

    private fun showList() {
        base("BASHA LAGBE — Offline Demo")
        text("ডেমো মোড: সব তথ্য ফোনের ভেতরে রাখা নমুনা ডেটা। কোনো সার্ভার/ইন্টারনেট ব্যবহার হচ্ছে না।", 14, Color.rgb(255, 245, 205), true, navy)
        val search = EditText(this).apply {
            hint = "এলাকা বা বাসার ধরন খুঁজুন"
            setSingleLine(true); textSize = 15f; setTextColor(ink); setHintTextColor(Color.GRAY)
            setPadding(dp(14), dp(8), dp(14), dp(8)); setBackgroundColor(Color.WHITE); setText(query)
        }
        body.addView(search, params(top = 10, bottom = 8, height = 52))
        search.setOnEditorActionListener { v, _, _ -> query = v.text.toString(); showList(); true }
        row(listOf("সব", "পরিবার", "মেস সিট", "রুমমেট"))
        val shown = samples.filter { (filter == "সব" || it.type == filter) && (query.isBlank() || "${it.title} ${it.area} ${it.type}".contains(query, true)) }
        text("${shown.size}টি নমুনা বিজ্ঞাপন", 14, ink, true)
        shown.forEach { item ->
            val card = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL; setPadding(dp(14), dp(12), dp(14), dp(12))
                setBackground(rounded(Color.WHITE, 14, Color.rgb(220, 228, 238)))
            }
            card.addView(TextView(this).apply { text = item.title; textSize = 18f; setTextColor(navy); setTypeface(null, Typeface.BOLD) })
            card.addView(TextView(this).apply { text = "${item.area} • ${item.type}\n${item.rent}"; textSize = 14f; setTextColor(ink); setPadding(0, dp(6), 0, dp(8)) })
            card.addView(Button(this).apply { text = "বিস্তারিত দেখুন"; isAllCaps = false; setOnClickListener { showDetails(item) } })
            body.addView(card, params(top = 8, bottom = 6))
        }
        if (shown.isEmpty()) text("কোনো নমুনা বিজ্ঞাপন পাওয়া যায়নি।", 14, ink, false)
        action("নতুন বিজ্ঞাপন পোস্ট", false, true) { Toast.makeText(this, "ডেমোতে অনলাইন পোস্ট বন্ধ। ইন্টারনেট ও OTP লাগবে।", Toast.LENGTH_LONG).show() }
        action("ডেমো বন্ধ করে স্বাগতম পাতায় ফিরুন", false, false) {
            getSharedPreferences("basha_lagbe_welcome", MODE_PRIVATE).edit().putBoolean("completed", false).apply()
            startActivity(Intent(this, WelcomeActivity::class.java)); finish()
        }
    }

    private fun showDetails(item: Listing) {
        base("বিজ্ঞাপনের বিস্তারিত")
        text(item.title, 22, navy, true)
        text("এলাকা: ${item.area}\nধরন: ${item.type}\nভাড়া: ${item.rent}", 16, ink, true)
        text(item.details, 15, ink, false)
        text("নিরাপত্তা নোট: এটি কাল্পনিক নমুনা। কোনো বাস্তব মালিক/ফোন নম্বর দেওয়া হয়নি।", 13, Color.rgb(130, 75, 0), true)
        action("ফিরে যান", false, false) { showList() }
    }

    private fun base(title: String) {
        val scroll = ScrollView(this)
        body = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(18), dp(18), dp(18), dp(26)); setBackgroundColor(Color.rgb(246, 249, 252)) }
        scroll.addView(body); setContentView(scroll)
        body.addView(TextView(this).apply { text = title; textSize = 22f; setTextColor(navy); setTypeface(null, Typeface.BOLD); gravity = Gravity.CENTER; setPadding(0, dp(8), 0, dp(14)) })
    }
    private fun text(value: String, size: Int, color: Int, bold: Boolean, background: Int? = null) {
        body.addView(TextView(this).apply {
            text = value; textSize = size.toFloat(); setTextColor(color); if (bold) setTypeface(null, Typeface.BOLD)
            if (background != null) { setPadding(dp(12), dp(10), dp(12), dp(10)); setBackground(rounded(background, 12, background)) }
            else setPadding(dp(2), dp(8), dp(2), dp(6))
        }, params(top = 5, bottom = 5))
    }
    private fun row(values: List<String>) {
        val line = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER }
        values.forEach { value ->
            line.addView(Button(this).apply {
                text = value; textSize = 11f; isAllCaps = false
                setOnClickListener { filter = value; showList() }
            }, LinearLayout.LayoutParams(0, dp(42), 1f).apply { setMargins(dp(2), dp(2), dp(2), dp(2)) })
        }
        body.addView(line)
    }
    private fun action(label: String, selected: Boolean, warning: Boolean, click: () -> Unit) {
        body.addView(Button(this).apply {
            text = label; isAllCaps = false; textSize = 14f
            setTextColor(if (selected) Color.WHITE else navy)
            background = rounded(if (selected || warning) blue else Color.WHITE, 12, blue)
            setOnClickListener { click() }
        }, params(top = 6, bottom = 6, height = 50))
    }
    private fun params(top: Int = 0, bottom: Int = 0, height: Int = -2) =
        LinearLayout.LayoutParams(-1, if (height == -2) -2 else dp(height)).apply { topMargin = dp(top); bottomMargin = dp(bottom) }
    private fun rounded(color: Int, radius: Int, stroke: Int) =
        GradientDrawable().apply { setColor(color); cornerRadius = dp(radius).toFloat(); setStroke(dp(1), stroke) }
    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()
}
