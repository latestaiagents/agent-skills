---
name: product-demo-video
description: |
  Workflow for product demo and feature walkthrough videos: preparing a clean demo environment, recording the screen (manually or with scripted Playwright browser recordings), editing the recording, and adding motion overlays such as zooms, callouts, titles, and captions.
  Use this skill when the user wants a product demo, feature announcement video, onboarding walkthrough, changelog video, or a polished screen recording.
  Activate when: product demo, demo video, screen recording, walkthrough video, feature video, changelog video, onboarding video, record my app, Playwright video, recordVideo, zoom in on UI, callouts, cursor highlight.
---

# Product Demo Video

**A demo video shows one user achieving one outcome, in a clean environment, at a pace a newcomer can follow.**

## When to Use

- Announcing a feature or release
- Onboarding or help-centre walkthroughs
- Landing-page hero loops and social clips of the product
- Turning a manual QA flow into a repeatable, re-recordable demo

## When NOT to Use

- Pure motion-graphics explainers with no product UI: use `video-production-pipeline`
- Bug reproduction videos for engineers: record raw, no editing needed

## Workflow

### Step 1: Define the Story

Write the outcome as one sentence: "A new user connects Slack and gets their first alert." Then list the minimum clicks to get there. Cut every step that is not on that path (settings tours, alternative routes, edge cases).

Plan the length from the shot list, and split long flows into a series rather than one long video.

### Step 2: Prepare a Clean, Safe Demo Environment

- **Use seeded demo data.** Never record production customer data, real emails, API keys, or internal URLs.
- Use a dedicated demo account with a neutral name and avatar.
- Hide notifications and personal bookmarks; close unrelated tabs and apps.
- Fix the window size to the target resolution (for example 1920×1080) and set browser zoom so text is legible when scaled down.
- Set the UI to a known state (light or dark theme, language, feature flags) and document it, so the demo can be re-recorded after the next UI change.
- Disable animations or loaders that make timing unpredictable, if the app has a setting for it.

### Step 3: Record

Pick the recording method by how often the demo will be re-shot.

| Method | Use when | Notes |
|--------|----------|-------|
| macOS Screenshot toolbar (Shift-Command-5) | One-off, quick recordings on a Mac | Record the entire screen or a selected portion; saves a `.mov` |
| OBS Studio | Cross-platform, multiple sources, webcam overlay | Free and open source; configure output resolution and frame rate to match the edit |
| Playwright `recordVideo` | The demo should be reproducible and re-recorded after UI changes | Scripted, deterministic clicks; no cursor jitter |

Scripted browser recording with Playwright:

```ts
import { chromium } from "playwright";

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: { width: 1920, height: 1080 },
  recordVideo: { dir: "recordings/", size: { width: 1920, height: 1080 } },
});
const page = await context.newPage();

await page.goto("https://demo.example.com/login");
await page.getByLabel("Email").fill("demo@example.com");
await page.getByRole("button", { name: "Sign in" }).click();
await page.waitForTimeout(800); // deliberate pause so the viewer can read the screen
await page.getByRole("link", { name: "Integrations" }).click();

const videoPath = await page.video()?.path(); // available after the page/context closes
await context.close(); // must await close, or the video is not saved
await browser.close();
console.log(videoPath);
```

Notes from the Playwright docs: if `size` is not set, the video is scaled down to fit 800×800, so set it explicitly and match it to the viewport. Re-encode the recording to your edit format (for example H.264 MP4) before editing. Add deliberate pauses: real users need time to see what changed.

Record audio (VO) separately from the screen. It is easier to re-record one line than a whole take.

### Step 4: Edit the Recording

Rough cut with FFmpeg (recipes in `ffmpeg-post-production`):

1. Trim dead time at the start and end, and any loading waits (cut, or speed up visibly).
2. Join takes with the concat demuxer, re-encoding if takes differ.
3. Lay VO over the cut, then normalize loudness.

Pacing: hold on each new screen long enough for a first-time viewer to find what changed. If the VO and the UI disagree, re-time the video to the VO.

### Step 5: Add Motion Overlays

Import the edited recording into a composition (Remotion or HyperFrames) for overlays. Use the official framework skill for the code; the design rules are:

| Overlay | Purpose | Rule |
|---------|---------|------|
| Zoom / punch-in | Make small UI readable | Zoom to the element being used; ease in, hold, ease out. One zoom per action |
| Callout / highlight | Point at the control | Appears just before the click; disappears after |
| Cursor emphasis | Track the pointer | Subtle ring or enlarged cursor; no trails |
| Title card | Name the feature | Short, held still, inside safe areas |
| Step labels | Orient in multi-step flows | "1 / 3" style counters only if there are real steps |
| Captions | Sound-off viewing, accessibility | See `captions-and-transcription` |

Apply `motion-design-principles`: one focal point at a time, ease-out entrances, no animation while text is being read, no flashing.

For vertical cuts, do not centre-crop the 16:9 recording. Re-frame around the active UI region per shot, or record a second take at a mobile viewport.

### Step 6: Review

- [ ] No real customer data, secrets, internal URLs, or personal notifications visible in any frame
- [ ] The outcome sentence from Step 1 is achieved on screen
- [ ] Every click is visible and explained (VO, caption, or callout)
- [ ] UI text legible on a phone for vertical cuts
- [ ] Captions corrected and attached
- [ ] Demo environment state documented, so the video can be re-shot

Scrub frame by frame around login screens, settings pages, and browser address bars. Sensitive data usually leaks there.

## Best Practices

1. One outcome per video; split long flows into a series
2. Record in a seeded demo environment, never production
3. Script the recording (Playwright) when the UI will change and the demo must be re-shot
4. Record VO separately and edit picture to the VO
5. Zoom to the element in use instead of shipping unreadable full-screen UI
6. Re-frame for vertical deliberately; do not auto-crop
7. Review every frame for leaked data before publishing

## References

- Playwright videos: https://playwright.dev/docs/videos
- Playwright `browser.newContext` `recordVideo` options: https://playwright.dev/docs/api/class-browser
- Apple Support, take a screenshot or screen recording on Mac: https://support.apple.com/guide/mac-help/take-a-screenshot-or-screen-recording-mh26782/mac
- OBS Studio: https://obsproject.com/
- Remotion agent skills: https://github.com/remotion-dev/skills
- HyperFrames: https://github.com/heygen-com/hyperframes
