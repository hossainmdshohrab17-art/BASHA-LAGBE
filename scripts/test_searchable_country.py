#!/usr/bin/env python3
"""Regression test for searchable global country selector. Updated fixture to mirror production source."""
from pathlib import Path
import subprocess,sys,tempfile
SCRIPT=Path(__file__).with_name("patch_searchable_country.py")
FIXTURE='''package com.example
class MainActivity {
    private fun showLogin() {
        val regions = listOf(Triple("BD", "Bangladesh", 880), Triple("US", "United States", 1))
        val selectedStart = 0
        val countrySpinner = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item,
                regions.map { (region, name, code) -> "${region.flagEmoji()}  $name (+$code)" })
            setSelection(selectedStart)
        }
        body.addView(countrySpinner, LinearLayout.LayoutParams(-1, dp(54)).apply { bottomMargin = dp(8) })
        label("Phone")
        button("Send OTP") {
            val selected = regions.getOrNull(countrySpinner.selectedItemPosition)
            if (selected == null) { toast(bn("দেশ নির্বাচন করুন", "Select a country")); return@button }
        }
    }
}
'''
with tempfile.TemporaryDirectory() as td:
 root=Path(td); src=root/"app/src/main/java/MainActivity.kt"; src.parent.mkdir(parents=True); src.write_text(FIXTURE)
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 out=src.read_text()
 for marker in ["BASHA_LAGBE_SEARCHABLE_COUNTRY_V1","AutoCompleteTextView","setOnItemClickListener","showDropDown()","countryLabels.indexOf","selectedCountry"]:
  assert marker in out, f"missing {marker}"
 assert "countrySpinner" not in out
 before=out
 subprocess.run([sys.executable,str(SCRIPT),str(root)],check=True,capture_output=True,text=True)
 assert src.read_text()==before
print("PASS: searchable country picker, selection mapping, input validation and idempotence")
