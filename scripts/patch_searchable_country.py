#!/usr/bin/env python3
"""Make the global country selector searchable."""
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=sorted(root.rglob("MainActivity.kt"))
if not files: raise SystemExit("MainActivity.kt missing")
patched = 0
for p in files:
 s=p.read_text(encoding="utf-8")
 marker="BASHA_LAGBE_SEARCHABLE_COUNTRY_V1"
 if marker in s:
  print("Searchable country selector already applied:",p); patched += 1; continue
 old='''        val countrySpinner = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item,
                regions.map { (region, name, code) -> "${region.flagEmoji()}  $name (+$code)" })
            setSelection(selectedStart)
        }
        body.addView(countrySpinner, LinearLayout.LayoutParams(-1, dp(54)).apply { bottomMargin = dp(8) })'''
 new='''        // BASHA_LAGBE_SEARCHABLE_COUNTRY_V1
        val countryLabels = regions.map { (region, name, code) -> "${region.flagEmoji()}  $name (+$code)" }
        var selectedCountry = regions.getOrNull(selectedStart) ?: regions.first()
        val countryPicker = AutoCompleteTextView(this).apply {
            setSingleLine(true)
            threshold = 0
            setText(countryLabels[selectedStart], false)
            setAdapter(ArrayAdapter(this@MainActivity, android.R.layout.simple_dropdown_item_1line, countryLabels))
            setOnClickListener { showDropDown() }
            setOnItemClickListener { parent, _, position, _ ->
                val chosen = parent.getItemAtPosition(position).toString()
                val index = countryLabels.indexOf(chosen)
                if (index >= 0) selectedCountry = regions[index]
            }
        }
        body.addView(countryPicker, LinearLayout.LayoutParams(-1, dp(54)).apply { bottomMargin = dp(8) })'''
 if old not in s:
  print("No legacy country Spinner in this source copy:",p)
  lines=s.splitlines()
  hits = [i for i,line in enumerate(lines) if any(term in line.lower() for term in ("country", "dialcode", "dial_code", "callingcode", "region", "phone", "otp", "login", "sign in"))]
  shown = set()
  for i in hits[:24]:
   lo=max(0,i-3); hi=min(len(lines),i+5)
   if any(n in shown for n in range(lo,hi)): continue
   shown.update(range(lo,hi))
   print(f"--- auth/country source context {p}:{lo+1}-{hi} ---")
   print("\\n".join(f"{n+1}: {lines[n]}" for n in range(lo,hi)))
  continue
 s=s.replace(old,new,1)
 old2='''            val selected = regions.getOrNull(countrySpinner.selectedItemPosition)
            if (selected == null) { toast(bn("দেশ নির্বাচন করুন", "Select a country")); return@button }'''
 new2='''            val selected = selectedCountry
            if (countryLabels.indexOf(countryPicker.text.toString()) < 0) {
                toast(bn("তালিকা থেকে একটি দেশ নির্বাচন করুন।", "Choose a country from the list.")); return@button
            }'''
 if old2 not in s:
  raise SystemExit(f"selected country logic not found in matching Spinner source: {p}")
 s=s.replace(old2,new2,1)
 p.write_text(s,encoding="utf-8")
 patched += 1
 print("Applied searchable global country picker:",p)
if patched == 0:
 raise SystemExit("No supported country selector found in any MainActivity.kt")
