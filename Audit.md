# Kunj Ringtone | Artwork and Swadhyay review
27 December 2026 • Review branch only. The website and Beta.3 are unchanged.

[Review ZIP](https://raw.githubusercontent.com/cnaptool-boop/Kunj-Ringtone/kunj-study-review-v1/Kunj-Review.zip) includes study-preview.html, actual Chromium captures under captures/ and static design proposals under concepts/. The 13 designs combine splash and onboarding. Sample states in concepts are illustrative. Open the HTML after extracting the ZIP. [CI log](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092256393). Screenshots were generated, not individually approved by a visual reviewer.

## Audit
| Section | Current image | Actual content | Problem | Proposed image | Status |
|---|---|---|---|---|---|
| Home | Atlas tile by ID | Selected tone | A book or personal mix could inherit unrelated art | Explicit sound map | Implemented, home captured |
| Satsang | First instrument tile | Bhajan Marg | Unrelated instrumental thumbnail | Devotional gathering | DOM verified |
| Pravachan | Second and third tiles | Teacher channels and talk | Unrelated bell or strings | Scripture lectern and speaker addressing audience | DOM verified |
| Swadhyay | Book initials | Reading catalog | Initials lack specificity | Retain titled book spines until approved edition art | Reviewed, unchanged |
| Sacred texts | Rotated instrument covers | Verse and recitation | Could imply instrument | Open manuscript for texts, mala for chants | Implemented |
| Mantras | Rotated covers | Name repetition | Misleading sound imagery | Mala with explicit title | Implemented for player |
| Bhajans | Channel links | External video | Cannot assert track artwork | Use source-specific talk illustrations only | No dedicated local album |
| Flute / peacock | First tile | Bansuri | Feather alone could obscure the instrument | Bamboo flute and feather together | Implemented |
| Temple bells | Atlas crop | Bells | Crop dependent | Single suspended brass bell | Implemented |
| Strings | Guitar-like atlas crop | Tanpura | Incorrect instrument | Long neck, four pegs, drone resonator | Implemented |
| Percussion | Fourth tile | Tabla | Arbitrary fallback for personal mixes | Paired tabla | Implemented |
| Meditation | Track 6 tile | Tanpura | Shared sprite crop | Tanpura illustration | Implemented |
| Library | Numeric rotation | Mixed media | IDs choose unrelated art | Explicit mapping by sound ID | Implemented |
| Ringtones / alarm | Shared track cover where present | Chosen sound | Assignment is a separate action | Retain selected audio's subject | Reviewed |
| Studio | Fourth tile | User recording or mix | Implied tabla | Waveform | Implemented |
| Guitar and dedicated peacock | No separate catalog item found | No matching item | Adding cards would imply unavailable sounds | Reserve dedicated art for actual additions | Not started |

New illustrations are authored as inline vector paths with no external image requests. 1.6:1 wide cards, square thumbnails, contained instruments and no speaker likeness claims. Unknown talks omit the image. Remaining QA includes artwork review, thumbnail readability, landscape, old WebView, zoom and night mode. The old sprite is removed from the generated edition.

## Reader
The old handler synchronously searched speechSynthesis voices and asked for Hindi or Sanskrit installation when none were returned. Missing APIs, delayed enumeration and missing languages all affected this path. We have no phone logs to distinguish the user's exact device condition. The original six readings are excerpts and cannot stand in for longer verses.

[Voice QA](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52063465840) uses the existing project's Kokoro hf_alpha Hindi synthetic voice on 31 selected texts. The branch embeds compressed recordings keyed by book, locator and exact source text. The original text must match. No live TTS dependency for these selections. Other online verses retain a labelled optional device voice and a reading fallback. Missing recordings stay unavailable. Play state follows media events. Native HTML media controls provide pause, resume, position and seek. Repeat and stop are separate. Changing chapter or leaving cancels the current selection. This is foreground passage playback. No full-chapter or lock-screen guarantee.

Chromium with network and speechSynthesis disabled passed progress, pause, seek assignment, resume, loop toggle and chapter change on Gita 1, 2, 18, plus playback progress on Isha, Chalisa and Yoga. All 31 decoded with nonzero samples. Additional tests required for repeat wrap, damaged file, interruption, screen lock, hearing, interrupted playback recovery, pronunciation and full-device compatibility. Actual speaker output remains unverified. Voice files are synthetic QA fixtures. No verified human narration, pronunciation clearance or commercial rights approval is implied.

## Product priorities
| Pillar and opportunity | User value | Complexity | Maintenance | Decision |
|---|---|---|---|---|
| Listen · Offline starter library | High | Medium | Medium | First, certify audio |
| Discover · Selected passage listening | High | Medium | High | First, verify recordings and sources |
| Practice · Private Jap | High | Low | Low | Preserve, verify recovery |
| Listen · Favourites | High | Low | Low | Preserve existing behavior |
| Listen · Continue listening | High | Medium | Low | Next, persist explicit local position |
| Discover · Verified meanings | High | Medium | High | Editorial gate |
| Discover · Relevant Satsang | High | Low | Medium | Validate external channel links regularly |
| Practice · Meditation timer | High | Medium | Medium | Require background tests |
| Practice · Morning and evening sessions | Medium | Medium | Medium | Pilot after timer |
| Practice · Alarm profiles | High | High | High | Hold until Clock delivery is proven |
| Practice · Personalized Today | Medium | Medium | Medium | Start with local preferences |
| Listen · Saved playlists | Medium | Medium | Medium | Defer pending repeat usage |
| Discover · Daily recommendation | Medium | Medium | High | Reviewed pool only |

Flow: Today → Listen → player or Studio. Practice → Jap, meditation or Clock. Discover → Satsang or Swadhyay → book → chapter → selected verse. Profile → settings and privacy.
Before expansion record work, edition, language, locator, approved text hash, translator and license, recording source, performer or voice permission, distribution scope, expiry, pronunciation and reviewer. Require independent Sanskrit and Hindi/English reviews. Distinguish regional traditions and location-specific dates. Commercial use remains on hold. Optional larger packs should show language, narrator, rights, size, download progress, integrity and removal before offline use.

[Study APK](https://raw.githubusercontent.com/cnaptool-boop/Kunj-Ringtone/kunj-study-review-v1/Kunj-Ringtone-v0.6-study.1.apk) · [Android CI](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092402938). Separate package io.kunj.ringtone.study, debug version 0.6-study.1 code 10. SHA-256 9d005546f7ce497525d4d81e81281c2d5e1217ecedd9f4e54c5e749f6e6de22d. API 36 install, basic navigation, legacy Sacred Texts controls and private reset passed. No audio output on emulator. New Swadhyay path verified separately in browser. Static alignment only on this APK. Beta.3 16 KB emulator result applies only to that earlier APK.

## All 31 embedded MP3 recordings and exact text mappings

Each reference below is the key in studyBank. Its value contains the exact passage and embedded base64 audio. Hashes cover the decoded MP3 bytes. These are selected passages, with no human narrator or editorial approval claimed. Kokoro hf_alpha Hindi voice, 0.88 speed, normalized punctuation and spoken Om. Verify Sanskrit vowel length, sandhi, accents, intended edition, translation rights, model terms, voice rights and permission for commercial download separately. Audio is generated from the original passage field only.

### 01 · gita:1.1

धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः ।
मामकाः पाण्डवाश्चैव किमकुर्वत सञ्जय ॥

MP3 · 55724 bytes · SHA-256 `a07c9c91793b40458b1cca6d29098e942f61aac0dc7ccf0bdb608433e53d59a7`

### 02 · gita:2.47

कर्मण्येवाधिकारस्ते मा फलेषु कदाचन ।
मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि ॥

MP3 · 56876 bytes · SHA-256 `8d15891f894d9055afd01010c90b3055d00eebfc63d5eb4b69dda05c4324d317`

### 03 · gita:2.50

बुद्धियुक्तो जहातीह उभे सुकृतदुष्कृते ।
तस्माद्योगाय युज्यस्व योगः कर्मसु कौशलम् ॥

MP3 · 57836 bytes · SHA-256 `a85f7dc4fede555aedf475bbbb8205c8bc8211df1191ddfca81bd715d343fe26`

### 04 · gita:3.19

तस्मादसक्तः सततं कार्यं कर्म समाचर ।
असक्तो ह्याचरन्कर्म परमाप्नोति पूरुषः ॥

MP3 · 56300 bytes · SHA-256 `f0caad4f253a43f9f409b308e4583304e772ceab5c901a9e0a7d262682b1a823`

### 05 · gita:4.7

यदा यदा हि धर्मस्य ग्लानिर्भवति भारत ।
अभ्युत्थानमधर्मस्य तदात्मानं सृजाम्यहम् ॥

MP3 · 59756 bytes · SHA-256 `f8264f0f1a80cfa7884b18087353280b7dd3ea671f51573ea55a191640d86352`

### 06 · gita:5.10

ब्रह्मण्याधाय कर्माणि सङ्गं त्यक्त्वा करोति यः ।
लिप्यते न स पापेन पद्मपत्रमिवाम्भसा ॥

MP3 · 59756 bytes · SHA-256 `0916097a451ee9059686bc3f9d535a58dddc4da76729603d14a397ffbcd28a64`

### 07 · gita:6.5

उद्धरेदात्मनात्मानं नात्मानमवसादयेत् ।
आत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः ॥

MP3 · 58796 bytes · SHA-256 `098816180742336b6af2f362ff6df9d83db329d3752994e763bc6bb8c8b56c13`

### 08 · gita:7.7

मत्तः परतरं नान्यत्किञ्चिदस्ति धनञ्जय ।
मयि सर्वमिदं प्रोतं सूत्रे मणिगणा इव ॥

MP3 · 55916 bytes · SHA-256 `9c6e52d3c96a0bc70e9298faf634b4f814033f6e2cfcc0d36ca22940f83a8492`

### 09 · gita:8.5

अन्तकाले च मामेव स्मरन्मुक्त्वा कलेवरम् ।
यः प्रयाति स मद्भावं याति नास्त्यत्र संशयः ॥

MP3 · 58220 bytes · SHA-256 `9761cc7e468a6a67f4358cc5baf6095d125b6e06bbc4a03cd515e1d323e10671`

### 10 · gita:9.22

अनन्याश्चिन्तयन्तो मां ये जनाः पर्युपासते ।
तेषां नित्याभियुक्तानां योगक्षेमं वहाम्यहम् ॥

MP3 · 56492 bytes · SHA-256 `16b80a0d894c450bc38fddd1b093d21cfca43f10df32d3286a156f739a16a19b`

### 11 · gita:9.26

पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति ।
तदहं भक्त्युपहृतमश्नामि प्रयतात्मनः ॥

MP3 · 55148 bytes · SHA-256 `9087eb4bdf6784470727b8445e918f7bf4e0c6cd27ad31102a502755876ac21f`

### 12 · gita:10.8

अहं सर्वस्य प्रभवो मत्तः सर्वं प्रवर्तते ।
इति मत्वा भजन्ते मां बुधा भावसमन्विताः ॥

MP3 · 57836 bytes · SHA-256 `f67e745d18c56af8305663613b54e2466aec2c4c517ecaaa540e0c5f01f13429`

### 13 · gita:11.12

दिवि सूर्यसहस्रस्य भवेद्युगपदुत्थिता ।
यदि भाः सदृशी सा स्याद्भासस्तस्य महात्मनः ॥

MP3 · 61868 bytes · SHA-256 `14c7d904686fea10e67fd6427f94684c5e6334d2e491fca9e309300f85109341`

### 14 · gita:12.13

अद्वेष्टा सर्वभूतानां मैत्रः करुण एव च ।
निर्ममो निरहङ्कारः समदुःखसुखः क्षमी ॥

MP3 · 58412 bytes · SHA-256 `e924a367ade0823c061f9ee920bf1bb72b11f5732d8b54aec29de3f1793da5fe`

### 15 · gita:13.2

इदं शरीरं कौन्तेय क्षेत्रमित्यभिधीयते ।
एतद्यो वेत्ति तं प्राहुः क्षेत्रज्ञ इति तद्विदः ॥

MP3 · 57644 bytes · SHA-256 `db6fe93524eb2f1b0103e8a6ba805ef8dc3414742b295e85f1e21168627631b5`

### 16 · gita:14.26

मां च योऽव्यभिचारेण भक्तियोगेन सेवते ।
स गुणान्समतीत्यैतान्ब्रह्मभूयाय कल्पते ॥

MP3 · 54956 bytes · SHA-256 `4ac3c223be62deba1364c56a3044fa67bfeb8fd0bd388f2db9dcb8997bbfa3f2`

### 17 · gita:15.7

ममैवांशो जीवलोके जीवभूतः सनातनः ।
मनःषष्ठानीन्द्रियाणि प्रकृतिस्थानि कर्षति ॥

MP3 · 58220 bytes · SHA-256 `eef745d58ffcd3c1f397239cbcaf5c2fb5aa5822322f5a3e95493c7ee32a3036`

### 18 · gita:16.1

अभयं सत्त्वसंशुद्धिर्ज्ञानयोगव्यवस्थितिः ।
दानं दमश्च यज्ञश्च स्वाध्यायस्तप आर्जवम् ॥

MP3 · 58220 bytes · SHA-256 `f830dd1248f82497292371518b8ef8c784cb762f766dff21a2b549855aeea046`

### 19 · gita:17.15

अनुद्वेगकरं वाक्यं सत्यं प्रियहितं च यत् ।
स्वाध्यायाभ्यसनं चैव वाङ्मयं तप उच्यते ॥

MP3 · 59180 bytes · SHA-256 `682bce19054d46446ddc602afe4c48d714cd154f9f5dd3ce26ef5bffb6ba4bc1`

### 20 · gita:18.66

सर्वधर्मान्परित्यज्य मामेकं शरणं व्रज ।
अहं त्वां सर्वपापेभ्यो मोक्षयिष्यामि मा शुचः ॥

MP3 · 58220 bytes · SHA-256 `94bfb6144f1f5c14155f018f9c23c46e5b95943181ec767e8937a889e644ac62`

### 21 · isha:1

ईशावास्यमिदं सर्वं यत्किञ्च जगत्यां जगत् ।
तेन त्यक्तेन भुञ्जीथा मा गृधः कस्यस्विद्धनम् ॥

MP3 · 62060 bytes · SHA-256 `e76e3f3da154e799b7fa9a4b7c8e105f3debd142c3eaf8f33b18f86c1adf10cb`

### 22 · brihad:1.3.28

असतो मा सद्गमय ।
तमसो मा ज्योतिर्गमय ।
मृत्योर्मा अमृतं गमय ॥

MP3 · 43628 bytes · SHA-256 `37446e9ed422dececd6fd9ddb9ab064c6d0257357441ab3e2d3d1918e25468f3`

### 23 · katha:1.3.14 · अंश / excerpt

उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत ।

MP3 · 27692 bytes · SHA-256 `9bd5c154045eb894dc7d6782d49594dc2c243ea670f90161b18fc9c12d5ec127`

### 24 · mandukya:1 · अंश / excerpt

ॐ इत्येतदक्षरमिदं सर्वम् ।

MP3 · 22316 bytes · SHA-256 `dff5efc8f81de40193f5d27374b2094313094ca10bee1b602099ed61da305230`

### 25 · yoga:1.2

योगश्चित्तवृत्तिनिरोधः ।

MP3 · 17900 bytes · SHA-256 `4e4b93e41f37351beccc4ea8c00e452e818de50c9565b9fa2564dbd5fda7774d`

### 26 · yoga:1.3

तदा द्रष्टुः स्वरूपेऽवस्थानम् ।

MP3 · 21548 bytes · SHA-256 `759ad9dc66885c3528725fcea435aa5b68d6dd8de3f9c90ee51254b28dddedcc`

### 27 · brahmasutra:1.1.1

अथातो ब्रह्मजिज्ञासा ।

MP3 · 17708 bytes · SHA-256 `c6c7c59d1516da3262f00972a1c61461a1f0f6e81ba6dd426dc20272b19dbaed`

### 28 · naradabhakti:2

सा त्वस्मिन् परमप्रेमरूपा ।

MP3 · 18476 bytes · SHA-256 `c6f7254d73f1f7265a4dbca0831f327c20f419ec57b5d70fdb7ca6f72e135895`

### 29 · rig:3.62.10

तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि ।
धियो यो नः प्रचोदयात् ॥

MP3 · 40556 bytes · SHA-256 `3a93e2aae45de7aeb9381d78f25f9e9008af9e5a148515e69a405bb957ec3735`

### 30 · chalisa:आरम्भिक दोहा / opening doha

श्रीगुरु चरण सरोज रज निज मन मुकुर सुधारि ।
बरनऊँ रघुबर बिमल जसु जो दायक फल चारि ॥

MP3 · 62252 bytes · SHA-256 `d344607a39017e5cab5016e8c759ef95f55ccf28272a9d103d3bd3a56694f186`

### 31 · manas:सुन्दरकाण्ड · अंश / excerpt

राम काजु कीन्हें बिनु मोहि कहाँ बिश्राम ।

MP3 · 27500 bytes · SHA-256 `ce17586e5a8032368e8720a8fdc72be1c4b1b3905c0e26bd5ebfa9adfe4c6a17`
