# Super Admin — পুরোনো Fingerprint নির্দেশনা (বাতিল)

এই নথির fingerprint/biometric enrollment নির্দেশনা বাতিল। বর্তমান সিদ্ধান্ত অনুযায়ী BASHA LAGBE Super Admin প্রবেশে fingerprint, Face Unlock, BiometricPrompt বা Android Keystore biometric gate থাকবে না।

## বর্তমান নিয়ম
- Super Admin প্রবেশ: নির্ধারিত মোবাইল নম্বর + পাসওয়ার্ড।
- সার্ভার-side owner identity/UID যাচাই ছাড়া admin API access দেওয়া যাবে না।
- পাসওয়ার্ড server-side নিরাপদ hash হিসেবে রাখতে হবে; rate limiting, secure session, audit এবং recovery আবশ্যক।
- কোনো password বা secret GitHub source, APK, public config বা chat-এ রাখা যাবে না।

## বাস্তবায়ন অবস্থা
এই নথি আপডেট করা মানে Android/backend source code থেকে biometric implementation সরানো হয়েছে—এমন নয়। Source archive-এর ভিতরের implementation ও পুরোনো source-guard test সংশোধন, automated test এবং Android build verification এখনো বাকি।
