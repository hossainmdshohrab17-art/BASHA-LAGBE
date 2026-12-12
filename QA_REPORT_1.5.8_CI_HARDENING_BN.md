# বাসা লাগবে ১.৫.৮ — CI hardening যাচাই

## পরিবর্তন
- GitHub Actions-এ least-privilege `contents: read`, concurrency cancellation এবং job timeout।
- Release bundle-এর আগে API_BASE_URL HTTPS pattern যাচাই; keystore alias/password `keytool` দিয়ে যাচাই।
- Structural validator Gradle versionCode/versionName dynamic ভাবে পড়ে; ১.৫.৮-এ hardcode নয়।
- Manifest INTERNET permission এবং cleartext HTTP নিষ্ক্রিয় থাকা যাচাই।
- Backend regression tests-এ তিনটি নতুন guard যোগ।

## যাচাইয়ের ফল
- Backend: ৩৩টি পরীক্ষা পাস, ০ ব্যর্থ।
- Python structural validator: পাস (৪ XML, ২ JSON, Firebase package, logo, manifest)।
- CI YAML parse: পাস।
- Python syntax compile: পাস।

## সীমাবদ্ধতা
- Android SDK/Gradle এই পরিবেশে নেই; APK/AAB build চালানো হয়নি।
- GitHub-এ push বা Actions run করা হয়নি।
- npm registry DNS `EAI_AGAIN` হওয়ায় `package-lock.json` তৈরি হয়নি; CI-তে npm install এখনো network-dependent।
- NID secure workflow, live bKash/Nagad integration, production hosting, real-device QA এবং Play Store release অসম্পন্ন।

এই প্রতিবেদন সোর্স ও CI configuration-এর স্থানীয় যাচাই; APK বা production readiness-এর প্রমাণ নয়।
