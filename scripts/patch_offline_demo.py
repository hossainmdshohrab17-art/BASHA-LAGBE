#!/usr/bin/env python3
"""Inject a local-only offline demo into the extracted Android source tree."""
from pathlib import Path
import re, sys, xml.etree.ElementTree as ET

repo = Path.cwd()
root = Path(sys.argv[1]).resolve()
manifest = next(root.rglob("src/main/AndroidManifest.xml"), None)
if manifest is None:
    raise SystemExit("OFFLINE DEMO: AndroidManifest.xml not found")
module = manifest.parents[2]
gradle = next((p for p in (module / "build.gradle.kts", module / "build.gradle") if p.is_file()), None)
if gradle is None:
    raise SystemExit("OFFLINE DEMO: Android Gradle file not found")
match = re.search(r"\bnamespace\s*(?:=\s*)?['\"]([^'\"]+)['\"]", gradle.read_text(encoding="utf-8"))
tree = ET.parse(manifest)
mroot = tree.getroot()
android = "{http://schemas.android.com/apk/res/android}"
package = match.group(1) if match else mroot.get("package")
app = mroot.find("application")
if not package or app is None:
    raise SystemExit("OFFLINE DEMO: package/application missing")
if not any(n.tag == "activity" and n.get(android + "name") in (".OfflineDemoActivity", package + ".OfflineDemoActivity") for n in list(app)):
    ET.SubElement(app, "activity", {android + "name": ".OfflineDemoActivity", android + "exported": "false", android + "label": "BASHA LAGBE Offline Demo"})
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
ET.indent(tree, space="    ")
tree.write(manifest, encoding="utf-8", xml_declaration=True)
java_dir = module / "src/main/java" / Path(*package.split("."))
java_dir.mkdir(parents=True, exist_ok=True)
source_file = repo / "android/OfflineDemoActivity.kt"
if not source_file.is_file():
    raise SystemExit("OFFLINE DEMO: android/OfflineDemoActivity.kt missing")
(java_dir / "OfflineDemoActivity.kt").write_text(source_file.read_text(encoding="utf-8").replace("__PACKAGE__", package), encoding="utf-8")
welcome = java_dir / "WelcomeActivity.kt"
if not welcome.is_file():
    raise SystemExit("OFFLINE DEMO: WelcomeActivity.kt missing")
w = welcome.read_text(encoding="utf-8")
marker = "BASHA_LAGBE_OFFLINE_DEMO_ENTRY_V1"
if marker not in w:
    anchor = "        next.setOnClickListener {"
    if anchor not in w:
        raise SystemExit("OFFLINE DEMO: welcome button anchor missing")
    block = """        // BASHA_LAGBE_OFFLINE_DEMO_ENTRY_V1
        val offlineDemo = Button(this).apply {
            text = if (language == "bn") "ইন্টারনেট ছাড়াই ডেমো দেখুন" else "Explore offline demo"
            isAllCaps = false
            setTextColor(Color.WHITE)
            textSize = 15f
            background = rounded(Color.rgb(25, 105, 210), 14)
        }
        root.addView(offlineDemo, LinearLayout.LayoutParams(-1, dp(52)).apply { topMargin = dp(12) })
        offlineDemo.setOnClickListener { startActivity(Intent(this, OfflineDemoActivity::class.java)) }

"""
    welcome.write_text(w.replace(anchor, block + anchor, 1), encoding="utf-8")
print("Offline demo patch applied: local sample data, search, category filter and details.")
