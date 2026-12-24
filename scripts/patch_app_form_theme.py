#!/usr/bin/env python3
"""Apply the BASHA LAGBE light form theme without flattening action colors."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
files = sorted(root.rglob("MainActivity.kt"))
if not files:
    raise SystemExit("APP FORM THEME: MainActivity.kt not found")

marker = "BASHA_LAGBE_APP_FORM_THEME_V2"
helper = r'''    // BASHA_LAGBE_APP_FORM_THEME_V2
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
                view.setTextColor(android.graphics.Color.rgb(18, 54, 112))
                view.setHintTextColor(android.graphics.Color.rgb(112, 128, 148))
                view.textSize = 16f
                view.typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.NORMAL)
                view.minHeight = dp(54)
                view.setPadding(dp(15), dp(12), dp(15), dp(12))
                view.background = rounded(android.graphics.Color.WHITE, android.graphics.Color.rgb(205, 218, 234))
            }
            is android.widget.Button -> {
                view.setTextColor(android.graphics.Color.WHITE)
                view.textSize = 16f
                view.typeface = android.graphics.Typeface.create("sans-serif", android.graphics.Typeface.BOLD)
                view.gravity = android.view.Gravity.CENTER
                view.minHeight = dp(50)
                view.setPadding(dp(16), dp(11), dp(16), dp(11))
                // Preserve the screen's existing blue/green action tint.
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
        print("App-wide light form theme already present:", path)
        continue
    old_marker = "BASHA_LAGBE_APP_FORM_THEME_V1"
    if old_marker in source:
        start = source.index("    // " + old_marker)
        end = source.index("    private fun showHome(", start)
        source = source[:start] + helper + source[end:]
    else:
        if "override fun setContentView(view: android.view.View?)" in source:
            raise SystemExit(f"APP FORM THEME: setContentView override already exists; manual merge required in {path}")
        anchors = ["    private fun showHome(", "    private fun showLogin(", "    override fun onCreate("]
        positions = [source.find(a) for a in anchors if source.find(a) >= 0]
        if not positions:
            raise SystemExit(f"APP FORM THEME: safe insertion point not found in {path}")
        source = source[:min(positions)] + helper + source[min(positions):]
    path.write_text(source, encoding="utf-8")
    changed += 1
    print("Applied light form fields while preserving action colors:", path)

if changed == 0:
    print("App-wide light form theme already applied to all MainActivity.kt files.")
