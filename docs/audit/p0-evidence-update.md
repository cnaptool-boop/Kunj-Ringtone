# P0 evidence update — 26 December 2026
Baseline: main and backup/v0.6-beta.1-audit remain 98950ef02901514abd3bc30e08ac96846a6e53d9. This branch is engineering-only.

## Confirmed beta.2 CI
Run https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51964594676 at fe9a37e19310b16cbceae498b47ffcce4c634ebe. Build job 160665334424, emulator job 160666759404 both success. Build, testDebugUnitTest, lintDebug, unsigned bundleRelease, ZIP 16KB alignment and ELF PT_LOAD alignment 16384 on two 64-bit libraries passed. API36 x86_64 smoke installed APK and navigated portal, language, global companion, Sacred Texts loop controls, Jap and settings. Emulator used -no-audio. No physical device evidence. Prior run failed sdkmanager provisioning (51964275988), fixed in fe9a37e. Beta.2 artifact https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/51964594676/artifacts/17918104866 includes APK and APK checksum file; artifact ZIP digest is not APK hash.

## P0 acceptance
| ID | Implementation | Evidence / remaining gate |
|---|---|---|
| KR-001 | Separate export, ring, alarm, share routing c3ff75a560a62e77e9adfb72545cb476849d6984 | JS regression and build pass; actual system readback, share receiver, Clock alarm delivery independently required. |
| KR-002 | SDK36, 16KB gate, toolchain 0015ffe876345c260e4a579fc53d682e7492f3fd / fe9a37e | Beta.2 CI passed; ARM64 16KB physical runtime, OEM/API coverage, dependency security and AAB output gates open. Beta.3 adds signature/package/checksum logs and dependency graph. |
| KR-003 | Beta.3 native Profile reset with explicit confirmation calling ActivityManager.clearApplicationUserData | Test added for cancel, private fixture deletion, and fresh portal language; pending CI. Device reminder cancellation, persisted data, permission/URI reset, external preservation and reboot verification still needed. |
| KR-004 | 0015ffe876345c260e4a579fc53d682e7492f3fd exact portal and mic origins, file chooser content URI, verse allowlist; beta.3 native import scheme check | PortalPolicy/Pcm JUnit passed beta.2; legacy JS bridge remains. Need real malicious frame/request, permission/picker tests, scoped bridge review. |
| KR-005 | No production signing or submission | Owner publisher and signing decisions, store listing, policy/data safety and review of signed AAB pending. |
| KR-006 | No unverified content added | Each text, translation, date, recording, artwork and license requires provenance; qualified review before publication. |

## Reset semantics
Portal-only reset removes portal preferences, Jap history, IndexedDB mixes and portal reminders. Complete private reset is in Phone audio tools > Profile > Reset all app data. Native dialog explicitly warns that the OS closes the app; Android clears private data in both areas, app caches, notifications and URI grants, revokes runtime permissions. Android API: https://developer.android.com/reference/android/app/ActivityManager#clearApplicationUserData(). Public MediaStore tones, SAF exported documents, original imports, shared recipient copies, system ringtone selections and Clock alarms are separate and not deliberately deleted or reverted. User manages them in Files, Sound settings and Clock. No cloud storage, no added permissions. Neither an actual physical test nor a forensic erasure claim.

## Beta.3
Version code 10, version name 0.6-beta.3, package io.kunj.ringtone, minSdk26 target36, debug test build. Build not yet validated at this update. Do not distribute until CI evidence is reviewed. UI redesign remains separate; no publishing.
