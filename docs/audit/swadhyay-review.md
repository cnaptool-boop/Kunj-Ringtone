# Kunj Ringtone | Artwork and Swadhyay review
27 December 2026 • Review branch only. The website and Beta.3 are unchanged.

[Review ZIP](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092256393/artifacts/17968759665) includes study-preview.html, actual Chromium captures under captures/ and static design proposals under concepts/. The 13 designs combine splash and onboarding. Sample states in concepts are illustrative. Open the HTML after extracting the ZIP. [CI log](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092256393). Screenshots were generated, not individually approved by a visual reviewer.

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

[Study APK](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092402938/artifacts/17968748773) · [Android CI](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092402938). Separate package io.kunj.ringtone.study, debug version 0.6-study.1 code 10. SHA-256 9d005546f7ce497525d4d81e81281c2d5e1217ecedd9f4e54c5e749f6e6de22d. API 36 install, basic navigation, legacy Sacred Texts controls and private reset passed. No audio output on emulator. New Swadhyay path verified separately in browser. Static alignment only on this APK. Beta.3 16 KB emulator result applies only to that earlier APK.