# QA রিপোর্ট ১.৬.২

## এই সংস্করণে যাচাই
- Backend/source automated tests: 61/61 passed (দেশভিত্তিক পরিচয় যাচাই নীতির guard-সহ)।
- `node --check web/app.js`: passed।
- `node --check server/src/app.js`: `npm run check`-এর অংশ হিসেবে যাচাই করা হয়েছে।
- `python3 scripts/validate_project.py`: passed (6 XML, 2 JSON, package, Firebase package, logo)।
- দেশভিত্তিক পরিচয়পত্রের ভাষা Android বাংলা/ইংরেজি UI-তে সংশোধন।
- বিজ্ঞাপন প্রকাশের আগে backend-এ পরিচয় যাচাই `verified` বাধ্যতামূলক; যাচাই ব্যবস্থা না থাকলে প্রকাশ বন্ধ।

## এখনো বাস্তবে চালু/যাচাই হয়নি
- কোনো দেশের KYC provider বা পরিচয়পত্র upload/review workflow সংযুক্ত নয়।
- Android APK/AAB compile এবং বাস্তব ফোনে QA এই পরিবেশে করা যায়নি।
- Production API/Database deploy, Firebase Web App ID/domain, AdMob, owner Super Admin production secrets, signed AAB এবং Play Store review বাকি।
