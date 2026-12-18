<div align="center">

<p align="center">
  <img src="./assets/terminal.svg" alt="Artorias742 — Rust-first systems engineer" width="920">
</p>

# Artorias742

**Rust-first systems engineer — from-scratch engines, low-level tooling, Go infrastructure, neuro-AI and procedural 3D art**

*Build it from the metal up, then harden it to production grade: tests, CI, security, benchmarks and reproducible builds.*

[![GitHub](https://img.shields.io/badge/GitHub-ARtorias742-181717?style=for-the-badge&logo=github)](https://github.com/ARtorias742)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Profile views](https://komarev.com/ghpvc/?username=ARtorias742&label=Profile%20views&style=for-the-badge)

</div>

---

## About

I work primarily in **Rust**, building focused, dependency-light systems from
scratch and then shipping them with the same production bar as commercial
software: deterministic tests, BDD acceptance specs, CI quality gates, OWASP
checklists, container packaging and real benchmark numbers.

Alongside the Rust tooling suite I maintain Go infrastructure, C systems,
neuro-AI research code and 3D web experiences — all under the **Artorias742**
account.

---

## 3D Art & Motion Studies

Original procedural 3D-style art generated frame-by-frame from scratch with
Python/Pillow (`scripts/generate_space_gifs.py`): a Rust-orange / deep-space
palette, terminator lighting, parallax starfields, orbital mechanics and a
crisp arcade HUD.

<p align="center">
  <img src="./assets/space-rings-3d.gif" alt="3D ringed planet with glowing nebula and orbiting moon" width="48%">
  <img src="./assets/rust-orbital-3d.gif" alt="Rust-orange orbital station with rotating gear ring and solar panels" width="48%">
</p>

<p align="center">
  <img src="./assets/space-shooter-game.gif" alt="Game-style space shooter with lasers, asteroids and Rust-edition HUD" width="64%">
</p>

| Study | Craft notes |
|---|---|
| **Ringed World** (`assets/space-rings-3d.gif`) | Terminator-shaded sphere, translucent orbital rings, animated nebula, orbiting moon and parallax comet |
| **Rust Orbital Station** (`assets/rust-orbital-3d.gif`) | Isometric wireframe station, rotating Rust-inspired gear ring, solar-panel grids, engine pulse and CRT HUD |
| **Space Shooter — Rust Edition** (`assets/space-shooter-game.gif`) | Playable-scene look: thruster glow, laser volleys, rotating asteroids, enemy fighters and HUD score/shield/wave bars |

### More 3D motion studies

<p align="center">
  <img src="./assets/racing-3d.gif" alt="Animated midnight racing car speeding along a dusk road" width="31%">
  <img src="./assets/elden-ring-3d.gif" alt="Animated golden ring glowing above a dark landscape" width="31%">
  <img src="./assets/artorias-3d.gif" alt="Animated blue-flame knight silhouette among ruined pillars" width="31%">
</p>

> Original fan-inspired procedural art made for fun — not game assets and not
> affiliated with any studio or engine. Change the seed and you get a new galaxy.

---

## Rust Systems & Tooling

A coherent suite of from-scratch Rust engines — each a focused, reproducible
tool with real code, tests and CI rather than a toy.

| Project | What it does |
|---|---|
| [**Sculptwright**](https://github.com/ARtorias742/Sculptwright) | Deterministic procedural mesh sculpting engine + CLI in Rust. Zero runtime dependencies: cube/icosphere primitives, Laplacian smooth, inflate, pinch, SplitMix64 displacement, OBJ import/export, mesh stats, `health-check`; 26 tests + BDD feature + benchmark. |
| [**Glyphwright**](https://github.com/ARtorias742/Glyphwright) | Git-friendly font editor written from scratch in Rust — diffable source, reproducible builds |
| [**Rigwright**](https://github.com/ARtorias742/Rigwright) | Rust rigging and animation tooling engine |
| [**Stagewright**](https://github.com/ARtorias742/Stagewright) | Rust scene and staging engine |
| [**Wavewright**](https://github.com/ARtorias742/Wavewright) | Rust audio and waveform engine |
| [**Framewright**](https://github.com/ARtorias742/Framewright) | Rust frame and compositing engine |
| [**Texwright**](https://github.com/ARtorias742/Texwright) | Rust text layout and typography engine |
| [**Browsera**](https://github.com/ARtorias742/Browsera) | Browser project written in Rust |
| [**LLS-in-rust**](https://github.com/ARtorias742/LLS-in-rust) | Lock-free SPSC ring buffer and low-latency primitives in Rust |
| [**RUST_Frontend_Framework**](https://github.com/ARtorias742/RUST_Frontend_Framework) · [**v2**](https://github.com/ARtorias742/RUST_Frontend_Framework_2) | Rust frontend framework experiments |
| [**RUST_UI_COMPONENT**](https://github.com/ARtorias742/RUST_UI_COMPONENT) | Ferrum UI — Rust UI component workspace (core, SSR, native, CLI) |

---

## Go, C & Infrastructure

| Project | Stack | What it does |
|---|---|---|
| [**Git_care_Taker**](https://github.com/ARtorias742/Git_care_Taker) | Python | Agentic GitHub maintenance layer: README/triage/dependency bots + read-only production scanner for any `owner/repo` |
| [**Distributed-trading-platform-**](https://github.com/ARtorias742/Distributed-trading-platform-) · [**DCTP**](https://github.com/ARtorias742/DCTP) | Go | Distributed trading and distributed crypto trading platforms |
| [**network_cli**](https://github.com/ARtorias742/network_cli) | Go | Packet capture, protocol analysis, diagnostics and traffic generation CLI |
| [**gin_clone**](https://github.com/ARtorias742/gin_clone) · [**go_redis**](https://github.com/ARtorias742/go_redis) · [**Viper_clone**](https://github.com/ARtorias742/Viper_clone) · [**gorilla_mux_clone**](https://github.com/ARtorias742/gorilla_mux_clone) · [**Zlog-clone**](https://github.com/ARtorias742/Zlog-clone) | Go | From-scratch library clones (web framework, Redis, config, router, structured logging) |
| [**Low-Latency-systems-**](https://github.com/ARtorias742/Low-Latency-systems-) | Go | Actor-model low-latency chat system |
| [**jetjson**](https://github.com/ARtorias742/jetjson) | C | Fast JSON parser/engine in C |
| [**rackd**](https://github.com/ARtorias742/rackd) · [**soulcore**](https://github.com/ARtorias742/soulcore) | C | Systems infrastructure daemon and deterministic combat-engine core |
| [**Go_Advance**](https://github.com/ARtorias742/Go_Advance) · [**Go_Concurrency**](https://github.com/ARtorias742/Go_Concurrency) · [**Go_Intermediate**](https://github.com/ARtorias742/Go_Intermediate) · [**GoForge**](https://github.com/ARtorias742/GoForge) | Go | Advanced Go practice, concurrency, and web framework practice |

---

## Neuro-AI, Data & 3D Web

| Project | What it does |
|---|---|
| [**BCI_Motor_Control**](https://github.com/ARtorias742/BCI_Motor_Control) | EEG motor-imagery classification for brain-computer interface control |
| [**brain_connectivity_analysis**](https://github.com/ARtorias742/brain_connectivity_analysis) | Graph-theory analysis of fMRI/EEG functional connectivity |
| [**lesion_segmentation_mri**](https://github.com/ARtorias742/lesion_segmentation_mri) | 3D U-Net segmentation of lesions in MRI scans |
| [**Epileptic-Seizure**](https://github.com/ARtorias742/Epileptic-Seizure) | Seizure prediction from EEG time-series |
| [**neurofeedback_system**](https://github.com/ARtorias742/neurofeedback_system) · [**Parkinsons_BasalGanglia_Model**](https://github.com/ARtorias742/Parkinsons_BasalGanglia_Model) | Real-time EEG neurofeedback and basal ganglia circuit modelling |
| [**Hodgkin-Huxley-Neuron-Simulator**](https://github.com/ARtorias742/Hodgkin-Huxley-Neuron-Simulator) · [**SNN_Cognitive_Modeling**](https://github.com/ARtorias742/SNN_Cognitive_Modeling) · [**neural_dynamics_project**](https://github.com/ARtorias742/neural_dynamics_project) | Neuron simulation, spiking neural networks and synaptic plasticity |
| [**neuroimaging_classification**](https://github.com/ARtorias742/neuroimaging_classification) | Deep-learning classification of neurological disorders from MRI/fMRI |
| [**Aerospace_engine**](https://github.com/ARtorias742/Aerospace_engine) · [**financial_engines**](https://github.com/ARtorias742/financial_engines) · [**liquidation-hunter**](https://github.com/ARtorias742/liquidation-hunter) | Python simulation, quantitative finance and market engines |
| [**NeuroForge-3D**](https://github.com/ARtorias742/NeuroForge-3D) · [**EngiKit-3D**](https://github.com/ARtorias742/EngiKit-3D) · [**SysForge-3D**](https://github.com/ARtorias742/SysForge-3D) | 3D neuro-visualization, engineering and systems visualization web apps |
| [**BharatGeo-3D**](https://github.com/ARtorias742/BharatGeo-3D) · [**costitution3d**](https://github.com/ARtorias742/costitution3d) | 3D geography and interactive constitution explorer |

---

## Production Baseline

Every project in my upgrade program is held to the same bar:

- **GPL-3.0-or-later** license, quick-start README, configuration and test commands
- **CI:** lint, type-check, tests, build, secret scanning (`gitleaks`) and dependency audit
- **Security:** OWASP Top 10 checklist, `SECURITY.md`, fail-closed defaults
- **Packaging:** multi-stage `Dockerfile` + `.dockerignore`, non-root user, healthcheck where deployable
- **Tests:** deterministic unit tests + BDD acceptance spec for the main path
- **Benchmarks:** before/after tables in the "Did X improve Y by doing Z" format

### Upgrade audit snapshot

Read-only scan with the Git_care_Taker scanner (`run.py scan ARtorias742/<repo>`):

| Scope | Result |
|---|---|
| Non-Rust project repositories | **71 / 71 at 100/100 (A)** — zero open P0/P1/P2 findings |
| Sculptwright | Empty repo → full Rust engine, CLI, 26 tests, benchmark, CI and docs |
| LLS-in-rust | Empty repo → lock-free SPSC ring buffer crate, CLI, concurrency tests, CI |
| Profile repositories | Original account-specific README, GPL license, validation tests and CI |

---

## Tech Stack

**Languages:** Rust · C · Go · Python · TypeScript · JavaScript

**Systems & infra:** Linux · Docker · GitHub Actions · AWS · QEMU

**AI / data / web:** FastAPI · Next.js · React · Three.js · PyTorch · MNE · PostgreSQL

---

## GitHub Stats

<p align="center">
  <img height="160" src="https://github-readme-stats.vercel.app/api?username=ARtorias742&show_icons=true&theme=tokyonight&hide_border=true" alt="GitHub stats" />
  <img height="160" src="https://github-readme-stats.vercel.app/api/top-langs/?username=ARtorias742&layout=compact&theme=tokyonight&hide_border=true" alt="Top languages" />
</p>

<p align="center">
  <img height="160" src="https://github-readme-streak-stats.herokuapp.com/?user=ARtorias742&theme=tokyonight&hide_border=true" alt="GitHub contribution streak" />
</p>

---

<div align="center">

**"Understand it from the metal up, then ship it like it matters."**

⭐ Star something if it helped you learn — issues and PRs welcome everywhere.

</div>

---

## License

GPL-3.0-or-later — see [LICENSE](LICENSE).
