<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile-cover.png">
  <img src="./assets/profile-cover.gif" alt="Marcben James Samuel · Computer vision and ML systems · DaganGera, Chennai" width="100%">
</picture>

<img src="./assets/tagline.svg" alt="I work on few-shot visual inspection, fused Triton kernels, what tokens cost in joules, and skills for coding agents" width="100%">

I'm an AI & Data Science undergraduate in Chennai. I work on few-shot visual inspection and measure what these models cost to run.

<p>
  <a href="https://github.com/DaganGera/portfolio"><img src="https://img.shields.io/badge/Portfolio-source-C6D63A?style=for-the-badge&labelColor=4A1237" alt="Portfolio source"></a>
  <a href="https://www.linkedin.com/in/marcben-james-samuel-117405385"><img src="https://img.shields.io/badge/LinkedIn-connect-C6D63A?style=for-the-badge&labelColor=4A1237" alt="LinkedIn"></a>
</p>

## Selected research

### [Triton kernel fusion for local vision models](https://github.com/DaganGera/nca)

<a href="https://github.com/DaganGera/nca">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/triton-traffic.png">
  <img src="./assets/triton-traffic.gif" alt="DRAM traffic per image in one block fell from 10.89 MB to 0.81 MB after fusion on an RTX 4060 at FP16, batch 64" width="100%">
</picture>
</a>

Fused a neural cellular automaton update in Triton. The hybrid vision model went from **1,589 to 2,201 images/s** on an RTX 4060 at the same measured CIFAR-100 accuracy. Inside the fused block, DRAM traffic per image fell from **10.89 MB to 0.81 MB**.

[Roofline plot](https://github.com/DaganGera/nca/blob/main/results/fig1_roofline.png) · [Benchmark results](https://github.com/DaganGera/nca#results)

### [PRGA · Few-shot visual inspection](https://github.com/DaganGera/onion_research)

<a href="https://github.com/DaganGera/onion_research"><img src="./assets/prga.svg" alt="PRGA links the regions of an onion photo to written descriptions of four classes; 0.890 macro-F1 at four photos per class" width="100%"></a>

Co-developed a **1.1M-parameter** graph adapter that connects image regions to written class descriptions. I audited near-duplicates in onion photos and rebuilt the evaluation to hold out entire scenes. The two-backbone variant reached **0.890 macro-F1** at four photos per class in the equal-training comparison.

### [SPOT-TAP · Defect classification from boxes](https://github.com/DaganGera/SPOT-TAP)

<a href="https://github.com/DaganGera/SPOT-TAP"><img src="./assets/spot-tap.svg" alt="SPOT-TAP scans a steel strip patch by patch and boxes scratches, an inclusion and a pitted surface" width="100%"></a>

Joint first author on a study of box-supervised few-shot classification. A **9K-parameter patch head** learns defect types on frozen CLIP and DINOv2 features. Evaluated on four held-out benchmarks. Manuscript under review.

### [Emergent Attention · Local rules in a Vision Transformer](https://github.com/DaganGera/Emergent-Attention)

<a href="https://github.com/DaganGera/Emergent-Attention"><img src="./assets/emergent-attention.svg" alt="Cells grow from local rules; the hybrid reaches 81.91% on CIFAR-100 with 6.46M parameters against Swin-Tiny's 81.56% with 27.60M" width="100%"></a>

Replaced the first six attention blocks of a Vision Transformer with a neural cellular automaton. The hybrid reached **81.91% top-1 on CIFAR-100** with **6.46M parameters**.

### [The tokenizer tax · Energy cost of Indian languages](https://github.com/DaganGera/tokenizer-tax)

<a href="https://github.com/DaganGera/tokenizer-tax"><img src="./assets/tokenizer-tax.svg" alt="Energy per sentence relative to English on Qwen3.5-4B and an NVIDIA T4, from 2.05x for Hindi to 3.92x for Odia" width="100%"></a>

Measured GPU decoding energy across ten Indian languages on an NVIDIA T4. Joules per token stay within 1.2% of English, so the energy bill follows the token count. With Qwen3.5-4B, an Odia sentence costs **3.92×** the energy of the same sentence in English.

## Agent skills

Open-source skills for Claude Code and any agent that reads `SKILL.md` files.

| Skill | What it does |
| --- | --- |
| [**humanize**](https://github.com/DaganGera/humanize) | Rewrites prose to read as its human author wrote it, and measures the result against baselines of human writing across nine profiles. |
| [**eta**](https://github.com/DaganGera/eta) | Makes an agent give time estimates you can plan around, corrected against its own past results. |
| [**fable-mode**](https://github.com/DaganGera/fable-mode) | Working habits for an agent: verify facts, find the real cause, finish the task, report plainly. |

## Other projects

- [**MediKiosk**](https://github.com/DaganGera/Patient-Case-Taking) — Built an offline clinical-history kiosk for **22 Indian languages**, with speech, translation, OCR, and a local language model.
- [**SysHealth+**](https://github.com/DaganGera/Sys-Health) — Built a drive-health monitor around SMART telemetry and a failure classifier trained on Backblaze data. Won a national hackathon.

## Toolbox

<a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=py,pytorch,opencv,sklearn,fastapi,docker,ts,react,threejs,nextjs,linux,arch,git&perline=13" alt="Python, PyTorch, OpenCV, scikit-learn, FastAPI, Docker, TypeScript, React, three.js, Next.js, Linux, Arch, Git"></a>

## On GitHub

<img src="https://raw.githubusercontent.com/DaganGera/DaganGera/output/stats.svg" alt="Public repositories, stars, contributions in the last year, and the main language of each repository" width="100%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-light.svg">
  <img src="https://raw.githubusercontent.com/DaganGera/DaganGera/output/snake-light.svg" alt="A snake eating the contribution graph" width="100%">
</picture>

<img src="./assets/footer.svg" alt="" width="100%">
