# BASHA LAGBE — Firebase startup security QA

## পরিবর্তন
1. `FIREBASE_SERVICE_ACCOUNT_JSON` না থাকলে startup ব্যর্থ হয়।
2. JSON parse ব্যর্থ হলে startup ব্যর্থ হয়।
3. service account-এর `project_id` `FIREBASE_PROJECT_ID`-এর সঙ্গে না মিললে startup ব্যর্থ হয়।
4. Render blueprint-এ `FIREBASE_PROJECT_ID=basha-lagbe-6c3ab` নির্ধারিত; service-account secret আলাদাভাবে মালিককে সেট করতে হবে।

## যাচাই
- `cd server && npm test`: 36 tests, 36 pass, 0 fail.
- `python3 scripts/validate_project.py`: 4 XML ও 2 JSON যাচাই পাস; package, Firebase package ও logo মিলে গেছে।

## সীমাবদ্ধতা
- বাস্তব Firebase service-account secret এখানে নেই; তাই production server start বা OTP token verification end-to-end পরীক্ষা করা হয়নি।
- Android APK build ও device test হয়নি।
- NID upload/review ও bKash/Nagad payment integration এখনো বন্ধ।
