# BASHA LAGBE — CI ও সোর্স যাচাই প্রতিবেদন

**তারিখ:** ২১ ডিসেম্বর ২০২৬  
**Repository:** `hossainmdshohrab17-art/BASHA-LAGBE`

## সর্বশেষ Source Policy
- Run `50864471528`: PASS।
- Archive commit `38761c9`: server, Android, web source archives ও Super Admin status docs sync।
- Legacy Firebase ID `basha-4a10b` archive audit-এ নেই।
- ZIP integrity checks PASS।

## সর্বশেষ Android CI
- Run `50864471538`: PASS।
- Backend tests: **73/73 PASS**, 0 failed।
- Web JavaScript syntax check: PASS।
- Android `:app:assembleDebug`: BUILD SUCCESSFUL।
- APK verify ও upload: PASS।
- Artifact ID `17466140388`; APK size 13,230,796 bytes।
- SHA-256: `6b61e068a02362bd736262596422c102d810e5e4509d498d1c19bdea7d800620`।

## Super Admin পরীক্ষায় অন্তর্ভুক্ত
- Server-side Firebase owner UID ও verified E.164 phone match।
- bcrypt password verification; client body থেকে phone/role বিশ্বাস করা হয় না।
- ১৫ মিনিটের JWT session; প্রতি ১৫ মিনিটে সর্বোচ্চ ৫ login attempt।
- Protected overview/notifications routes, successful login audit log।
- Android password prompt, session header, explicit sign-out; biometric gate নেই।

## Web পরীক্ষায় অন্তর্ভুক্ত
- Contact number authenticated route থেকে দেখানো হয়; public feed-এ phone থাকে না।
- নিজের active/suspended listing সরানো যায়।
- Account deletion action API-তে authenticated DELETE request পাঠায়।

## যা এখনো প্রমাণিত নয়
- Firebase Phone OTP/Admin credentials এবং production login।
- Render API/PostgreSQL live deployment ও HTTPS।
- Secure identity-document storage/review/retention/deletion।
- Real AdMob ad serving বা revenue।
- Signed release AAB, Play Store approval/publication।
- Real Android/iPhone end-to-end QA।

**সিদ্ধান্ত:** Source policy, 73/73 automated tests, web syntax check ও Debug APK CI PASS। Production-ready বা Play Store-ready বলা যাবে না। User browse/post/remove সম্পূর্ণ ফ্রি।
