# Premium design review — proposed, not implemented
Goal: a quiet audio-first devotional companion, never a competitor clone. Three primary destinations plus tools, with five bottom tabs Today / Listen / Jap / Studio / Library and settings via top avatar. Preserve routes to all existing capabilities; do not remove working features. Proposed tokens: warm ivory #F9F5EC, deep pine #12483D, muted brass #B88642, ink #202D27; dark base #10231F, pale text #F5F0E4. Noto Sans Devanagari and system sans, readable Sanskrit line height, 48dp targets, TalkBack labels, no contrast-reducing gold body text, animation reduced-motion option. Artwork: original commissioned or licensed still-life / abstract nature with rights ledger. No new content claim.
 
## Mobile layouts (wireframe, review only)
```
TODAY                 LISTEN                 JAP
Kunj Ringtone   ○     Search sounds          Choose deity      ▾
Good morning          Mantra | Calm | Tones  [Mantra + meaning]
[Daily reflection]    [Artwork][Title] ▶     ( circular count )
Play · Read           [Mood / duration]      27 / 108
[Morning routine]     [Artwork][Title] ▶     Undo       New mala
Naam Jap  •  Alarm    [Saved · Offline]      Remind me
[Continue listening]  [Mini player    ▶]    [Private history]
Today Listen Jap      Today Listen Jap       Today Listen Jap
Studio Library        Studio Library         Studio Library

PLAYER                STUDIO                 SACRED LIBRARY
← Now listening       Choose source          Search text
[Original artwork]   Record / Import        Gita | Ramayana | ...
Title · verified      [Waveform handles]     [Source + edition]
00:12 ━━○━━ 00:30    Start / End            [Devanagari text]
Repeat ◀ ▶ ▶ Sleep    Layer · Gain           [Translation]
Save  Tone  Share     Preview                Listen | Save
                      Export WAV             Availability label
                      Explicit set tone
```
Flows: Today→reflection→text/player; Listen→filter→track→player→explicit export/ringtone/share; Jap→deity→counter→optional gentle reminder; Studio→choose/import/record→trim→mix→preview→SAF export or explicit OS tone; library→source→chapter→verse→read/listen if available; profile→saved/theme/language/accessibility/privacy/reset; calendar→location/timezone→verified date/source→reminder; landing→truthful platform comparison→test build instructions. Native media player and Clock handoff remain distinct. Error, unavailable, permission denial, empty state and offline designs required. Accessibility and user testing precede implementation. This is low-fidelity screen/layout proposal, not final hi-fi artwork or production UI.
