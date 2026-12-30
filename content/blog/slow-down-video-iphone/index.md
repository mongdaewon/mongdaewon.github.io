---
title: "How to Slow Down a Video on iPhone (All of It or Just One Part)"
description: "How to slow down a video on iPhone after recording: in Photos, tap Edit, then Playback Speed, and pick 50%. No speed button? The video is probably 30 fps, and here is how to slow that down too."
date: 2026-12-28
app: joinedit
---

To slow down a video on iPhone, open it in Photos, tap **Edit**, tap the **Playback Speed** button at the top right and pick **50%**. It is free, and you can do it long after recording.

If that button isn't there, the video was most likely shot at 30 frames per second, and Photos can't slow those down. You need a video editor for that. Both ways are below.

## How to slow down a video in Photos, without an app

These steps are from iOS 27. The buttons may sit in a different place on an older version.

1. Open the video in Photos and tap **Edit** (the button with three sliders).
2. Tap **Playback Speed**, the small gauge at the top right.
3. Pick **50%**, or a lower number if the list has one.
4. A row of small lines appears under the video strip. The part between the two tall marks plays slowly, and the rest plays at normal speed. Drag the marks to choose the part. To slow down the whole video, drag them to both ends.
5. Tap **Done** (the check mark at the top right).

<div class="shots">
<figure><img src="photos-edit.jpg" alt="iPhone Photos app with the Edit button marked 1 in red" width="600" height="623" loading="lazy"><figcaption>1. Edit</figcaption></figure>
<figure><img src="photos-speed.jpg" alt="iPhone Photos edit screen with the Playback Speed button at the top right marked 2 in red" width="600" height="623" loading="lazy"><figcaption>2. Playback Speed</figcaption></figure>
</div>
<div class="shots">
<figure><img src="photos-half.jpg" alt="Playback Speed menu in iPhone Photos with 50%, 30 fps marked 3 in red" width="600" height="623" loading="lazy"><figcaption>3. Pick 50%</figcaption></figure>
<figure><img src="photos-range.jpg" alt="iPhone Photos video strip with the slow part between two tall marks, marked 4 in red" width="600" height="609" loading="lazy"><figcaption>4. Drag the marks to choose the slow part</figcaption></figure>
</div>
<div class="shots one">
<figure><img src="photos-done.jpg" alt="iPhone Photos edit screen with the Done check mark marked 5 in red" width="600" height="623" loading="lazy"><figcaption>5. Done</figcaption></figure>
</div>

At first only the middle of the video is slow, so check step 4 even if you want all of it. With the marks dragged almost to the ends, our 12-second test video became 23 seconds long.

## Why is there no Playback Speed button?

It depends on how many frames per second (fps) the video was shot at. We opened four videos in Photos on iOS 27 and got these choices:

| Video shot at | Speeds you can pick in Photos |
|---|---|
| 30 fps | No button |
| 60 fps | 50% |
| 120 fps | 50%, 25%, 20% |
| 240 fps | 50%, 25%, 20%, 12%, 10% |

A slowed video needs extra frames to stay smooth. A 60 fps video at half speed still shows 30 new frames every second. A 30 fps video has none to spare, so Photos leaves the button out.

<div class="shots one">
<figure><img src="photos-no-speed.jpg" alt="iPhone Photos edit screen for a 30 fps video, with the empty spot where the Playback Speed button would be marked in red" width="600" height="623" loading="lazy"><figcaption>A 30 fps video: the speed button is missing</figcaption></figure>
</div>

## How to slow down a 30 fps video

Use a video editor. iMovie, Apple's free editor, can do it: tap the clip, tap **Speed** and drag the slider to the left.

We make [JoinEdit](/apps/joinedit/), which does the same with a button for half speed. Open your video in it, then:

1. Tap the clip in the timeline. Its tools appear at the bottom.
2. Tap **Speed**.
3. Pick **0.5×**. The line under the slider shows the new length, for example 00:12.00 → 00:24.01.
4. Tap outside the panel to close it, then tap **Export** (the round button at the top right). The slow video is saved to Photos as a new copy.

<div class="shots">
<figure><img src="joinedit-clip.jpg" alt="JoinEdit timeline with the video clip marked 1 in red" width="600" height="623" loading="lazy"><figcaption>1. Tap the clip</figcaption></figure>
<figure><img src="joinedit-speed.jpg" alt="JoinEdit clip tools with the Speed button marked 2 in red" width="600" height="623" loading="lazy"><figcaption>2. Speed</figcaption></figure>
</div>
<div class="shots">
<figure><img src="joinedit-half.jpg" alt="JoinEdit Speed panel with 0.5x marked 3 in red, and the length going from 00:12.00 to 00:24.01" width="600" height="623" loading="lazy"><figcaption>3. Pick 0.5×</figcaption></figure>
<figure><img src="joinedit-export.jpg" alt="JoinEdit editor with the Export button at the top right marked 4 in red" width="600" height="623" loading="lazy"><figcaption>4. Export</figcaption></figure>
</div>

**It won't be as smooth as real slow motion.** We checked the exported file, and each frame of the 30 fps video is simply shown twice. A slow walk is fine that way, but fast movement can look choppy. JoinEdit does not invent the missing frames, and 0.5× is its slowest speed.

## How to slow down part of a video

In Photos, that is step 4 above: drag the two marks around the part you want.

In JoinEdit, split the video first:

1. Move the timeline until the white line is where the slow part should start, and tap **Split**.
2. Move to where it should end and tap **Split** again. If nothing happens, tap the clip under the white line first.
3. Tap the piece in between, tap **Speed** and pick **0.5×**. The other pieces keep their normal speed.

<div class="shots one">
<figure><img src="joinedit-part.jpg" alt="JoinEdit timeline with only the middle piece slowed to 0.5x, marked in red" width="600" height="623" loading="lazy"><figcaption>The middle piece has a small 0.5× tag</figcaption></figure>
</div>

## What happens to the sound in an editor?

JoinEdit keeps voices at their normal pitch, so people talk slowly but don't sound deeper. iMovie does the same unless you turn on **Speed changes pitch** in the project settings. Slowed background noise can still sound odd. If it does, [take the sound off the video](/blog/take-sound-off-video-iphone/) or put music over it.

## How to change a slow-motion video back to normal speed

Open it in Photos, tap **Edit**, tap **Playback Speed**, pick **100%** and tap **Done**. This works for videos shot in Slo-mo mode and for videos you slowed down in Photos. The original frames are all still there, so you can slow it down again later.

## For next time: record at a higher frame rate

If you know you will want slow motion, pick **Slo-mo** in the Camera app before you record. For ordinary videos, go to **Settings > Camera > Record Video** and choose a 60 fps option. The files are larger, but Photos can then play any part at half speed and keep it smooth.

## Is it free?

Photos and iMovie are free. In JoinEdit, changing the speed is free too, with no ads and no watermark. Free saves videos up to 1 minute long and keeps one project. The limit counts the length after slowing down, so a 40-second video at 0.5× comes out at 1:20 and goes over it. A longer result asks whether to export the first minute only or get JoinEdit Plus, a yearly plan or a one-time lifetime purchase. If you only need a short moment, trim the video first.

JoinEdit is also on Android, with the same **Speed** button and **0.5×**. To go the other way, see [how to speed up a video on iPhone](/blog/speed-up-video-iphone/).
