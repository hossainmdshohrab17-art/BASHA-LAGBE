#!/usr/bin/env python3
from pathlib import Path
import subprocess, sys, tempfile
SCRIPT = Path(__file__).with_name("patch_home_dashboard.py")
FIXTURE = r'''class MainActivity {
    private fun showHome() { base("old"); homeVisible = true }
    // Debug builds use Google's official demo banner.
    private fun addHomeBannerAd() {}
}'''
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp); target=root/"app/src/main/java/MainActivity.kt"; target.parent.mkdir(parents=True); target.write_text(FIXTURE)
 for _ in range(2):
  p=subprocess.run([sys.executable,str(SCRIPT),str(root)],capture_output=True,text=True)
  if p.returncode: raise AssertionError(p.stdout+p.stderr)
 s=target.read_text()
 assert s.count("BASHA_LAGBE_HOME_DASHBOARD_V1")==1
 for item in ["সুন্দর বাসা","খুঁজুন এখনই","মেস সিট","রুমমেট","আমার পোস্ট","অ্যাকাউন্ট","showListings()","showAdForm()","showMyListings()"]:
  assert item in s,item
print("Home dashboard regression: PASS (hero, search, categories, primary action, bottom navigation, idempotence).")
