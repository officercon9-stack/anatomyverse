# Android test build and real-device test plan (prepared, NOT built, NOT uploaded)

7 Dec 2026. Branch `claude/stage4-female-anatomy` (Stages 4 and 5). **Nothing has been pushed, built, or uploaded.** This build can never go to Google Play: see section 1.

## 1. What I prepared
| File | Purpose |
|---|---|
| `.github/workflows/android-test.yml` | Builds one **debug APK** in GitHub Actions. No secrets, no signing, no release bundle, no upload step. Output is a GitHub artifact kept 7 days. |
| `tools/android_perf_probe.js` | Paste into the phone's WebView console to measure frame rate, frame-time spikes, memory, GPU counters, load times and the time to focus each new structure. Changes nothing in the app. |
| This file | Build steps, device test plan, pass thresholds, results sheet. |

How the test APK is kept away from Google Play:
- It is built with the application id `com.officercon9.anatomyverse.test` and the label "3D Anatomy TEST", set at build time only (nothing is committed to the Android project). It installs **next to** your Play version, will not overwrite it, and cannot be uploaded to its listing.
- The workflow does not mention any secret, so it cannot sign or reach Play. It does not build an `.aab`.
- It does not run on `main`. It runs only for a pushed branch named `test-build/...`, or when started by hand.
- Because of the different application id, **in-app purchase cannot be tested** with this build. The free trial and the locked/unlocked screens are local logic and can be tested.

I could not build the APK in my workspace: it has Java and Gradle but no Android SDK, and the SDK, Google Maven, Maven Central and Gradle servers are blocked from it. The build therefore has to run on GitHub.

## 2. To get the APK (needs your yes)
I have not pushed anything. Pushing a `test-build/` branch is the only step; it does not touch `main`.
1. You say "push the test build". I run `git push origin HEAD:refs/heads/test-build/stage5` and watch the workflow.
2. When it finishes (about 10 to 15 minutes) the artifact `anatomyverse-TEST-debug-apk` appears on the run page. Download it on a computer or phone.
3. Install: on the phone open the APK file and allow "install unknown apps" for the file manager or browser once, or from a computer with the phone plugged in run `adb install -r app-debug.apk`.
4. Or do step 1 yourself: `git push origin claude/stage4-female-anatomy:test-build/stage5`.

If the build fails, the log shows the Gradle reason; I will fix and re-push the test branch only.

## 3. What has already been checked without a phone (see `STAGE5_STATUS.md`)
Headless Chrome with software rendering: regression suites, mobile layouts at 360, 393 and 412 px, search/selection/isolation/restore, male/female switching, the eight female views, the Android packaging step simulated (copy, delete full-size top-level GLBs, keep `models/lite/`). **Not tested: real GPU rendering, frame rate, touch input, memory pressure, thermals, or the Capacitor WebView.** That is what the phone test is for.

## 4. Devices
Please test on at least two phones and, if you can, three:
1. A low-end phone (about 3 GB RAM, Android 10 to 12, Mali or Adreno entry GPU). This is the one that decides whether the app is acceptable.
2. A mid-range phone (4 to 6 GB RAM).
3. A recent phone (optional, to compare).
Note for each: model, Android version, RAM, battery saver on/off, Wi-Fi or mobile data.

## 5. Test procedure and pass thresholds
The thresholds below are my suggested targets for a student app, not requirements from Google or from the app's code. Change them if you disagree.

Use the TEST app (icon label "3D Anatomy TEST"). Close other apps first. Start each run from a fresh launch.

| # | Area | What to do | Pass if |
|---|---|---|---|
| 1 | Loading | Force-stop the app, launch it, tap the 3D viewer, time until the body is shown and rotates | Under about 8 s on the low-end phone, no blank/black screen, no "could not load" message |
| 2 | Loading, offline | Turn on airplane mode, force-stop, relaunch | App and 3D body load from the device |
| 3 | Rendering | Switch Male, then Female. Rotate and zoom with one and two fingers for 30 s | Models drawn with no missing parts, no flashing or z-fighting between layers, no black or white meshes |
| 4 | Frame rate | Orbit continuously while running `await avProbe(15000)` (section 7) | Average at least 24 fps and p95 frame time under 50 ms on the low-end phone; at least 30 fps on the mid-range phone |
| 5 | Touch selection | In female mode, isolate the ovaries, then tap each one; do the same for the tubes and for the pelvic floor muscles | The tapped structure is selected and its name shown. Thin tubes may need a second tap. Note any structure that is hard to hit |
| 6 | Eight female views | ✨ Animate > each of the eight female views | Each opens, switches to female, isolates the right structures and frames them; restoring (Reset or Show all) brings the whole body back |
| 7 | Pelvic floor | Select each of the twelve new pelvic-floor structures from search | Each appears in the right place, the old levator ani is not drawn on top of them |
| 8 | Isolate and restore | Isolate three structures one after the other, then restore | No leftover hidden or transparent structure |
| 9 | Sex switching | Switch Male and Female ten times | No freeze, no crash, no growing slowness |
| 10 | Layouts | Portrait, then landscape, then portrait | Bottom bar and panels fit, nothing hidden behind the system bars |
| 11 | Lessons and quizzes | Open one lesson, one quiz, one FCPS question | They work as before |
| 12 | Memory and heat | Use the app for 10 minutes (orbit, switch sex, run the views). Run `avProbeMem()` at 0, 5 and 10 minutes | JS heap not growing without limit (within about 20 percent between 5 and 10 minutes); no crash; phone not uncomfortably hot |
| 13 | Interruptions | Switch to another app for 2 minutes, then return; rotate the phone while loading | The 3D view comes back (a short reload is acceptable); no blank view |
| 14 | Payment screens | Check the trial banner and the locked/unlocked screens | Same as the Play build. (Purchase itself cannot be tested here) |

## 6. Results sheet (copy, fill in, send back)
```
Device / Android / RAM:
Battery saver: on|off     Network: wifi|data
APK commit (shown in the run summary):

1 Load time (s):            blank screen? y/n
2 Offline load ok? y/n
3 Rendering problems (describe, or none):
4 avProbe: avgFps=   p95FrameMs=   over50ms=   worstMs=   gpu=
5 Touch selection: ovaries ok? y/n   tubes ok? y/n   pelvic floor ok? y/n   hard-to-hit structures:
6 Views 1..8 ok? (list failures):
7 Pelvic floor structures ok? y/n   old levator ani visible? y/n
8 Isolate/restore ok? y/n
9 Sex switching x10 ok? y/n
10 Layouts ok? y/n
11 Lessons/quiz/FCPS ok? y/n
12 usedJSHeapMB at 0 / 5 / 10 min:     crash? y/n    hot? y/n
13 Return from background ok? y/n
14 Trial/locked screens as expected? y/n
Anything else:
```

## 7. How to run the probe on the phone
1. Phone: Settings > About phone > tap "Build number" 7 times > Developer options > turn on **USB debugging**. Plug into a computer.
2. Computer: open Chrome and go to `chrome://inspect/#devices`. Allow the prompt on the phone. Under the "3D Anatomy TEST" WebView click **inspect**.
3. In the DevTools **Console** paste the contents of `tools/android_perf_probe.js` and press Enter. (If the console blocks pasting, type `allow pasting` first.)
4. Start orbiting the model with your finger, then in the console run `await avProbe(15000)`. Copy the JSON it prints.
5. `await avProbeSteps()` selects ten structures in turn and prints how long each took to draw two frames. `avProbeMem()` prints memory and GPU counters.
6. Capacitor enables WebView debugging for debuggable (debug) builds, so this should work. If the device does not appear in `chrome://inspect`, tell me and I will add a one-line debug setting to the test build only.

## 8. Known limits to keep in mind while testing
- The skeleton is male-derived for both sexes. The pelvis therefore does not show female pelvic shape.
- The Z-Anatomy pelvic-floor muscles are thin and low-resolution; the coccygeus has a small second part. These are known and listed for expert review.
- The female external structures, vagina and urethra are still the generated "Schematic 3D shape". They are waiting for commissioned models.
- None of the new records is expert-reviewed; they show "pending expert review".
