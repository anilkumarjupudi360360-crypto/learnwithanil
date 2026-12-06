# Learn with Anil — Android app

This branch holds the Android app for https://learnwithanil.in (package `in.learnwithanil.app`).
It is a Trusted Web Activity: the app opens the live website full screen, so every change on the
website shows in the app at once. Only the app name, icon, colours and Play Billing setup live here.

- `android/` — the Gradle project (generated with Bubblewrap 1.28.1; no Google Play billing: passes are bought only on the website,
  Anil 6 Dec 2026; the app opens paid content for any account that has the pass).
  Launch URL: `https://learnwithanil.in/?source=twa` (the site uses `source=twa` to switch on app mode).
- `.github/workflows/android-build.yml` — on every push to this branch, GitHub builds the unsigned
  release bundle (`app-release.aab`) and a debug APK and force-pushes them, with the build log and a
  `STATUS` line, to the `android-builds` branch.
- Signing: the release bundle is signed with the private upload key (`learnwithanil-upload.jks`,
  alias `upload`), which is never committed. Google Play re-signs it with the app signing key
  (Play App Signing). Upload key SHA-256:
  `F8:15:F2:9C:70:26:71:F2:EC:F3:C8:54:C0:2A:B2:3E:43:C8:7A:69:C0:96:74:A2:27:FD:86:15:41:FD:9A:10`
- The website's `/.well-known/assetlinks.json` must list the SHA-256 of the upload key and of
  Google's app signing key (Play Console → Test and release → App integrity), or the app shows a
  browser address bar.

To release an update: raise `versionCode`/`versionName` in `android/app/build.gradle` (and
`android/twa-manifest.json`), push here, fetch `android-builds`, sign the `.aab` with `jarsigner`,
upload to Play Console.
