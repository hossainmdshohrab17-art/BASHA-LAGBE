#!/usr/bin/env python3
"""Apply consistent navy form-field styling across every MainActivity screen."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
files = sorted(root.rglob("MainActivity.kt"))
if not files:
    raise SystemExit("APP FORM THEME: MainActivity.kt not found")

marker = "BASHA_LAGBE_APP_FORM_THEME_V1"
helper = r'''    // BASHA_LAGBE_APP_FORM_THEME_V1
    private fun styleAppFormTree(view: android.view.View) {
        val density = resources.displayMetrics.density
        fun dp(value: Int) = (value * density).toInt()
        fun rounded(fill: Int, stroke: Int = 0) = android.graphics.drawable.GradientDrawable().apply {
            setColor(fill)
            cornerRadius = 12f * density
            if (stroke != 0) setStroke(dp(1), stroke)
        }
        when (view) {
            is android.widget.EditText -> {
                view.setTextColor(android.graphics.Color.WHITE)
                view.setHintTextColor(android.graphics.Color.rgb(190, 207, 230))
                view.textSize = 16f
                view.typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.NORMAL)
                view.minHeight = dp(54)
                view.setPadding(dp(15), dp(12), dp(15), dp(12))
                view.background = rounded(android.graphics.Color.rgb(17, 39, 77), android.graphics.Color.rgb(108, 142, 190))
                view.isSingleLine = false
            }
            is android.widget.Button -> {
                view.setTextColor(android.graphics.Color.WHITE)
                view.textSize = 16f
                view.typeface = android.graphics.Typeface.create("sans-serif", android.graphics.Typeface.BOLD)
                view.gravity = android.view.Gravity.CENTER
                view.minHeight = dp(50)
                view.setPadding(dp(16), dp(11), dp(16), dp(11))
                view.background = rounded(android.graphics.Color.rgb(25, 61, 105))
                view.isAllCaps = false
            }
        }
        if (view is android.view.ViewGroup) {
            for (i in 0 until view.childCount) styleAppFormTree(view.getChildAt(i))
        }
    }

    override fun setContentView(view: android.view.View?) {
        super.setContentView(view)
        if (view != null) view.post { styleAppFormTree(view) }
    }

'''
changed = 0
for path in files:
    source = path.read_text(encoding="utf-8")
    if marker in source:
        if source.count(marker) != 1 or "override fun setContentView(view: android.view.View?)" not in source:
            raise SystemExit(f"APP FORM THEME: incomplete or duplicate patch in {path}")
        print("App-wide form theme already present:", path)
        continue
    if "override fun setContentView(view: android.view.View?)" in source:
        raise SystemExit(f"APP FORM THEME: setContentView override already exists; manual merge required in {path}")
    # Insert inside the MainActivity class, immediately before its first screen renderer.
    anchors = ["    private fun showHome(", "    private fun showLogin(", "    override fun onCreate("]
    positions = [source.find(a) for a in anchors if source.find(a) >= 0]
    if not positions:
        raise SystemExit(f"APP FORM THEME: safe insertion point not found in {path}")
    pos = min(positions)
    source = source[:pos] + helper + source[pos:]
    path.write_text(source, encoding="utf-8")
    changed += 1
    print("Applied app-wide form field and button styling:", path)

if changed == 0:
    print("App-wide form theme already applied to all MainActivity.kt files.")
