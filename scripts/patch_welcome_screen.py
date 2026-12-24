#!/usr/bin/env python3
"""Inject an idempotent first-launch welcome/language/intent screen into the Android app."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1]).resolve()
manifests = list(root.rglob("src/main/AndroidManifest.xml"))
if not manifests:
    raise SystemExit("WELCOME PATCH: AndroidManifest.xml not found")
manifest = manifests[0]
module = manifest.parents[2]
gradle = next((p for p in (module / "build.gradle.kts", module / "build.gradle") if p.is_file()), None)
if not gradle:
    raise SystemExit("WELCOME PATCH: Android Gradle file not found")
gradle_text = gradle.read_text(encoding="utf-8")
match = re.search(r'\bnamespace\s*(?:=\s*)?["\']([^"\']+)["\']', gradle_text)
tree = ET.parse(manifest)
mroot = tree.getroot()
android = "{http://schemas.android.com/apk/res/android}"
package = match.group(1) if match else mroot.get("package")
if not package:
    raise SystemExit("WELCOME PATCH: could not determine Android namespace/package")

app = mroot.find("application")
if app is None:
    raise SystemExit("WELCOME PATCH: application element missing")

launcher = None
launcher_name = None
for activity in list(app):
    if activity.tag not in ("activity", "activity-alias"):
        continue
    for filt in activity.findall("intent-filter"):
        actions = {x.get(android + "name") for x in filt.findall("action")}
        cats = {x.get(android + "name") for x in filt.findall("category")}
        if "android.intent.action.MAIN" in actions and "android.intent.category.LAUNCHER" in cats:
            launcher = activity
            launcher_name = activity.get(android + "name")
            break
    if launcher is not None:
        break
if launcher is None or not launcher_name:
    raise SystemExit("WELCOME PATCH: existing launcher activity not found")
if launcher_name in (".WelcomeActivity", package + ".WelcomeActivity"):
    java_dir_existing = module / "src" / "main" / "java" / Path(*package.split("."))
    existing_source = java_dir_existing / "WelcomeActivity.kt"
    existing_text = existing_source.read_text(encoding="utf-8") if existing_source.is_file() else ""
    existing_target = re.search(r'private val targetActivity = "([^"]+)"', existing_text)
    target = existing_target.group(1) if existing_target else None
elif launcher.tag == "activity-alias":
    target = launcher.get(android + "targetActivity")
else:
    target = launcher_name
if not target:
    raise SystemExit("WELCOME PATCH: launcher target activity missing")
if target.startswith("."):
    target_class = package + target
elif "." not in target:
    target_class = package + "." + target
else:
    target_class = target

# Remove only the old MAIN/LAUNCHER filter; preserve every other activity filter.
for filt in list(launcher.findall("intent-filter")):
    actions = {x.get(android + "name") for x in filt.findall("action")}
    cats = {x.get(android + "name") for x in filt.findall("category")}
    if "android.intent.action.MAIN" in actions and "android.intent.category.LAUNCHER" in cats:
        launcher.remove(filt)

welcome_name = ".WelcomeActivity"
for node in list(app):
    if node.tag == "activity" and node.get(android + "name") in (welcome_name, package + welcome_name):
        app.remove(node)
welcome = ET.SubElement(app, "activity", {
    android + "name": welcome_name,
    android + "exported": "true",
    android + "label": "BASHA LAGBE",
})
intent_filter = ET.SubElement(welcome, "intent-filter")
ET.SubElement(intent_filter, "action", {android + "name": "android.intent.action.MAIN"})
ET.SubElement(intent_filter, "category", {android + "name": "android.intent.category.LAUNCHER"})
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
ET.indent(tree, space="    ")
tree.write(manifest, encoding="utf-8", xml_declaration=True)

java_dir = module / "src" / "main" / "java" / Path(*package.split("."))
java_dir.mkdir(parents=True, exist_ok=True)
source = r'''package __PACKAGE__

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.Spinner
import android.widget.TextView
import java.util.Locale

class WelcomeActivity : Activity() {
    private val targetActivity = "__TARGET__"
    private val prefs by lazy { getSharedPreferences("basha_lagbe_welcome", MODE_PRIVATE) }
    private var language = "en"
    private var role = ""
    private lateinit var content: LinearLayout

    private data class Language(val code: String, val nativeName: String)
    private val languages = listOf(
        Language("bn", "বাংলা"), Language("en", "English"), Language("ar", "العربية"),
        Language("hi", "हिन्दी"), Language("ur", "اردو"), Language("es", "Español"),
        Language("fr", "Français"), Language("pt", "Português"), Language("id", "Bahasa Indonesia"),
        Language("zh", "中文"), Language("tr", "Türkçe"), Language("ru", "Русский")
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        if (prefs.getBoolean("completed", false)) {
            openMain()
            return
        }
        val device = Locale.getDefault().language
        language = if (languages.any { it.code == device }) device else "en"
        render()
    }

    private fun tr(bn: String, en: String, ar: String, hi: String, ur: String, es: String, fr: String, pt: String, id: String, zh: String, tr: String, ru: String): String =
        when (language) {
            "bn" -> bn; "ar" -> ar; "hi" -> hi; "ur" -> ur; "es" -> es; "fr" -> fr
            "pt" -> pt; "id" -> id; "zh" -> zh; "tr" -> tr; "ru" -> ru; else -> en
        }

    private fun render() {
        val bg = Color.rgb(246, 249, 252)
        val navy = Color.rgb(18, 54, 112)
        val blue = Color.rgb(20, 82, 220)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(22), dp(26), dp(22), dp(24))
            setBackgroundColor(bg)
        }
        val scroll = ScrollView(this).apply {
            isFillViewport = true
            setBackgroundColor(bg)
            addView(root, android.widget.FrameLayout.LayoutParams(-1, -2))
        }
        window.decorView.setBackgroundColor(bg)
        setContentView(scroll)

        val brand = TextView(this).apply {
            text = "BASHA LAGBE"
            textSize = 27f
            setTextColor(navy)
            typeface = Typeface.create("sans-serif", Typeface.BOLD)
            gravity = Gravity.CENTER
            letterSpacing = 0.08f
        }
        root.addView(brand, matchWrap())
        root.addView(label(tr("স্বাগতম", "Welcome", "مرحباً", "स्वागत है", "خوش آمدید", "Bienvenido", "Bienvenue", "Bem-vindo", "Selamat datang", "欢迎", "Hoş geldiniz", "Добро пожаловать"), 25f, navy, true), marginTop(22))
        root.addView(label(tr("আপনার পছন্দের বাসা খুঁজুন অথবা ভাড়া দেওয়ার বিজ্ঞাপন দিন।", "Find a place to live or list a property for rent.", "اعثر على مكان للسكن أو أضف عقارك للإيجار.", "रहने के लिए घर खोजें या किराये के लिए सूचीबद्ध करें।", "رہنے کے لیے گھر تلاش کریں یا کرائے کے لیے درج کریں۔", "Encuentra un hogar o publica una propiedad en alquiler.", "Trouvez un logement ou publiez une annonce de location.", "Cari tempat tinggal atau pasang iklan sewa.", "Cari tempat tinggal atau pasang iklan sewa.", "寻找住房，或发布出租房源。", "Kiralık ev bulun veya ilan verin.", "Найдите жильё или разместите объявление об аренде."), 15f, Color.rgb(77, 91, 112), false), marginTop(8))

        root.addView(label(tr("ভাষা নির্বাচন করুন", "Choose your language", "اختر لغتك", "अपनी भाषा चुनें", "اپنی زبان منتخب کریں", "Elige tu idioma", "Choisissez votre langue", "Escolha seu idioma", "Pilih bahasa", "选择语言", "Dilinizi seçin", "Выберите язык"), 15f, navy, true), marginTop(28))
        val spinner = Spinner(this).apply {
            adapter = object : ArrayAdapter<String>(this@WelcomeActivity, android.R.layout.simple_spinner_item, languages.map { it.nativeName }) {
                override fun getView(position: Int, convertView: View?, parent: android.view.ViewGroup): View =
                    TextView(this@WelcomeActivity).apply {
                        text = languages[position].nativeName
                        textSize = 16f
                        setTextColor(Color.rgb(18, 54, 112))
                        setPadding(dp(12), dp(10), dp(12), dp(10))
                    }
                override fun getDropDownView(position: Int, convertView: View?, parent: android.view.ViewGroup): View =
                    TextView(this@WelcomeActivity).apply {
                        text = languages[position].nativeName
                        textSize = 16f
                        setTextColor(Color.rgb(18, 54, 112))
                        setBackgroundColor(Color.WHITE)
                        setPadding(dp(12), dp(12), dp(12), dp(12))
                    }
            }
            setSelection(languages.indexOfFirst { it.code == language }.coerceAtLeast(0))
            onItemSelectedListener = object : android.widget.AdapterView.OnItemSelectedListener {
                override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                    val next = languages[position].code
                    if (next != language) { language = next; render() }
                }
            }
        }
        root.addView(spinner, marginTop(8))

        root.addView(label(tr("আপনার কী প্রয়োজন?", "What do you need?", "ما الذي تحتاجه؟", "आपको क्या चाहिए?", "آپ کو کیا چاہیے؟", "¿Qué necesitas?", "De quoi avez-vous besoin ?", "O que você precisa?", "Apa yang Anda perlukan?", "您需要什么？", "Neye ihtiyacınız var?", "Что вам нужно?"), 19f, navy, true), marginTop(30))
        val find = choiceButton(tr("বাসা লাগবে?", "I need a home", "أبحث عن سكن", "मुझे घर चाहिए", "مجھے گھر چاہیے", "Necesito una vivienda", "Je cherche un logement", "Preciso de moradia", "Saya mencari tempat tinggal", "我需要住房", "Ev arıyorum", "Мне нужно жильё"), role == "find", blue)
        root.addView(find, marginTop(12))
        find.setOnClickListener { role = "find"; render() }
        val rent = choiceButton(tr("বাসা ভাড়া দিবে?", "I want to rent out", "أريد تأجير عقار", "मैं किराये पर देना चाहता हूँ", "میں کرائے پر دینا چاہتا ہوں", "Quiero alquilar mi propiedad", "Je veux mettre en location", "Quero anunciar para alugar", "Saya ingin menyewakan", "我要出租房屋", "Kiraya vermek istiyorum", "Хочу сдать жильё"), role == "rent", Color.rgb(22, 166, 82))
        root.addView(rent, marginTop(10))
        rent.setOnClickListener { role = "rent"; render() }

        root.addView(label(tr("পরবর্তী ধাপে শুধু মোবাইল নম্বর দিয়ে OTP যাচাই হবে। ইমেইল প্রয়োজন নেই।", "Next, verify with your phone number and SMS code. No email required.", "في الخطوة التالية، تحقق برقم هاتفك ورمز SMS. لا حاجة للبريد الإلكتروني.", "अगले चरण में फ़ोन नंबर और SMS कोड से सत्यापन होगा। ईमेल आवश्यक नहीं।", "اگلے مرحلے میں فون نمبر اور SMS کوڈ سے تصدیق ہوگی۔ ای میل ضروری نہیں۔", "Después, verifica tu teléfono con un código SMS. No necesitas correo.", "Ensuite, vérifiez votre téléphone par SMS. Aucun e-mail requis.", "Depois, confirme seu telefone por SMS. Não é necessário e-mail.", "Berikutnya, verifikasi nomor telepon dengan kode SMS. Email tidak diperlukan.", "下一步通过手机号和短信验证码验证，无需电子邮件。", "Sonraki adımda telefon numaranızı SMS koduyla doğrulayın. E-posta gerekmez.", "Далее подтвердите номер телефона по SMS. Электронная почта не нужна."), 13f, Color.rgb(77, 91, 112), false), marginTop(20))
        val next = Button(this).apply {
            text = tr("মোবাইল নম্বর দিয়ে এগিয়ে যান", "Continue with phone number", "المتابعة برقم الهاتف", "फ़ोन नंबर से जारी रखें", "فون نمبر کے ساتھ جاری رکھیں", "Continuar con el teléfono", "Continuer avec le téléphone", "Continuar com telefone", "Lanjutkan dengan nomor telepon", "使用手机号继续", "Telefon numarasıyla devam et", "Продолжить с номером телефона")
            isEnabled = role.isNotEmpty()
            alpha = if (isEnabled) 1f else 0.45f
            setTextColor(Color.WHITE)
            textSize = 16f
            background = rounded(blue, 14)
            isAllCaps = false
        }
        root.addView(next, LinearLayout.LayoutParams(-1, dp(54)).apply { topMargin = dp(22) })
        next.setOnClickListener {
            if (role.isEmpty()) return@setOnClickListener
            prefs.edit().putBoolean("completed", true).putString("language", language).putString("role", role).apply()
            openMain()
        }
    }

    private fun openMain() {
        try {
            val intent = Intent().setClassName(packageName, targetActivity)
            intent.putExtra("BASHA_LAGBE_LANGUAGE", prefs.getString("language", language))
            intent.putExtra("BASHA_LAGBE_ENTRY_INTENT", prefs.getString("role", role))
            intent.putExtra("BASHA_LAGBE_REQUIRE_PHONE_AUTH", true)
            startActivity(intent)
            finish()
        } catch (e: Exception) {
            prefs.edit().putBoolean("completed", false).apply()
            render()
        }
    }

    private fun label(value: String, size: Float, color: Int, bold: Boolean) = TextView(this).apply {
        text = value; textSize = size; setTextColor(color); gravity = Gravity.CENTER
        if (bold) typeface = Typeface.create("sans-serif", Typeface.BOLD)
    }
    private fun choiceButton(value: String, selected: Boolean, blue: Int) = Button(this).apply {
        text = value; isAllCaps = false; textSize = 16f
        setTextColor(if (selected) Color.WHITE else blue)
        background = rounded(if (selected) blue else Color.WHITE, 14)
        minHeight = dp(58)
    }
    private fun rounded(color: Int, radius: Int) = GradientDrawable().apply {
        setColor(color); cornerRadius = dp(radius).toFloat()
        setStroke(dp(1), if (color == Color.WHITE) Color.rgb(205, 218, 234) else color)
    }
    private fun dp(value: Int) = (value * resources.displayMetrics.density).toInt()
    private fun matchWrap() = LinearLayout.LayoutParams(-1, -2)
    private fun marginTop(value: Int) = LinearLayout.LayoutParams(-1, -2).apply { topMargin = dp(value) }
}
'''.replace("__PACKAGE__", package).replace("__TARGET__", target_class)
(java_dir / "WelcomeActivity.kt").write_text(source, encoding="utf-8")

# Wire the welcome handoff into the actual Android entry activity. The selected
# intent is stored separately from the server-controlled account role.
main_candidates = list(java_dir.rglob("MainActivity.kt"))
if len(main_candidates) != 1:
    raise SystemExit(f"WELCOME PATCH: expected exactly one MainActivity.kt under {java_dir}, found {len(main_candidates)}")
main_activity = main_candidates[0]
main_text = main_activity.read_text(encoding="utf-8")
if "import android.content.Intent" not in main_text:
    package_line = re.search(r"(?m)^package [^\n]+$", main_text)
    if package_line is None:
        raise SystemExit("WELCOME PATCH: MainActivity package declaration not found")
    insert_at = package_line.end()
    main_text = main_text[:insert_at] + "\n\nimport android.content.Intent" + main_text[insert_at:]
if "BASHA_LAGBE_WELCOME_HANDOFF_V1" not in main_text:
    old_oncreate = '''        language = getPreferences(Context.MODE_PRIVATE).getString("language", if (java.util.Locale.getDefault().language.equals("bn", true)) "bn" else "en") ?: if (java.util.Locale.getDefault().language.equals("bn", true)) "bn" else "en"
        showHome()
        if (auth.currentUser != null) loadMe()'''
    new_oncreate = '''        // BASHA_LAGBE_WELCOME_HANDOFF_V1
        val welcomePrefs = getPreferences(Context.MODE_PRIVATE)
        val incomingLanguage = intent.getStringExtra("BASHA_LAGBE_LANGUAGE")
        val savedLanguage = incomingLanguage?.takeIf { it.matches(Regex("[a-z]{2}")) }
            ?: welcomePrefs.getString("language", if (java.util.Locale.getDefault().language.equals("bn", true)) "bn" else "en")
        language = savedLanguage ?: "en"
        welcomePrefs.edit().putString("language", language).apply()
        val incomingIntent = intent.getStringExtra("BASHA_LAGBE_ENTRY_INTENT")
        if (incomingIntent == "find" || incomingIntent == "rent") {
            welcomePrefs.edit().putString("entry_intent", incomingIntent).apply()
        }
        phoneAuthRequired = intent.getBooleanExtra(
            "BASHA_LAGBE_REQUIRE_PHONE_AUTH",
            welcomePrefs.getBoolean("phone_auth_required", false)
        )
        welcomePrefs.edit().putBoolean("phone_auth_required", phoneAuthRequired).apply()
        if (phoneAuthRequired && auth.currentUser == null) showLogin() else showHome()
        if (auth.currentUser != null) loadMe()'''
    if old_oncreate not in main_text:
        raise SystemExit("WELCOME PATCH: MainActivity onCreate anchor not found; refusing unsafe edit")
    main_text = main_text.replace(old_oncreate, new_oncreate, 1)
    field_anchor = '    private var language = "bn"'
    if field_anchor not in main_text:
        raise SystemExit("WELCOME PATCH: MainActivity language field anchor not found")
    main_text = main_text.replace(field_anchor, field_anchor + '\n    private var phoneAuthRequired = false', 1)
    # BASHA_LAGBE_DPI_LAYOUT_FIX_V1: use density-independent dimensions and fill viewport.
    if "BASHA_LAGBE_DPI_LAYOUT_FIX_V1" not in main_text:
        main_text = main_text.replace(
            '    private fun bn(b: String, e: String) = if (language == "bn") b else e',
            '    // BASHA_LAGBE_DPI_LAYOUT_FIX_V1\n    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()\n    private fun bn(b: String, e: String) = if (language == "bn") b else e',
            1
        )
        main_text = main_text.replace(
            '        val scroll = ScrollView(this)\n        body = LinearLayout(this).apply {\n            orientation = LinearLayout.VERTICAL\n            setPadding(22, 22, 22, 28)\n            setBackgroundColor(Color.rgb(246, 249, 252))\n        }\n        scroll.addView(body)\n        setContentView(scroll)',
            '        val scroll = ScrollView(this).apply { isFillViewport = true; setBackgroundColor(Color.rgb(246, 249, 252)) }\n        body = LinearLayout(this).apply {\n            orientation = LinearLayout.VERTICAL\n            setPadding(dp(22), dp(22), dp(22), dp(28))\n            setBackgroundColor(Color.rgb(246, 249, 252))\n        }\n        scroll.addView(body, android.widget.FrameLayout.LayoutParams(-1, -2))\n        window.decorView.setBackgroundColor(Color.rgb(246, 249, 252))\n        setContentView(scroll)',
            1
        )
        main_text = main_text.replace('LinearLayout.LayoutParams(76, 76).apply { gravity = Gravity.CENTER }', 'LinearLayout.LayoutParams(dp(76), dp(76)).apply { gravity = Gravity.CENTER }')
        main_text = main_text.replace('setPadding(0, 4, 0, 6)', 'setPadding(0, dp(4), 0, dp(6))')
        main_text = main_text.replace('setPadding(0, 4, 0, 18)', 'setPadding(0, dp(4), 0, dp(18))')
        main_text = main_text.replace('setPadding(2,10,2,5)', 'setPadding(dp(2),dp(10),dp(2),dp(5))')
        main_text = main_text.replace('setPadding(14,8,14,8)', 'setPadding(dp(14),dp(8),dp(14),dp(8))')
        main_text = main_text.replace('LinearLayout.LayoutParams(-1,54).apply { bottomMargin=7 }', 'LinearLayout.LayoutParams(-1,dp(54)).apply { bottomMargin=dp(7) }')
        main_text = main_text.replace('LinearLayout.LayoutParams(-1,54).apply { topMargin=6; bottomMargin=6 }', 'LinearLayout.LayoutParams(-1,dp(54)).apply { topMargin=dp(6); bottomMargin=dp(6) }')
        main_text = main_text.replace('setPadding(4,10,4,10)', 'setPadding(dp(4),dp(10),dp(4),dp(10))')
    back_anchor = 'button(bn("ফিরে যান", "Back")) { showHome() }'
    if back_anchor not in main_text:
        raise SystemExit("WELCOME PATCH: phone sign-in back button anchor not found")
    main_text = main_text.replace(back_anchor, 'button(bn("ফিরে যান", "Back")) { getSharedPreferences("basha_lagbe_welcome", Context.MODE_PRIVATE).edit().putBoolean("completed", false).apply(); startActivity(Intent(this, WelcomeActivity::class.java)); finish() }', 1)
    main_activity.write_text(main_text, encoding="utf-8")
else:
    # Existing archives may already contain the handoff marker but predate the
    # density fix. Apply the layout correction independently and idempotently.
    if "BASHA_LAGBE_DPI_LAYOUT_FIX_V1" not in main_text:
        field_anchor = '    private fun bn(b: String, e: String) = if (language == "bn") b else e'
        if field_anchor not in main_text:
            raise SystemExit("WELCOME PATCH: MainActivity language helper not found")
        main_text = main_text.replace(
            field_anchor,
            '    // BASHA_LAGBE_DPI_LAYOUT_FIX_V1\\n    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()\\n' + field_anchor,
            1
        )
        base_old = '''        val scroll = ScrollView(this)
        body = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(22, 22, 22, 28)
            setBackgroundColor(Color.rgb(246, 249, 252))
        }
        scroll.addView(body)
        setContentView(scroll)'''
        base_new = '''        val scroll = ScrollView(this).apply { isFillViewport = true; setBackgroundColor(Color.rgb(246, 249, 252)) }
        body = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(22), dp(22), dp(22), dp(28))
            setBackgroundColor(Color.rgb(246, 249, 252))
        }
        scroll.addView(body, android.widget.FrameLayout.LayoutParams(-1, -2))
        window.decorView.setBackgroundColor(Color.rgb(246, 249, 252))
        setContentView(scroll)'''
        if base_old not in main_text:
            raise SystemExit("WELCOME PATCH: MainActivity base layout anchor not found")
        main_text = main_text.replace(base_old, base_new, 1)
        replacements = {
            'LinearLayout.LayoutParams(76, 76).apply { gravity = Gravity.CENTER }':'LinearLayout.LayoutParams(dp(76), dp(76)).apply { gravity = Gravity.CENTER }',
            'setPadding(0, 4, 0, 6)':'setPadding(0, dp(4), 0, dp(6))',
            'setPadding(0, 4, 0, 18)':'setPadding(0, dp(4), 0, dp(18))',
            'setPadding(2,10,2,5)':'setPadding(dp(2),dp(10),dp(2),dp(5))',
            'setPadding(14,8,14,8)':'setPadding(dp(14),dp(8),dp(14),dp(8))',
            'LinearLayout.LayoutParams(-1,54).apply { bottomMargin=7 }':'LinearLayout.LayoutParams(-1,dp(54)).apply { bottomMargin=dp(7) }',
            'LinearLayout.LayoutParams(-1,54).apply { topMargin=6; bottomMargin=6 }':'LinearLayout.LayoutParams(-1,dp(54)).apply { topMargin=dp(6); bottomMargin=dp(6) }',
            'setPadding(4,10,4,10)':'setPadding(dp(4),dp(10),dp(4),dp(10))'
        }
        for before, after in replacements.items():
            main_text = main_text.replace(before, after)
        main_activity.write_text(main_text, encoding="utf-8")
    # Fail closed if a previously patched file is only partially updated.
    for marker in ('BASHA_LAGBE_DPI_LAYOUT_FIX_V1', 'isFillViewport = true', 'dp(54)', 'getStringExtra("BASHA_LAGBE_LANGUAGE")', 'getStringExtra("BASHA_LAGBE_ENTRY_INTENT")', 'BASHA_LAGBE_REQUIRE_PHONE_AUTH'):
        if marker not in main_text:
            raise SystemExit("WELCOME PATCH: incomplete existing MainActivity handoff/layout")

print("Welcome patch applied:", manifest, "namespace=", package, "existing target=", target_class)
