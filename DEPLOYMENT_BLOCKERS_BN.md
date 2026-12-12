# গ্রাহকদের ব্যবহারের আগে বাধ্যতামূলক বাকি কাজ

## সোর্সে প্রস্তুত
- পোস্টিং, বাসা খোঁজা, ভাড়া হলে বন্ধ করা এবং নিজের বিজ্ঞাপন সরানো—সব বিনামূল্যে।
- API ISO country/currency code গ্রহণ করে এবং দেশ দিয়ে listing filter সমর্থন করে।
- E.164 international phone number validation।
- বাংলাদেশি বাসা/রুম/রুমমেট মডেল ও বাংলা/ইংরেজি UI; আন্তর্জাতিক country/currency foundation যোগ হয়েছে।
- Public listing feed ফোন নম্বর প্রকাশ করে না; contact route authenticated এবং active listing-এ সীমাবদ্ধ।
- NID front/back only; selfie video নেই।

## লাইভ করার আগে মালিক/সেবা-প্রদানকারী নির্ভর কাজ
1. Render-এ সার্ভার ও ডেটাবেস deploy, production domain/HTTPS।
2. Firebase Web app নিবন্ধন, Web app ID, Phone Authentication ও authorized domain।
3. Firebase Admin service account Render secret-এ যোগ।
4. অনুমোদিত নিরাপদ NID private storage, consent, সীমিত admin review, retention/deletion ব্যবস্থা।
5. AdMob অ্যাকাউন্টে অ্যাপ নিবন্ধন, App ID ও প্রতিটি placement-এর Ad Unit ID; SDK সংযুক্তি এবং বাস্তব বিজ্ঞাপন পরীক্ষা।
6. Super Admin UID, admin credentials ও TOTP secret নিরাপদে Render secrets-এ যোগ।
7. সম্পূর্ণ বহু-ভাষা অনুবাদ; বর্তমানে বাংলা/ইংরেজি UI-ই আছে।
8. বাস্তব Android/iPhone-এ OTP, NID flow, listing, rented close, phone privacy, notifications ও account deletion পরীক্ষা।
9. Android release signing key দিয়ে signed AAB এবং Play Store review; iPhone PWA HTTPS/Safari পরীক্ষা।

## নিরাপত্তা
- Payment gateway দরকার নেই; ব্যবহারকারীর কাছ থেকে কোনো অর্থ নেওয়া হবে না।
- Identity storage disabled থাকলে NID ছবি/নম্বর সংগ্রহ করা যাবে না এবং বিজ্ঞাপন প্রকাশ বন্ধ থাকবে।
- Secret/password/service-account/TOTP/GitHub token GitHub-এ commit করা যাবে না।

## সীমাবদ্ধতা
এই সোর্স একা live service, AdMob revenue বা store-ready signed app তৈরি করে না। Hosting, Firebase secrets, secure identity provider, AdMob IDs, release signing ও device QA প্রয়োজন।
