#!/usr/bin/env python3
"""Static audit of Android phone-auth integration; never treats UI wording as proof."""
from pathlib import Path
import json
import re
import sys

root = Path(sys.argv[1]).resolve()
files = [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in {".kt", ".java"}]
text_by_file = {}
for path in files:
    try:
        text_by_file[path] = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        pass

def hits(pattern, exclude_welcome=False):
    rx = re.compile(pattern, re.IGNORECASE)
    out = []
    for path, source in text_by_file.items():
        if exclude_welcome and path.name.lower().startswith("welcomeactivity"):
            continue
        if rx.search(source):
            out.append(str(path.relative_to(root)))
    return sorted(set(out))

checks = {
    "firebase_phone_auth_provider": hits(r"PhoneAuthProvider"),
    "verify_phone_number_call": hits(r"verifyPhoneNumber\s*\("),
    "phone_credential_sign_in": hits(r"signInWithCredential\s*\("),
    "firebase_auth_instance": hits(r"FirebaseAuth\.getInstance\s*\("),
    "welcome_language_extra_consumed_outside_welcome": hits(r'get(?:String|Serializable)Extra\s*\(\s*["\']BASHA_LAGBE_LANGUAGE', True),
    "welcome_role_extra_consumed_outside_welcome": hits(r'get(?:String|Serializable)Extra\s*\(\s*["\']BASHA_LAGBE_ENTRY_INTENT', True),
    "phone_auth_required_extra_consumed_outside_welcome": hits(r'getBooleanExtra\s*\(\s*["\']BASHA_LAGBE_REQUIRE_PHONE_AUTH', True),
    "biometric_api_references": hits(r"BiometricPrompt|FingerprintManager|USE_BIOMETRIC|USE_FINGERPRINT"),
    "source_file_count": len(text_by_file),
}
checks["static_phone_auth_signal"] = bool(
    checks["firebase_phone_auth_provider"]
    and checks["verify_phone_number_call"]
    and checks["phone_credential_sign_in"]
    and checks["firebase_auth_instance"]
)
checks["welcome_handoff_consumed"] = bool(
    checks["welcome_language_extra_consumed_outside_welcome"]
    and checks["welcome_role_extra_consumed_outside_welcome"]
    and checks["phone_auth_required_extra_consumed_outside_welcome"]
)
out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("android-auth-audit.json")
# Include bounded, secret-free source excerpts in CI logs for human review.
for path, source in text_by_file.items():
    if path.name == "MainActivity.kt":
        lines = source.splitlines()
        print("MAINACTIVITY_INITIALIZATION_CONTEXT_BEGIN")
        print("\\n".join(f"{j+1}: {lines[j]}" for j in range(min(len(lines), 135))))
        print("MAINACTIVITY_INITIALIZATION_CONTEXT_END")
        for term in ("private fun showHome", "private fun showLogin", "private fun showListings"):
            for i, line in enumerate(lines):
                if term in line:
                    lo, hi = max(0, i - 4), min(len(lines), i + 22)
                    print(f"--- {path.relative_to(root)}:{lo+1}-{hi} ({term}) ---")
                    print("\\n".join(f"{j+1}: {lines[j]}" for j in range(lo, hi)))
                    break
        print("MAINACTIVITY_AUTH_CONTEXT_BEGIN")
        for i, line in enumerate(lines):
            if re.search(r"PhoneAuthProvider|verifyPhoneNumber|signInWithCredential|FirebaseAuth|onCreate|setContentView|setContent", line, re.I):
                lo, hi = max(0, i - 3), min(len(lines), i + 5)
                print(f"--- {path.relative_to(root)}:{lo+1}-{hi} ---")
                print("\\n".join(f"{j+1}: {lines[j]}" for j in range(lo, hi)))
        print("MAINACTIVITY_AUTH_CONTEXT_END")
out.write_text(json.dumps(checks, indent=2) + "\\n", encoding="utf-8")
print("ANDROID AUTH STATIC AUDIT")
for key, value in checks.items():
    print(f"{key}: {json.dumps(value, ensure_ascii=False)}")
print("NOTE: Static source matches are not proof of live Firebase configuration or real-device OTP delivery.")
