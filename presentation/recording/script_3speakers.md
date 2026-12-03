# CS6140 video: reading script for three speakers

The video is 5:00 and every sentence has a fixed slot. On the silent video the full sentence appears in the caption band at the start of its slot, the speaker's name shows under the circle on the right, and the clock in the bottom-right counts up to 5:00.

How to read this file: scenes are numbered from 0 (the cover). Times are minutes:seconds.tenths, so 0:00.5 means half a second in. The Seconds column is the slot for one line: it starts when that line's caption appears and ends just before the next caption.

## How to practice

1. Play `video_silent.mp4` and read your lines aloud when your name is under the circle. Start each line when its caption appears and finish before the next caption.
2. Some lines have **tight** next to their seconds: they run faster than 175 words per minute. Read them briskly and do not pause inside them. Rui's scene 4 has the most tight lines in a row, so rehearse it most.
3. Every line has its own slot. The time that matters is the next caption, not the end of the scene.

## How to record (each person records alone)

Your clip is cropped into the circle on the right and shown whenever your name is under it. The clap at 4:57 is the only way to line your clip up with the video, so do not skip it.

1. Set up the camera, light and seat as in `README.md` and `framing.png` in this folder: camera at eye level, face centered, quiet room.
2. Check that the microphone is on and recording your voice. Wear headphones (the video is silent, but this keeps other sounds out).
3. Play `video_silent.mp4` in a window at the top-center of your screen, right under the camera, or on a second device placed just under the camera.
4. Start the webcam recording first (Photo Booth, the Windows Camera app or QuickTime, landscape, 1080p if you can). Then play the video from 0:00.
5. Record the whole 5:00 in one take. Do not pause, stop or skip the video, and do not stop the recording between your lines.
6. Look at the camera when you speak. Between your lines, stay in frame, quiet and still: no talking, coughing or checking your phone.
7. **When the clock reads 4:57, clap once, loudly, with your hands in front of your face and near the mic.** Nobody speaks then.
8. Stop the recording after the clock reaches 5:00. Do not trim or edit the file.
9. Name the file as in "File names" in `README.md` (for example `cs6140_2_yanglin_take1.mp4`) and send it to Nguyen (Drive link or chat). Do not commit your recording to the repo.

## Who reads what

| Speaker | Lines | Words | Total slot time | Average pace |
|---|---:|---:|---:|---:|
| Nguyen Ha | 18 | 250 | 99 s | 152 wpm |
| Yanglin Hu | 16 | 228 | 100 s | 137 wpm |
| Rui Song | 16 | 227 | 81 s | 168 wpm |

Order: Nguyen (0) → Yanglin (2) → Rui (4) → Nguyen (5) → Rui (7) → Yanglin (8) → Nguyen (10) → Rui (11) → Yanglin (12) → Nguyen (12) → Yanglin (12) → Rui (14) (scene numbers in brackets).

## Scene 0: Cover (0:00.0 - 0:08.5)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 0:00.5 | Nguyen | Our project reads Amazon clothing listings to predict the material, the star rating, and how buyers feel about the fabric. | 7.5 |

## Scene 1: Intro: why it matters (0:08.5 - 0:34.1)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 0:08.5 | Nguyen | Try filtering Amazon for a wool-free sweater. | 2.9 |
| 0:11.6 | Nguyen | No reliable filter exists, because material hides in free text like "90% polyester, 10% spandex", and only 36.4 percent of our listings state it. | 11.7 |
| 0:23.5 | Nguyen | So we ask three questions. | 1.9 |
| 0:25.6 | Nguyen | Can listing text reveal the material? | 2.5 |
| 0:28.2 | Nguyen | Can listing fields predict star ratings? | 2.6 |
| 0:31.0 | Nguyen | And are star ratings even the right target? | 2.7 **tight** |

## Scene 2: Data analysis: ratings, counts, price (0:34.1 - 0:55.0)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 0:34.1 | Yanglin | Our sample is 249,762 listings. | 5.1 |
| 0:39.4 | Yanglin | Ratings crowd the top, the J-shape typical of online reviews, so a 4.08 mean says little. | 6.5 |
| 0:46.2 | Yanglin | Prices are missing for four in five listings, and not at random: unpriced products rate slightly lower, so we keep a has-price flag. | 8.4 |

## Scene 3: Data analysis: labels and classes (0:55.0 - 1:12.1)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 0:55.0 | Yanglin | Labels are the next problem. | 2.0 |
| 0:57.2 | Yanglin | Coverage swings from 18 percent in the unknown department to 55 percent for baby boys. | 6.3 |
| 1:03.6 | Yanglin | Cotton and polyester dominate, so guessing them would look good; we score macro-F1, which weighs every material equally. | 7.9 |

## Scene 4: Data processing: labels, leakage, split (1:12.1 - 1:37.6)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 1:12.1 | Rui | Picture a sweater listing that says 90 percent wool, 10 percent acrylic. | 4.8 |
| 1:17.0 | Rui | We label it by the biggest share: wool. | 2.7 **tight** |
| 1:19.9 | Rui | The trap: any trace of that text left in the input lets the model read the answer key. | 5.7 **tight** |
| 1:25.7 | Rui | Our first cleaning missed a stray percent sign in about one listing in seven, scores jumped, so now we blank the whole clause. | 7.5 **tight** |
| 1:33.3 | Rui | Hashing the ID keeps a product out of both train and test. | 3.7 **tight** |

## Scene 5: Data processing: Task B filter (1:37.6 - 1:58.0)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 1:37.6 | Nguyen | Task B needs one more filter. | 2.1 |
| 1:39.9 | Nguyen | Products with fewer than five ratings, 30.7 percent of the sample, have noisy averages: standard deviation 1.10 at five or fewer ratings, versus 0.34 at fifty or more. | 13.5 |
| 1:53.6 | Nguyen | So we drop them and weight the rest by the log of their rating count. | 3.9 **tight** |

## Scene 6: Data processing: Task C, answering the feedback (1:58.0 - 2:23.2)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 1:58.0 | Nguyen | Our instructor warned that a star rating bundles everything about a purchase. | 4.7 |
| 2:02.8 | Nguyen | A review saying it arrived late and runs big says nothing about fabric, while "itchy and scratchy" does. | 6.5 |
| 2:09.5 | Nguyen | So we keep sentences that mention the material, score them with a small word list that flips after "not", and take each product's share of positive ones. | 9.2 **tight** |
| 2:18.8 | Nguyen | The two measures agree only weakly, supporting the instructor. | 3.8 |

## Scene 7: Related work (2:23.2 - 2:46.0)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 2:23.2 | Rui | OpenTag and MAVE solve an easier problem: the answer is written in the listing, so the job is to point at it. | 7.4 **tight** |
| 2:30.7 | Rui | We use that answer only to make free labels, then delete it, leaving hints like the product type: a harder task. | 7.0 **tight** |
| 2:37.9 | Rui | And one published comparison found pretrained models did not significantly beat a linear baseline, so we test that. | 7.4 |

## Scene 8: Methods with pros and cons (2:46.0 - 3:11.0)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 2:46.0 | Yanglin | Logistic regression gives probabilities but is the weakest. | 3.8 |
| 2:49.9 | Yanglin | TF-IDF suits short, formulaic listings, where words like leather or denim give the material away, and the SVM focuses on borderline cases. | 10.2 |
| 3:00.3 | Yanglin | DistilBERT adds context, at the price of a GPU. | 3.5 |
| 3:03.9 | Yanglin | For ratings, shallow boosted trees avoid chasing noisy averages, which a full-depth forest may chase. | 6.6 |

## Scene 9: Results: Task A (3:11.0 - 3:30.6)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 3:11.0 | Yanglin | DistilBERT wins, the SVM follows, and the paired interval of the gap excludes zero, so it is not luck. | 6.9 |
| 3:18.0 | Yanglin | The biggest gains are on rare classes: spandex plus 0.137, metal plus 0.297, though metal has just 27 test listings, so that gain is shaky. | 11.9 |

## Scene 10: Results: Tasks B and C (3:30.6 - 3:48.3)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 3:30.6 | Nguyen | XGBoost beats the mean on star ratings, and the paired interval says the gain is real. | 5.6 |
| 3:36.3 | Nguyen | For fabric sentiment it does not, since that interval includes zero. | 4.3 |
| 3:40.8 | Nguyen | So listing details carry something about overall satisfaction, but little about fabric sentiment, in our test. | 6.9 |

## Scene 11: Demo (3:48.3 - 4:14.8)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 3:48.3 | Rui | Here is the working app. | 1.8 |
| 3:50.2 | Rui | Paste any listing, like this real maxi skirt from the test set, and click Predict material. | 5.8 |
| 3:56.2 | Rui | The app strips the composition line first, so it guesses from words alone. | 4.5 |
| 4:00.9 | Rui | It ranks three candidates: rayon at 91 percent, polyester 7, cotton 1. | 5.8 |
| 4:06.8 | Rui | The listing's own line says rayon, so it got this one right. | 3.8 **tight** |
| 4:10.8 | Rui | Its probabilities are calibrated, not raw scores. | 3.5 |

## Scene 12: What we learned + AI disclosure (4:14.8 - 4:45.3)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 4:14.8 | Rui | Lesson one: leakage flatters you; stray percent signs let the model read part of the label, and scores fell once we cleaned harder. | 7.9 |
| 4:23.0 | Yanglin | Second, most DistilBERT misses are listings that never state the fiber, likely because cotton and polyester tees read alike. | 8.2 |
| 4:31.5 | Nguyen | Third, a star rating mixes shipping and fit, so listing fields did not predict fabric sentiment. | 6.3 |
| 4:38.0 | Yanglin | AI disclosure: Claude Code and Codex helped write code and text. | 6.7 |

## Scene 13: Try it yourself (4:45.3 - 4:51.5)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 4:45.3 | Yanglin | Want to try it? | 1.5 |
| 4:47.0 | Yanglin | Scan the code on screen to open the app and test your own listings. | 4.0 **tight** |

## Scene 14: Sources and thanks (4:51.5 - 5:00.0)

| Time | Speaker | Line | Seconds |
|---|---|---|---:|
| 4:52.3 | Rui | Thank you for your attention. | 1.9 |

## Nguyen Ha: your lines only

- **0:00.5** (scene 0, 7.5 s): Our project reads Amazon clothing listings to predict the material, the star rating, and how buyers feel about the fabric.
- **0:08.5** (scene 1, 2.9 s): Try filtering Amazon for a wool-free sweater.
- **0:11.6** (scene 1, 11.7 s): No reliable filter exists, because material hides in free text like "90% polyester, 10% spandex", and only 36.4 percent of our listings state it.
- **0:23.5** (scene 1, 1.9 s): So we ask three questions.
- **0:25.6** (scene 1, 2.5 s): Can listing text reveal the material?
- **0:28.2** (scene 1, 2.6 s): Can listing fields predict star ratings?
- **0:31.0** (scene 1, 2.7 s): And are star ratings even the right target?
- **1:37.6** (scene 5, 2.1 s): Task B needs one more filter.
- **1:39.9** (scene 5, 13.5 s): Products with fewer than five ratings, 30.7 percent of the sample, have noisy averages: standard deviation 1.10 at five or fewer ratings, versus 0.34 at fifty or more.
- **1:53.6** (scene 5, 3.9 s): So we drop them and weight the rest by the log of their rating count.
- **1:58.0** (scene 6, 4.7 s): Our instructor warned that a star rating bundles everything about a purchase.
- **2:02.8** (scene 6, 6.5 s): A review saying it arrived late and runs big says nothing about fabric, while "itchy and scratchy" does.
- **2:09.5** (scene 6, 9.2 s): So we keep sentences that mention the material, score them with a small word list that flips after "not", and take each product's share of positive ones.
- **2:18.8** (scene 6, 3.8 s): The two measures agree only weakly, supporting the instructor.
- **3:30.6** (scene 10, 5.6 s): XGBoost beats the mean on star ratings, and the paired interval says the gain is real.
- **3:36.3** (scene 10, 4.3 s): For fabric sentiment it does not, since that interval includes zero.
- **3:40.8** (scene 10, 6.9 s): So listing details carry something about overall satisfaction, but little about fabric sentiment, in our test.
- **4:31.5** (scene 12, 6.3 s): Third, a star rating mixes shipping and fit, so listing fields did not predict fabric sentiment.

## Yanglin Hu: your lines only

- **0:34.1** (scene 2, 5.1 s): Our sample is 249,762 listings.
- **0:39.4** (scene 2, 6.5 s): Ratings crowd the top, the J-shape typical of online reviews, so a 4.08 mean says little.
- **0:46.2** (scene 2, 8.4 s): Prices are missing for four in five listings, and not at random: unpriced products rate slightly lower, so we keep a has-price flag.
- **0:55.0** (scene 3, 2.0 s): Labels are the next problem.
- **0:57.2** (scene 3, 6.3 s): Coverage swings from 18 percent in the unknown department to 55 percent for baby boys.
- **1:03.6** (scene 3, 7.9 s): Cotton and polyester dominate, so guessing them would look good; we score macro-F1, which weighs every material equally.
- **2:46.0** (scene 8, 3.8 s): Logistic regression gives probabilities but is the weakest.
- **2:49.9** (scene 8, 10.2 s): TF-IDF suits short, formulaic listings, where words like leather or denim give the material away, and the SVM focuses on borderline cases.
- **3:00.3** (scene 8, 3.5 s): DistilBERT adds context, at the price of a GPU.
- **3:03.9** (scene 8, 6.6 s): For ratings, shallow boosted trees avoid chasing noisy averages, which a full-depth forest may chase.
- **3:11.0** (scene 9, 6.9 s): DistilBERT wins, the SVM follows, and the paired interval of the gap excludes zero, so it is not luck.
- **3:18.0** (scene 9, 11.9 s): The biggest gains are on rare classes: spandex plus 0.137, metal plus 0.297, though metal has just 27 test listings, so that gain is shaky.
- **4:23.0** (scene 12, 8.2 s): Second, most DistilBERT misses are listings that never state the fiber, likely because cotton and polyester tees read alike.
- **4:38.0** (scene 12, 6.7 s): AI disclosure: Claude Code and Codex helped write code and text.
- **4:45.3** (scene 13, 1.5 s): Want to try it?
- **4:47.0** (scene 13, 4.0 s): Scan the code on screen to open the app and test your own listings.

## Rui Song: your lines only

- **1:12.1** (scene 4, 4.8 s): Picture a sweater listing that says 90 percent wool, 10 percent acrylic.
- **1:17.0** (scene 4, 2.7 s): We label it by the biggest share: wool.
- **1:19.9** (scene 4, 5.7 s): The trap: any trace of that text left in the input lets the model read the answer key.
- **1:25.7** (scene 4, 7.5 s): Our first cleaning missed a stray percent sign in about one listing in seven, scores jumped, so now we blank the whole clause.
- **1:33.3** (scene 4, 3.7 s): Hashing the ID keeps a product out of both train and test.
- **2:23.2** (scene 7, 7.4 s): OpenTag and MAVE solve an easier problem: the answer is written in the listing, so the job is to point at it.
- **2:30.7** (scene 7, 7.0 s): We use that answer only to make free labels, then delete it, leaving hints like the product type: a harder task.
- **2:37.9** (scene 7, 7.4 s): And one published comparison found pretrained models did not significantly beat a linear baseline, so we test that.
- **3:48.3** (scene 11, 1.8 s): Here is the working app.
- **3:50.2** (scene 11, 5.8 s): Paste any listing, like this real maxi skirt from the test set, and click Predict material.
- **3:56.2** (scene 11, 4.5 s): The app strips the composition line first, so it guesses from words alone.
- **4:00.9** (scene 11, 5.8 s): It ranks three candidates: rayon at 91 percent, polyester 7, cotton 1.
- **4:06.8** (scene 11, 3.8 s): The listing's own line says rayon, so it got this one right.
- **4:10.8** (scene 11, 3.5 s): Its probabilities are calibrated, not raw scores.
- **4:14.8** (scene 12, 7.9 s): Lesson one: leakage flatters you; stray percent signs let the model read part of the label, and scores fell once we cleaned harder.
- **4:52.3** (scene 14, 1.9 s): Thank you for your attention.
