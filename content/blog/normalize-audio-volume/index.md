---
title: "How to Normalize Audio Volume on iPhone and Android"
description: "Even out the volume between a loud and a quiet recording on your phone: put them in JoinSound, turn on Match loudness, and save. Free, no upload, no clipping."
date: 2026-11-29
app: joinsound
---

To normalize audio volume on a phone, put the recordings in an app that measures each one and brings them to the same level. In JoinSound, that is one switch: **Match loudness**. It is free on iPhone and Android, and it raises the quiet recording without letting the loud one clip.

## What does normalizing audio do?

It changes the volume of a whole recording so it sits at a target level. Nothing else changes: the voice, the pauses and the length stay the same.

The usual reason to do it is two recordings that don't match. One person was close to the phone, the other was across the room. Played back to back, you turn the volume up for the second part and then get blasted when the first one comes back.

JoinSound measures how loud each part is on average, and how high its loudest peak goes. Then it sets every part to the same average level, as loud as it can be without any peak going over the top. In practice:

- The quiet part is raised, by up to 18 dB. More than that would turn the room noise up as much as the voice.
- The loud part can come down a little, so both meet in the middle instead of the quiet one being stretched past its limit.
- A part that is silent from start to end is left alone, so there is nothing to turn up but hiss.

## How to even out audio levels between two recordings

1. Open JoinSound and tap **Choose Audio Files**. Pick both recordings from Files, or share them to JoinSound.
2. Look at the waveforms in the list. A recording that is much quieter shows up almost flat.
3. Turn on **Match loudness**. The line above the save button changes to **Re-encodes**, because the sound itself is being rewritten. Tap **Preview Result** to hear it first.
4. Tap **Merge into one**, then share or save the file.

<div class="shots">
<figure><img src="joinsound-choose.jpg" alt="JoinSound start screen with Choose Audio Files marked 1 in red" width="434" height="1000" loading="lazy"><figcaption>1. Choose Audio Files</figcaption></figure>
<figure><img src="joinsound-quiet-file.jpg" alt="JoinSound list with Meeting Part 1 showing a tall waveform and Meeting Part 2 showing an almost flat line, marked 2 in red" width="600" height="323" loading="lazy"><figcaption>2. The quiet recording looks almost flat</figcaption></figure>
</div>
<div class="shots">
<figure><img src="joinsound-match-loudness.jpg" alt="JoinSound save bar with the Match loudness switch, still off, marked 3 in red. Below it the text says No re-encoding, original quality" width="600" height="473" loading="lazy"><figcaption>3. Turn on Match loudness</figcaption></figure>
<figure><img src="joinsound-merge.jpg" alt="Match loudness is now on, the text above the button says Re-encodes, and the purple Merge into one button is marked 4 in red" width="600" height="473" loading="lazy"><figcaption>4. Tap Merge into one</figcaption></figure>
</div>

Here is what that did to the two recordings in the screens above. Part 2 was 22 dB quieter than Part 1. In the saved file, both parts average within 0.1 dB of each other.

<div class="shots">
<figure><img src="before-after-waveform.jpg" alt="Two waveforms. Before: the first half is tall and the second half is a thin line, 22 dB quieter. After Match loudness: both halves have the same height" width="1000" height="400" loading="lazy"><figcaption>Before and after Match loudness</figcaption></figure>
</div>

If the parts also have long pauses, you can [shorten the silences](/blog/remove-silence-from-audio/) before you save. Match loudness measures only the sound that is kept.

## How to make one recording louder

JoinSound doesn't do this for a single file on its own. The switch appears once there are two or more parts, because its job is to match them to each other.

There is one case where that still helps: a single recording that gets quieter halfway, for example when the speaker turned away from the phone. Tap **Trim** (the scissors), split the recording into two parts where the volume drops, and Match loudness evens out the two halves.

To simply make a whole file louder, a computer is the easier route: Audacity's **Normalize** and **Loudness Normalization** effects do it for free. Online tools work too, but the recording is uploaded to someone else's server, so skip them for private calls.

## Is it free?

Yes. Match loudness is free, with no ads and no sign-in.

| | Free | JoinSound Plus |
|---|---|---|
| Match loudness | ✓ | ✓ |
| Recordings in one file | 2 | 3 or more |
| Parts per recording | 2 | 3 or more |
| Shorten silences in one tap | | ✓ |
| Save as | M4A | M4A, MP3, WAV |

On iPhone, Plus is a weekly or yearly plan, or a one-time lifetime purchase.

## Does normalizing audio affect quality?

Barely. Without Match loudness, M4A files can be joined as they are, and the screen says **No re-encoding · original quality**. With it on, the sound has to be rewritten, so the file is encoded once more. For speech you won't hear the difference. Your original recordings are not changed: JoinSound saves a new file, and nothing is uploaded.

For two voice memos from the same meeting, see [how to merge voice memos on iPhone](/blog/merge-voice-memos-iphone/). If you are joining music and voice, [this guide to combining audio files](/blog/combine-audio-files-iphone-back-to-back-or-layered/) covers when to put them back to back and when to layer them.
