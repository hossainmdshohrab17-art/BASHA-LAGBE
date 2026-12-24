#!/usr/bin/env python3
"""Regression test for the light app-wide form theme patch and idempotence."""
from pathlib import Path
import subprocess
import sys
import tempfile

SCRIPT = Path(__file__).with_name("patch_app_form_theme.py")
FIXTURE = r'''package com.bashalagbe.app
import android.app.Activity
import android.view.View
import android.widget.*
class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: android.os.Bundle?) { super.onCreate(savedInstanceState) }
    private fun showHome() {}
}
'''
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    target = root / "app/src/main/java/com/bashalagbe/app/MainActivity.kt"
    target.parent.mkdir(parents=True)
    target.write_text(FIXTURE, encoding="utf-8")
    for _ in range(2):
        result = subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True)
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)
    source = target.read_text(encoding="utf-8")
    assert source.count("BASHA_LAGBE_APP_FORM_THEME_V2") == 1
    assert source.count("override fun setContentView(view: android.view.View?)") == 1
    assert "is android.widget.EditText" in source
    assert "is android.widget.Button" in source
    assert "Color.rgb(18, 54, 112)" in source
    assert "Color.WHITE" in source
    assert "view.minHeight = dp(54)" in source
    assert "view.textSize = 16f" in source
    assert "Preserve the screen's existing blue/green action tint." in source
    assert "view.post { styleAppFormTree(view) }" in source
print("App-wide light form theme regression: PASS (white fields, navy text, preserved blue/green actions, sizing, typography, idempotence).")
