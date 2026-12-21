# বাসা লাগবে — বর্তমান চূড়ান্ত নিয়ম (১.৬.১০)

- আন্তর্জাতিকভাবে ব্যবহারযোগ্য প্ল্যাটফর্ম; country code ISO 3166-1 alpha-2, currency ISO 4217 এবং phone E.164 format।
- বাসা, ফ্ল্যাট, রুম ও রুমমেটের বিজ্ঞাপন দেওয়া, খোঁজা, ভাড়া হলে বন্ধ করা এবং নিজে বিজ্ঞাপন সরানো—সব সম্পূর্ণ ফ্রি। কোনো posting fee, rented fee, service charge বা subscription নেই।
- মালিকের পরিকল্পিত আয়ের উৎস Google AdMob; প্রকৃত AdMob ID ও অনুমোদন ছাড়া বিজ্ঞাপন-আয় চালু বলা যাবে না।
- Listing type: apartment, room, house, roommate। Roommate count ১–১০; gender preference any/male/female।
- Public listing feed-এ phone number প্রকাশ হয় না। Contact details authenticated user route-এ শুধু active listing-এর জন্য।
- বিজ্ঞাপন rented/removed হলে listing contact phone field খালি হবে; account-এর verified phone number অক্ষত থাকবে।
- পরিচয় যাচাইয়ে নিরাপদ private storage, consent, restricted review, audit এবং retention/deletion controls না থাকলে ID সংগ্রহ ও ad publication fail-closed থাকবে।
- UI বর্তমানে বাংলা ও English; পূর্ণ বহু-ভাষা অনুবাদ বাকি।
- Super Admin-এর নির্ধারিত প্রবেশপদ্ধতি: শুধু নিবন্ধিত মোবাইল নম্বর ও পাসওয়ার্ড; fingerprint, Face Unlock বা অন্য biometric gate থাকবে না।
- Super Admin-এর অনুমতি অবশ্যই server-side owner identity/UID দিয়ে যাচাই হবে; client-side flag দিয়ে admin হওয়া যাবে না।
- গুরুত্বপূর্ণ বাস্তব অবস্থা: এই নিয়মটি এখনকার source archive-এ সম্পূর্ণ প্রয়োগ হয়েছে—এমন প্রমাণ নেই। Android source ও source-guard test archive-এর ভেতরে থাকায় সংশোধন এবং CI verification এখনো বাকি।
