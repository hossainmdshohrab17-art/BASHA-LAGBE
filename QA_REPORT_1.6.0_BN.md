# QA রিপোর্ট ১.৬.০

- Backend automated tests: 59/59 passed.
- `node --check web/app.js`: passed.
- `node --check server/src/app.js`: passed.
- Project structural validator: passed (6 XML, 2 JSON, package/Firebase/logo checks).
- Android app label resources: Bengali, English, Hindi, Arabic added.
- Android listing cards use each listing’s ISO currency; ad form suggests country/currency from device region.
- Web manifest JSON: validated.
- Android APK/AAB compile: not run; Android SDK and Gradle executable are unavailable in this environment.
- Play Store publication and real-device language switching: not tested.
