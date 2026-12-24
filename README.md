<img src="./assets/header.svg" alt="Marcben James Samuel. Computer vision and ML systems. DaganGera, Chennai, India." width="100%">

[`portfolio`](https://github.com/DaganGera/portfolio) / [`linkedin`](https://www.linkedin.com/in/marcben-james-samuel-117405385) / [`research`](#research) / [`agent skills`](#agent-skills)

<img align="right" width="220" src="./assets/dish.svg" alt="A culture dish where cell colonies grow from local rules">

I'm Marcben, an AI and data science undergrad at St. Joseph's College of Engineering in Chennai, graduating in 2028.

Most of my work is about teaching vision models a new inspection task from a handful of photos: defects on steel, mites on honeybees, rot in onions. The other half is measuring what those models cost to run, in images per second and in joules.

I check the data split before I trust a number. On the public onion dataset that meant finding 584 near-duplicate photos sitting on both sides of train and test.

<br clear="right">

```text
studying    B.Tech, AI & data science, St. Joseph's College of Engineering, 2028
in review   SPOT-TAP, box-supervised few-shot defect classification
building    SafeLobby, a toxicity classifier for in-game chat
sharing     skills for coding agents: humanize, eta, fable-mode
```

## Research

<a href="https://github.com/DaganGera/nca"><img src="./assets/triton.svg" alt="Triton kernel fusion: DRAM traffic per image fell from 10.89 MB to 0.81 MB; throughput rose from 1,589 to 2,201 images per second" width="100%"></a>

I fused a neural cellular automaton update into one Triton kernel. On an RTX 4060 the hybrid vision model went from 1,589 to 2,201 images per second with the same CIFAR-100 accuracy, because the fused block reads and writes DRAM far less. [Code and benchmarks](https://github.com/DaganGera/nca) · [roofline plot](https://github.com/DaganGera/nca/blob/main/results/fig1_roofline.png)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/DaganGera/onion_research"><img src="./assets/tile-prga.svg" alt="PRGA links regions of an onion photo to four class descriptions; 0.890 macro-F1 at four photos per class" width="100%"></a>
<p><a href="https://github.com/DaganGera/onion_research"><b>PRGA</b></a>. A 1.1M-parameter graph adapter that links regions of a photo to written descriptions of each class. I co-developed it and rebuilt the evaluation so no scene appears in both train and test.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/DaganGera/SPOT-TAP"><img src="./assets/tile-spot-tap.svg" alt="SPOT-TAP scans a steel strip and boxes scratches, an inclusion and pitting" width="100%"></a>
<p><a href="https://github.com/DaganGera/SPOT-TAP"><b>SPOT-TAP</b></a>. Names a defect type after a few boxed examples, using a 9K-parameter patch head on frozen CLIP and DINOv2. Joint first author, under review.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/DaganGera/Emergent-Attention"><img src="./assets/tile-emergent-attention.svg" alt="Emergent Attention: 81.91% on CIFAR-100 with 6.46M parameters, against Swin-Tiny's 81.56% with 27.60M" width="100%"></a>
<p><a href="https://github.com/DaganGera/Emergent-Attention"><b>Emergent Attention</b></a>. The first six attention blocks of a ViT swapped for a cellular automaton that only sees its neighbours. It matches Swin-Tiny with under a quarter of the parameters.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/DaganGera/tokenizer-tax"><img src="./assets/tile-tokenizer-tax.svg" alt="The tokenizer tax: energy per sentence relative to English, up to 3.92x for Odia" width="100%"></a>
<p><a href="https://github.com/DaganGera/tokenizer-tax"><b>The tokenizer tax</b></a>. Energy per sentence across ten Indian languages on a T4. Joules per token barely move, so the bill follows the token count.</p>
</td>
</tr>
</table>

## Agent skills

Skills for Claude Code, or any agent that reads `SKILL.md` files. Each one installs with a clone:

```sh
git clone https://github.com/DaganGera/humanize ~/.claude/skills/humanize
```

- [**humanize**](https://github.com/DaganGera/humanize) rewrites prose so it reads like its author wrote it, and checks the result against measured baselines of human writing.
- [**eta**](https://github.com/DaganGera/eta) makes an agent give time estimates you can plan around, corrected against its own past runs.
- [**fable-mode**](https://github.com/DaganGera/fable-mode) gives an agent working habits: verify facts, find the real cause, finish the job, report plainly.

## Elsewhere

- [MediKiosk](https://github.com/DaganGera/Patient-Case-Taking), an offline clinical-history kiosk that speaks 22 Indian languages.
- [SysHealth+](https://github.com/DaganGera/Sys-Health), drive-failure prediction from SMART telemetry, which won a national hackathon.
- [SHOAL](https://github.com/DaganGera/shoal), fish detection and tracking that turns underwater video into abundance figures.
- [PhishGuard](https://github.com/DaganGera/PhishGuard), phishing scores for URLs, emails, QR codes and calls.

## Activity

<!-- stats:start -->
I joined GitHub in December 2024. Since then I have made 32 public repositories with 52 stars between them, and 490 contributions in the last year.

| Recently worked on | | Recently started | |
| :--- | ---: | :--- | ---: |
| [portfolio](https://github.com/DaganGera/portfolio) | 24 Dec 2026 | [tokenizer-tax](https://github.com/DaganGera/tokenizer-tax) | 18 Nov 2026 |
| [rollcall](https://github.com/DaganGera/rollcall) | 24 Dec 2026 | [nca](https://github.com/DaganGera/nca) | 18 Nov 2026 |
| [eta](https://github.com/DaganGera/eta) | 25 Nov 2026 | [SPOT-TAP](https://github.com/DaganGera/SPOT-TAP) | 20 Oct 2026 |
| [humanize](https://github.com/DaganGera/humanize) | 25 Nov 2026 | [onion_research](https://github.com/DaganGera/onion_research) | 4 Oct 2026 |
| [fable-mode](https://github.com/DaganGera/fable-mode) | 25 Nov 2026 | [siroi-landing](https://github.com/DaganGera/siroi-landing) | 22 Sep 2026 |

<sub>Updated daily by a workflow in this repository.</sub>
<!-- stats:end -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-light.svg">
  <img src="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-light.svg" alt="A snake eating the contribution graph" width="100%">
</picture>

<img src="./assets/strip.svg" alt="" width="100%">
