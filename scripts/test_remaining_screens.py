#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
files=list(root.rglob("MainActivity.kt"))
assert len(files)==1, f"Expected one MainActivity.kt, found {len(files)}"
s=files[0].read_text(encoding="utf-8")
required=[
 "BASHA_LAGBE_REMAINING_SCREENS_V1",
 "private fun showListingDetails(listing: JSONObject)",
 "showListingDetails(x)",
 'bn("বিস্তারিত দেখুন","View details")',
 'bn("ফলাফলে ফিরে যান","Back to results")',
 "cornerRadius=dp(16).toFloat()",
 "demoBottomNavigation()",
 'bn("আপনার অ্যাকাউন্ট","Your account")',
]
missing=[x for x in required if x not in s]
if missing: raise SystemExit("Remaining screens regression failed: "+", ".join(missing))
assert "runApi(\"/api/listings/$id/contact\")" in s, "Contact must use protected contact endpoint"
assert "showReportDialog(id)" in s, "Listing report action missing"
print("PASS: search cards, dedicated listing details, protected contact, report action, My Listings and Account navigation")
