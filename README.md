<a href="https://marcben.vercel.app"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/hero-m.webp"><source media="(max-width: 640px)" srcset="./assets/hero-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/hero-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/hero.webp"><source srcset="./assets/hero.avif" type="image/avif"><img src="./assets/hero.webp" alt="Marcben James Samuel, a small 3D figure in a black suit, stands on a turntable among four machines, one for each of his main projects. The lights go down until only he is lit, then come back up." width="100%" align="top"></picture></a>

I'm Marcben, an AI and data science undergrad in Chennai, graduating in 2028. I build vision models that find what is wrong with things: defects in steel, rot in onions, hard drives about to fail. Then I measure what those models cost to run.

I check the data split before I trust a number. In one public onion dataset that meant finding 584 near-duplicate photos sitting on both sides of train and test.

**[Walk through the 3D portfolio](https://marcben.vercel.app)** or find me on [LinkedIn](https://www.linkedin.com/in/marcben-james-samuel-117405385).

<br>

<a href="https://github.com/DaganGera/SPOT-TAP"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/spottap-m.webp"><source media="(max-width: 640px)" srcset="./assets/spottap-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/spottap-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/spottap.webp"><source srcset="./assets/spottap.avif" type="image/avif"><img src="./assets/spottap.webp" alt="SPOT-TAP. A hoop slides along a strip of steel and boxes scratches, an inclusion and pitting. 11.2 points over its training-free counterpart." width="100%" align="top"></picture></a>

[**SPOT-TAP**](https://github.com/DaganGera/SPOT-TAP) names the type of a defect after seeing a few boxed examples. CLIP and DINOv2 stay frozen, and a 9K-parameter patch head learns the rest in seconds. I'm joint first author; the paper is under review, and the code follows once it is accepted.

<br>

<a href="https://github.com/DaganGera/Emergent-Attention"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/emergent-m.webp"><source media="(max-width: 640px)" srcset="./assets/emergent-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/emergent-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/emergent.webp"><source srcset="./assets/emergent.avif" type="image/avif"><img src="./assets/emergent.webp" alt="Emergent attention. A coral pattern grows over a ball from a few cells, under a magnifying glass. 81.91% on CIFAR-100 with a quarter of the parameters Swin-Tiny needs." width="50%" align="top"></picture></a><a href="https://github.com/DaganGera/onion_research"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/prga-m.webp"><source media="(max-width: 640px)" srcset="./assets/prga-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/prga-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/prga.webp"><source srcset="./assets/prga.avif" type="image/avif"><img src="./assets/prga.webp" alt="PRGA. A halved onion opens in layers, and its regions are linked to small photos. 0.890 macro-F1 from four photos of each kind of onion." width="50%" align="top"></picture></a>

[**Emergent attention**](https://github.com/DaganGera/Emergent-Attention) swaps the first six attention blocks of a vision transformer for one small rule that sees only its neighbours, applied again and again until global structure appears.

[**PRGA**](https://github.com/DaganGera/onion_research) learns a new inspection task from a handful of photos by linking regions of each photo to written descriptions of the classes. No scene appears in both training and test.

<br>

<a href="https://marcbenjames007--rollcall.us-east.modal.run"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/rollcall.webp"><source srcset="./assets/rollcall.avif" type="image/avif"><img src="./assets/rollcall.webp" alt="Roll Call. The Nilgiri hills at dawn, with the calls of four birds moving across them, under the question: who is really missing?" width="100%" align="top"></picture></a>

[**Roll Call**](https://github.com/DaganGera/rollcall) listens to forest recordings and looks at camera-trap photos, then works out which species have really gone and which only have a dead microphone. **[Play the live demo](https://marcbenjames007--rollcall.us-east.modal.run)**; it sleeps when nobody is there, so give it a few seconds.

<br>

<a href="https://github.com/DaganGera/Sys-Health"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/syshealth-m.webp"><source media="(max-width: 640px)" srcset="./assets/syshealth-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/syshealth-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/syshealth.webp"><source srcset="./assets/syshealth.avif" type="image/avif"><img src="./assets/syshealth.webp" alt="SysHealth+. Five hard drive platters pulled apart in the air, with one glowing as it wears out. Winner of Cyber Guardians 26, a national hackathon." width="100%" align="top"></picture></a>

[**SysHealth+**](https://github.com/DaganGera/Sys-Health) predicts drive failure from about 10 GB of telemetry in which fewer than one row in a hundred is a failure, and runs as a live monitor that learns what is normal for your machine.

<br>

## What a model costs to run

<a href="https://github.com/DaganGera/nca"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/triton.webp"><source srcset="./assets/triton.avif" type="image/avif"><img src="./assets/triton.webp" alt="Fewer trips to memory. A field of 1,089 squares, one for every 10 KB moved, empties to 81: from 10.89 MB per image to 0.81 MB." width="50%" align="top"></picture></a><a href="https://github.com/DaganGera/tokenizer-tax"><picture><img src="./assets/tokenizer.webp" alt="The tokenizer tax. Energy to decode the same sentence, against English: Hindi 2.05 times, Tamil 2.58, Punjabi 3.90, Odia 3.92." width="50%" align="top"></picture></a>

[**Kernel fusion**](https://github.com/DaganGera/nca): I fused a cellular automaton block into one Triton kernel. On an RTX 4060 the whole model went from 1,589 to 2,201 images a second with the same accuracy. Each square above is 10 KB.

[**The tokenizer tax**](https://github.com/DaganGera/tokenizer-tax): ten Indian languages, measured in joules on a T4 with Qwen3.5-4B. The energy per token barely moves, so a language pays for however many pieces the tokenizer cuts it into.

<br>

## More work

<a href="https://github.com/DaganGera/PhishGuard"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/phishguard.webp"><source srcset="./assets/phishguard.avif" type="image/avif"><img src="./assets/phishguard.webp" alt="PhishGuard: an envelope on a fish hook" width="33.33%" align="top"></picture></a><a href="https://github.com/DaganGera/Patient-Case-Taking"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/medikiosk.webp"><source srcset="./assets/medikiosk.avif" type="image/avif"><img src="./assets/medikiosk.webp" alt="MediKiosk: a stethoscope" width="33.33%" align="top"></picture></a><a href="https://github.com/DaganGera/shoal"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/shoal.webp"><source srcset="./assets/shoal.avif" type="image/avif"><img src="./assets/shoal.webp" alt="SHOAL: a school of fish with one being tracked" width="33.33%" align="top"></picture></a><a href="https://github.com/DaganGera/TossConf"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/kalaisol.webp"><source srcset="./assets/kalaisol.avif" type="image/avif"><img src="./assets/kalaisol.webp" alt="KalaiSol: a red dictionary with a Tamil letter on it" width="33.33%" align="top"></picture></a><a href="https://github.com/DaganGera/GestureNet"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/gesturecanvas.webp"><source srcset="./assets/gesturecanvas.avif" type="image/avif"><img src="./assets/gesturecanvas.webp" alt="GestureCanvas: a stroke of rainbow paint in the air" width="33.33%" align="top"></picture></a><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/safelobby.webp"><source srcset="./assets/safelobby.avif" type="image/avif"><img src="./assets/safelobby.webp" alt="SafeLobby: a calm speech bubble in front of an angry one" width="33.33%" align="top"></picture>

- [PhishGuard](https://github.com/DaganGera/PhishGuard) scores links, emails, QR codes and calls for phishing.
- [MediKiosk](https://github.com/DaganGera/Patient-Case-Taking) takes a clinical history in 22 Indian languages with no internet.
- [SHOAL](https://github.com/DaganGera/shoal) turns underwater video into fish counts a marine scientist can use.
- [KalaiSol](https://github.com/DaganGera/TossConf) is a Tamil technical dictionary and writing assistant.
- [GestureCanvas](https://github.com/DaganGera/GestureNet) lets you draw in the air with your hand.
- SafeLobby, a toxicity classifier for in-game chat, is still being built.

<br>

## Skills for coding agents

They work in Claude Code, or any agent that reads `SKILL.md` files.

```sh
git clone https://github.com/DaganGera/humanize ~/.claude/skills/humanize
```

- [**humanize**](https://github.com/DaganGera/humanize) rewrites prose so it reads like its author wrote it, and checks the result against measured baselines of human writing.
- [**eta**](https://github.com/DaganGera/eta) makes an agent give time estimates you can plan around, corrected against its own past runs.
- [**fable-mode**](https://github.com/DaganGera/fable-mode) gives an agent working habits: verify facts, find the real cause, finish the job, report plainly.

<br>

## The year on record

<picture><source media="(max-width: 640px)" srcset="./assets/record-m.svg"><img src="./assets/record.svg" alt="The last year on GitHub drawn as a vinyl record. Each day is a mark round the disc, longer when more was done, and the needle rests on today." width="100%"></picture>

<!-- stats:start -->
I joined GitHub in December 2024 and have made 31 public repositories since, with 52 stars between them. The latest work is in [portfolio](https://github.com/DaganGera/portfolio), [rollcall](https://github.com/DaganGera/rollcall) and [eta](https://github.com/DaganGera/eta).

<sub>Redrawn every morning. Commits to this page are not counted.</sub>
<!-- stats:end -->

<br>

<a href="https://marcben.vercel.app/#contact"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./assets/hello-m.webp"><source media="(max-width: 640px)" srcset="./assets/hello-m.avif" type="image/avif"><source media="(max-width: 640px)" srcset="./assets/hello-m.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/hello.webp"><source srcset="./assets/hello.avif" type="image/avif"><img src="./assets/hello.webp" alt="Say hello. Marcben waves from the turntable." width="100%" align="top"></picture></a>
