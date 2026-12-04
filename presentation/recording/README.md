# Recording kit for the presentation video

The course asks for a video where we can be seen. Each of us records our own webcam and voice separately while watching the silent video. Nguyen then places each clip in the circle on the right of the video, switching to whoever is speaking.

| File | What it is |
|---|---|
| [`video_silent.mp4`](video_silent.mp4) | The 5:00 video to watch while you record. It shows the sentence to read, the speaker's name under the circle, and a clock. |
| [`script_3speakers.md`](script_3speakers.md) | Who reads which line and when, a list of your own lines, and the step-by-step recording instructions. |
| [`framing.png`](framing.png) | Where your face should sit in the camera frame. |
| [`teleprompter.html`](teleprompter.html) | Optional teleprompter for Windows and Mac: shows your lines in time with the video, with a countdown before your turn. How to open and use it: [`TELEPROMPTER.txt`](TELEPROMPTER.txt). |

**Upload your clips to the team Drive folder:** https://drive.google.com/drive/folders/1rjWafH6ZXWVqkqgwRSKa4OeJRzjt7NgH?usp=sharing

Put them in the folder with your name (Nguyen: `John`, Yanglin: `Elliot`, Rui: `Snow`). File names and steps are below.

## Before you record: set up the camera

![Where to sit in the frame](framing.png)

**Only the circle is shown.** By default we crop the centered square of your frame and cut a circle from it, so anything near the left or right edge disappears. Nguyen can shift the crop a little if you sit slightly off-center, but a centered face works best.

- **Camera height:** at eye level. Raise a laptop on books or a box, so the camera is not looking up at you.
- **Distance:** about an arm's length (50 to 70 cm). Your head should take up about 40% of the frame height, as in the diagram.
- **Position:** sit in the middle of the frame, facing the camera straight on.
  - Your eyes should be about 40% down from the top of the frame.
  - Leave a hand's width of space above your head.
  - Your shoulders can run off the bottom edge.
- **Orientation:** if you use a phone, hold or prop it in landscape (sideways), not portrait.
- **Light:** face a window or a lamp so the light falls on your face.
  - Do not sit with a bright window behind you, because your face goes dark.
  - Turn off a colored ceiling light if it makes your skin look orange or green.
- **Background:** a plain wall or a tidy room. Nothing moving behind you.
- **Where to look:** put the video window right under the camera (top-center of your screen). Then reading the caption and looking at the camera are almost the same direction.
- **Sound:**
  - Use a quiet room, with fans, the TV and notifications off. Put your phone on silent.
  - Use headphones or earbuds. A wired headset mic is better than the laptop mic, if you have one.
- **Look:** wear a plain top in one color. Avoid thin stripes, which flicker on camera.

## Quick test (1 minute)

1. Record 10 seconds saying your name and the first line of your script. Name it `cs6140_test_<name>.mp4`; upload it to your Drive folder only if you want Nguyen to check your framing.
2. Play it back and check three things:
   - you can hear yourself clearly;
   - your face is centered, as in `framing.png`;
   - the picture is not too dark.
3. Fix whatever looks off, then do the real take.

## The real takes: one short clip per scene

You record **one clip for each scene you speak in**: Nguyen 6 clips, Yanglin 6, Rui 5. If you stumble, redo only that scene.

**Read naturally and clearly; do not rush.** Follow the captions, but small timing differences are fixed in editing. Nguyen lines up every clip, adjusts the pace slightly where needed, and re-times the slides to your voices if a scene runs long. Just try not to run far into the next speaker's caption.

The table "your clips" at the end of [`script_3speakers.md`](script_3speakers.md) gives three things for each clip:
- the exact file name;
- **Play from:** where to start the video;
- **Stop at:** when to stop recording.

For each clip:
1. Drag the video to **Play from** and pause it there.
2. Start your recording, then press play on the video.
3. **Say nothing until your first caption appears.** Then read your lines in that scene as their captions appear. Stay quiet while someone else's caption is up.
4. Stop recording at **Stop at**.

### Optional: the teleprompter, and one take for the whole video

Instead of reading the captions in `video_silent.mp4`, you can use the teleprompter. It plays the same video and shows your lines larger, in yellow, with a countdown before each of your turns. Its "Jump to scene" menu uses the same **Play from** times. The steps are in [`TELEPROMPTER.txt`](TELEPROMPTER.txt).

With the teleprompter you can also record the whole 5:00 in one take instead of one clip per scene: start at 0:00, do not stop until 5:00, and name the file `cs6140_full_<name>_take1.mp4` (for example `cs6140_full_rui_take1.mp4`).

### How your clip gets lined up (no clap needed)

Everyone presses record at a slightly different moment, so Nguyen has to work out which second of your clip matches which second of the video. The script already says when each of your lines starts. A small program finds where you start speaking in your clip and matches those moments to your lines' start times. A clip with several lines gives several matching points, so the result is precise.

**This only works if the first thing you say is your first line.** Before it, do not say "ok", count down, or talk to anyone. If you do, just record that clip again as the next take (`take2`).

### Worked example: Rui, scene 4

The script lists this clip as `cs6140_s04_rui_take1.mp4`, with **Play from 1:08** and **Stop at 1:39**.

1. Rui drags `video_silent.mp4` to 1:08 and pauses it.
2. Rui starts the webcam recording, then presses play on the video.
3. Rui stays silent until the first scene 4 caption appears at 1:12, then reads the five scene 4 lines as their captions appear.
4. When the clock in the bottom-right corner shows **1:39**, Rui stops recording.
5. Rui renames the file to `cs6140_s04_rui_take1.mp4` and uploads it to the `Snow` folder in the team Drive.

## File names

Every clip is named `cs6140_s<scene>_<name>_take<N>.<ext>`. The scene number has two digits, so the files sort in video order.

| Example | Meaning |
|---|---|
| `cs6140_s04_rui_take1.mp4` | Rui, scene 4, first try |
| `cs6140_s04_rui_take2.mp4` | Rui, scene 4, second try |
| `cs6140_s12_yanglin_take1.mov` | Yanglin, scene 12, first try, recorded as .mov |
| `cs6140_test_nguyen.mp4` | Nguyen's quick test clip |

- **Retakes:** if you record a scene again, raise the take number and never reuse an old name. The highest take is the one we use, unless you tell Nguyen otherwise.
- **Format:** lowercase, underscores, no spaces. Keep the extension your recorder gives (`.mp4` or `.mov`), and do not convert or trim the file.

### The full list: what the three Drive folders should hold at the end

17 files, one per scene per speaker. Scene 12 has three files, because all three of us speak in it and each records only their own part.

```
cs6140_s00_nguyen_take1.mp4
cs6140_s01_nguyen_take1.mp4
cs6140_s02_yanglin_take1.mp4
cs6140_s03_yanglin_take1.mp4
cs6140_s04_rui_take1.mp4
cs6140_s05_nguyen_take1.mp4
cs6140_s06_nguyen_take1.mp4
cs6140_s07_rui_take1.mp4
cs6140_s08_yanglin_take1.mp4
cs6140_s09_yanglin_take1.mp4
cs6140_s10_nguyen_take1.mp4
cs6140_s11_rui_take1.mp4
cs6140_s12_nguyen_take1.mp4
cs6140_s12_rui_take1.mp4
cs6140_s12_yanglin_take1.mp4
cs6140_s13_yanglin_take1.mp4
cs6140_s14_rui_take1.mp4
```

**A retake adds a file; it does not replace one.** If Rui redoes scene 4, the folder holds both files, and the higher take is used:

```
cs6140_s04_rui_take1.mp4   (first try, kept)
cs6140_s04_rui_take2.mp4   (second try, this one is used)
```

**Recorders that save .mov** (iPhone, QuickTime) keep that ending: `cs6140_s04_rui_take1.mov`. Change only the name part.

## Where to upload

Upload every clip to the team Drive folder: **https://drive.google.com/drive/folders/1rjWafH6ZXWVqkqgwRSKa4OeJRzjt7NgH?usp=sharing**

- It already holds one folder per person. Put your clips in your own: Nguyen in `John`, Yanglin in `Elliot`, Rui in `Snow`.
- Do not make more subfolders; the file names already sort by scene.
- Do not commit recordings to this repo.
- Post in the group chat when your clips are up.
