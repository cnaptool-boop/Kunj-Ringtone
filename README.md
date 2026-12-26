# Kunj Ringtone v0.6

Open `index.html` for the complete portable web edition with six embedded Sacred Text readings. `app.html` is the editable source, referencing the six original WAV files. Hindi/English spiritual audio, studio, daily practice, Naam Jap, scripture catalog, and Global Companion (8 cities, 16 selected festivals for 2027). Selected offline passages are included; full scripture editions and complete Panchang are not claimed. Web cannot directly set system tones or guarantee closed-app alarms. Synthetic Hindi readings require pronunciation review. External links use internet.

Web QA: `node qa/check.cjs`, then `python qa/browser.py` with Playwright and Chrome. See the Web verification workflow. Android v0.6-beta.1 is available as an installable debug-signed test APK; not a Play Store production build.

## Live website and verified Android beta

- [Live Kunj Ringtone website](https://cnaptool-boop.github.io/Kunj-Ringtone/)
- [Android APK ZIP artifact (GitHub sign-in required)](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51933117924/artifacts/17906516203)
- [Release notes and limitations](docs/releases/v0.6-beta.1.md)
- [Passed browser QA](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51933753435)
- [Passed Android build QA](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51933117924)
- [Passed Android 15 emulator QA](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51933455205)

Extract the APK from the artifact ZIP. Verify SHA-256 `388964aceacf087303c7f5b90cf4b7a33fb98aff505f6cef4acd62fa03bd6ce0`. Physical-device checks, production signing and content/legal reviews remain launch gates. Public release upload has not yet been completed.

## Previous development notes

# Kunj Ringtone

[**Open the offline download**](https://github.com/cnaptool-boop/Kunj-Ringtone/blob/main/index.html) · [हिंदी पाठ](readings/) · [Playback tests](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/workflows/offline.yml)

## हिंदी में

1. [index.html](index.html) पर **Download raw file** दबाएँ। डाउनलोड की गई पूरी फ़ाइल Chrome या Edge में खोलें।
2. **लाइब्रेरी → श्लोक व मंत्र → सुनें** चुनें। होम पर भी श्लोक व मंत्र का शॉर्टकट है।
3. दूसरा पाठ चुनने पर पिछला पाठ बंद हो जाता है। दोहराने के लिए प्लेयर का Loop बटन दबाएँ।

इस एक फ़ाइल में छह कंप्यूटर-निर्मित हिंदी पाठ हैं। इन्हें सुनने के लिए इंटरनेट या अलग से हिंदी वॉइस इंस्टॉल करने की ज़रूरत नहीं है। उच्चारण की समीक्षा बाकी है। अपनी पुरानी फ़ाइल और निजी मिक्स की कॉपी संभालकर रखें। ब्राउज़र अलग फ़ाइलों का डेटा अलग रख सकता है।

## English

Download **index.html** using the download icon on GitHub, then open the downloaded file in Chrome or Edge. Select **Library → Sacred Texts → Listen**. The six Hindi readings use embedded WAV data and the same player as the music. The web version exports audio. Confirm ringtones in Settings and alarms in the phone's Clock app.

## Maintaining the app

Edit [app.html](app.html) with the [readings](readings/) folder beside it. The offline build embeds the WAVs into index.html and tests all six playback controls with networking and browser speech synthesis unavailable. Do not edit the generated file directly. If the narration workflow is rerun, run the offline build manually after it finishes. No personal recordings are included in this repository.
