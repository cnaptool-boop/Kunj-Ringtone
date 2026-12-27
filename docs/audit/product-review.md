# Kunj Ringtone | Product and editorial decisions
27 December 2026 • Proposed for review

## First use and navigation
Start with one dependable offline sound, one optional practice and one source card. Today is a shortcut to the three pillars. Listen contains Studio and explicit ringtone/export actions. Practice contains Jap, meditation and reminder settings. Discover holds search and reviewed readings. Profile is accessed from the header. This revises the earlier five-tab suggestion. Keep all working destinations accessible during any later migration. No navigation changes have shipped.

[13-screen review](https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52059716994/artifacts/17955254667) • [HTML](../design/Review.html). The sample numbers, time, audio selections and available readings illustrate states. These are static concepts.

| Screens | User problem and proposed behavior | Validation before implementation approval |
|---|---|---|
| 01–02 Welcome, language | A visitor wants to hear something without account setup. Offer language and a skippable first goal. | No unsolicited permissions. Reach a sound within 30 seconds. |
| 03 Today | Resume yesterday's practice quickly. Show one sound and one local session. | Correct resume state after offline restart. |
| 04 Listen | Find a sound and see what works offline. Filter by type and duration. | Test Hindi, English and Bansuri variants, airplane mode. |
| 05 Player | Separate playback from system changes. Give repeat, timer and explicit actions. | One player, accessible elapsed time, focus and independent tone checks. |
| 06 Texts | Know what a passage means and who verified it. Show edition, translation and narration separately. | Verify every displayed attribution and unavailable state. |
| 07 Jap | Avoid lost progress. Give a large count surface, undo and per-deity state. | 108 taps, rotation, undo, relaunch, no cross-deity leakage. |
| 08 Meditation | Start a predictable quiet interval. Offer a private timer and optional end cue. | Check interruption, background, cancellation and end accuracy. |
| 09 Alarm | Distinguish a Clock wake-up from an approximate reminder. | User can explain which app controls delivery. Test denied permissions. |
| 10 Studio | Hear a selection before exporting. Keep waveform handles, mix and export separate. | Accessible numeric alternatives and 15 s marker test. |
| 11 Search | Bridge script and spelling differences. Provide aliases and honest offline results. | Recognize reviewed multilingual variants and clear no-result recovery. |
| 12 Profile | View local activity without social pressure. Offer saved mixes and progress. | Clear one mix without affecting others. |
| 13 Settings | Understand privacy choices. Explain portal scope, full reset and permissions. | Cancellation and reset on physical and virtual devices. |

Art direction uses an original riverside silhouette, temple arches, evening lamps and a mala ring. Warm ivory and pine for reading, dark teal and restrained brass for listening. The illustrated composition repeats in these exploratory screens. Commission or create additional scene variations only after approval. Target 48dp controls, 4.5:1 body contrast, readable conjuncts and vowel marks with appropriate Devanagari fonts, 200% text, screen reader labels, reduced motion and optional 150–220 ms transitions. Validate 320–430dp displays and landscape. Animation, dynamic type testing and final artwork are pending.

## Editorial controls
[Initial review register](content-review.csv) lists the 18 bundled sounds and 16 Jap catalog entries by ID. HOLD means no independent commercial clearance. [Narration notes](../../readings/README.md) identify the synthesized Hindi voice. Procedural origin alone does not complete the rights review.
1. Assign a permanent ID and preserve the original work, edition, publisher, exact locator, language, link, access date and file hash. Distinguish scripture, devotional usage, commentary and reflection. No invented saint attribution. Register all other book entries and educational items before expanding.
2. Two-person review compares exact Devanagari, sandhi, punctuation, variant readings and transliteration. A bilingual editor separately verifies meaning, translator, edition and reuse rights. Note disagreements and preserve tradition-specific context.
3. Record performer or synthetic voice, consent, model terms, recording owner and master source. A qualified reader signs off pronunciation and cadence against the approved text. Test actual loudness, clipped consonants, repeated joins and devotional context. Provide non-verbal alternatives for interruptible sounds.
4. Document permissions for download, playback, editing, ringtone use, redistribution, monetization, territory and expiry individually. Disable only unlicensed distribution routes after owner review. Keep contracts in restricted storage. No celebrity voice imitation or unauthorized media.
5. For festivals use a named regional calendar and a second independent reference or local temple calendar. Record location, IANA zone, local sunrise, tithi boundary, tradition, DST handling, rule version and reviewer. Explain differences between home and current city. Withhold unresolved dates. Never assume converting an India timestamp determines a local observance.
6. Status moves from HOLD to text, audio and rights approvals, then final editor approval for a specific version. Reopen after changes or rights expiry. Maintain a correction channel, log, withdrawal option and rollback. No automatic release.

## Website and brand
Current source has a Hindi document, viewport, theme colors and simple product title. Root tree shows the single-page site and no root robots.txt or sitemap. Current public URL could not be fetched by the review service. Reconfirm performance, links, crawl/index status and visual responsiveness on the live host. The in-app policies still describe a prototype and refer to GitHub for support.
Use the same sound titles, river artwork, colors and language switch on web and Android. Lead with “Listen offline, count your Jap and create a personal tone.” Separate browser download, Android test installation, and planned features. Show package version, date, checksum, limitations and debug update warning. Offer live help pages for file export, Clock confirmation, recording privacy, accessibility and corrections. Present publisher identity, support address, terms, privacy, copyright and complaint handling before commercial launch. Use unique titles and descriptions, canonical links and localized editorial URLs for reviewed material. Validate sitemap, structured data against visible claims, actual phone layout, accessibility and installation. No fake ratings or unsupported store offers. No change to the live site.
