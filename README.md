# Aulas de IA Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/Agent%20Skills-20%20Production%20Playbooks-2249C4)](https://aulasdeia.com/skills)
[![Compatible](https://img.shields.io/badge/Works%20With-Antigravity%20%7C%20Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20OpenCode-111827)](https://aulasdeia.com/es/skills)

**Open-source multi-agent AI skills library by [Aulas de IA](https://aulasdeia.com/skills) ([Español](https://aulasdeia.com/es/skills)) — built for Antigravity, Claude Code, Codex, Cursor, and OpenCode.**

> **Português (BR):** Biblioteca aberta de **20 Agent Skills profissionais** (com guias técnicos de referência e scripts Python executáveis sem dependências) para design de interface, 3D interativo em Three.js, rigging em Blender, produção de vídeo com código e FFmpeg, marketing de crescimento, SEO/GEO e engenharia de contexto para agentes de IA. Veja o catálogo completo em [aulasdeia.com/skills](https://aulasdeia.com/skills).
>
> **Español (LATAM / ES):** Biblioteca abierta de **20 Agent Skills profesionales** (con guías técnicas de referencia y scripts Python ejecutables sin dependencias) para diseño de interfaces, 3D interactivo en Three.js, rigging en Blender, producción de video con código y FFmpeg, marketing de crecimiento, SEO/GEO e ingeniería de contexto para agentes de IA. Explora el catálogo completo en [aulasdeia.com/es/skills](https://aulasdeia.com/es/skills).

---

## Quick Install / Instalação Rápida / Instalación Rápida

```bash
git clone https://github.com/codeaustral-oss/aulasdeia-skills.git
cd aulasdeia-skills
./scripts/install.sh
```

`scripts/install.sh` safely symlinks every skill into your installed agent roots (without overwriting existing folders):
- **Antigravity:** `~/.gemini/config/skills/`
- **Claude Code:** `~/.claude/skills/`
- **Codex CLI:** `~/.codex/skills/`
- **OpenCode:** `~/.config/opencode/skills/`

Dry-run or uninstall anytime:

```bash
./scripts/install.sh --dry-run
./scripts/install.sh --uninstall
```

Use directly in **Cursor** or any workspace by copying or symlinking `skills/<name>` into `.agents/skills/` or `.cursor/rules/`.

Validate all frontmatter, links, script syntax, and public-safety hygiene:

```bash
python3 scripts/validate.py
```

---

## Complete Skill Catalog (20 Skills · 20 Technical References · 9 CLI Helpers)

### UI Craft, Design Systems & Mobile

| Skill | Focus | Helper / Reference | Aulas de IA (PT / ES) |
|---|---|---|---|
| [`ui-taste-craft`](./skills/ui-taste-craft/SKILL.md) | Anti-generic web UI craft, visual hierarchy, token architecture, accessibility, and automated UI slop auditing | [`audit_ui_slop.py`](./skills/ui-taste-craft/scripts/audit_ui_slop.py) · [`patterns.md`](./skills/ui-taste-craft/references/patterns.md) | [PT](https://aulasdeia.com/skills/ui-taste-craft) · [ES](https://aulasdeia.com/es/skills/ui-taste-craft) |
| [`liquid-glass-surface`](./skills/liquid-glass-surface/SKILL.md) | Refractive GLSL glass panels, draggable lenses, localized button press shaders, and CSS fallbacks | [`optics.md`](./skills/liquid-glass-surface/references/optics.md) | [PT](https://aulasdeia.com/skills/liquid-glass-surface) · [ES](https://aulasdeia.com/es/skills/liquid-glass-surface) |
| [`editorial-poster-canvas`](./skills/editorial-poster-canvas/SKILL.md) | Editorial print and screen posters via programmatic SVG/HTML/Canvas with optical margins and WCAG preflight | [`check_poster_contrast.py`](./skills/editorial-poster-canvas/scripts/check_poster_contrast.py) · [`preflight.md`](./skills/editorial-poster-canvas/references/preflight.md) | [PT](https://aulasdeia.com/skills/editorial-poster-canvas) · [ES](https://aulasdeia.com/es/skills/editorial-poster-canvas) |
| [`ui-motion-choreography`](./skills/ui-motion-choreography/SKILL.md) | Spring physics, interruptible gestures, micro-interactions, Lottie state choreography, and 60fps budgets | [`timelines.md`](./skills/ui-motion-choreography/references/timelines.md) | [PT](https://aulasdeia.com/skills/ui-motion-choreography) · [ES](https://aulasdeia.com/es/skills/ui-motion-choreography) |
| [`mobile-ui-atelier`](./skills/mobile-ui-atelier/SKILL.md) | 36 native iOS, Android, and React Native visual archetypes with matched micro-interactions and safe areas | [`styles.md`](./skills/mobile-ui-atelier/references/styles.md) | [PT](https://aulasdeia.com/skills/mobile-ui-atelier) · [ES](https://aulasdeia.com/es/skills/mobile-ui-atelier) |

### 3D Web, Shaders, Blender & Graphics Engineering

| Skill | Focus | Helper / Reference | Aulas de IA (PT / ES) |
|---|---|---|---|
| [`threejs-studio-room`](./skills/threejs-studio-room/SKILL.md) | Sketch-to-3D interactive Three.js rooms, folding floorplan intros, Kelvin daylight rigs, and walkthroughs | [`room.md`](./skills/threejs-studio-room/references/room.md) | [PT](https://aulasdeia.com/skills/threejs-studio-room) · [ES](https://aulasdeia.com/es/skills/threejs-studio-room) |
| [`papercraft-scroll-world`](./skills/papercraft-scroll-world/SKILL.md) | Layered cardstock Three.js scroll-choreographed worlds, reversible hinge physics, and miniature cameras | [`folds.md`](./skills/papercraft-scroll-world/references/folds.md) | [PT](https://aulasdeia.com/skills/papercraft-scroll-world) · [ES](https://aulasdeia.com/es/skills/papercraft-scroll-world) |
| [`parallax-depth-stage`](./skills/parallax-depth-stage/SKILL.md) | GPU-composited 2.5D scroll and pointer parallax from transparent PNG/WebP/SVG planes with zero paid APIs | [`validate_layer_stack.py`](./skills/parallax-depth-stage/scripts/validate_layer_stack.py) · [`browser.md`](./skills/parallax-depth-stage/references/browser.md) | [PT](https://aulasdeia.com/skills/parallax-depth-stage) · [ES](https://aulasdeia.com/es/skills/parallax-depth-stage) |
| [`blender-machine-rig`](./skills/blender-machine-rig/SKILL.md) | Reference-sheet-first mechanical Blender modeling, single-axis joint rigging, actuator drivers, and export QA | [`verify_rig_spec.py`](./skills/blender-machine-rig/scripts/verify_rig_spec.py) · [`blueprint.md`](./skills/blender-machine-rig/references/blueprint.md) | [PT](https://aulasdeia.com/skills/blender-machine-rig) · [ES](https://aulasdeia.com/es/skills/blender-machine-rig) |
| [`aaa-graphics-lexicon`](./skills/aaa-graphics-lexicon/SKILL.md) | Real-time GI, PBR, LOD, physics, and game-feel engineering lexicon with measurable frame-budget tradeoffs | [`decisions.md`](./skills/aaa-graphics-lexicon/references/decisions.md) | [PT](https://aulasdeia.com/skills/aaa-graphics-lexicon) · [ES](https://aulasdeia.com/es/skills/aaa-graphics-lexicon) |

### Code-Driven Video, Motion Graphics & FFmpeg

| Skill | Focus | Helper / Reference | Aulas de IA (PT / ES) |
|---|---|---|---|
| [`code-explainer-cinema`](./skills/code-explainer-cinema/SKILL.md) | Voiceover-synced animated explainers rendered 100% in code (Canvas, SVG, Three.js, Python) at zero video-gen spend | [`archetypes-and-recipes.md`](./skills/code-explainer-cinema/references/archetypes-and-recipes.md) | [PT](https://aulasdeia.com/skills/code-explainer-cinema) · [ES](https://aulasdeia.com/es/skills/code-explainer-cinema) |
| [`collage-broll-engine`](./skills/collage-broll-engine/SKILL.md) | Beat-locked editorial paper collage B-roll, halftone cutouts, kinetic typography, and transparent overlays | [`collage-recipes.md`](./skills/collage-broll-engine/references/collage-recipes.md) | [PT](https://aulasdeia.com/skills/collage-broll-engine) · [ES](https://aulasdeia.com/es/skills/collage-broll-engine) |
| [`cinematic-video-director`](./skills/cinematic-video-director/SKILL.md) | Film-grammar directing for short films and hybrid motion: lenses, lighting, camera moves, sound bridges, and frame QA | [`cinema-grammar.md`](./skills/cinematic-video-director/references/cinema-grammar.md) | [PT](https://aulasdeia.com/skills/cinematic-video-director) · [ES](https://aulasdeia.com/es/skills/cinematic-video-director) |
| [`video-deconstruct-cut`](./skills/video-deconstruct-cut/SKILL.md) | Shot-by-shot reference video deconstruction into reproducible `VIDEO.md` specs and automated FFmpeg rough cuts | [`video_probe.py`](./skills/video-deconstruct-cut/scripts/video_probe.py) · [`video-md-spec.md`](./skills/video-deconstruct-cut/references/video-md-spec.md) | [PT](https://aulasdeia.com/skills/video-deconstruct-cut) · [ES](https://aulasdeia.com/es/skills/video-deconstruct-cut) |
| [`ffmpeg-studio-ops`](./skills/ffmpeg-studio-ops/SKILL.md) | Production FFmpeg workflows: EBU R128 loudness, frame-accurate trims, subtitles, contact sheets, and social masters | [`ffmpeg_ops.py`](./skills/ffmpeg-studio-ops/scripts/ffmpeg_ops.py) · [`filtergraph-cookbook.md`](./skills/ffmpeg-studio-ops/references/filtergraph-cookbook.md) | [PT](https://aulasdeia.com/skills/ffmpeg-studio-ops) · [ES](https://aulasdeia.com/es/skills/ffmpeg-studio-ops) |

### Growth, SEO/GEO, Research & Agent Engineering

| Skill | Focus | Helper / Reference | Aulas de IA (PT / ES) |
|---|---|---|---|
| [`growth-marketing-ops`](./skills/growth-marketing-ops/SKILL.md) | Full-stack growth operations: homepage compression, paywall psychology, ASO launches, competitor teardowns, and CRO | [`growth-playbooks.md`](./skills/growth-marketing-ops/references/growth-playbooks.md) | [PT](https://aulasdeia.com/skills/growth-marketing-ops) · [ES](https://aulasdeia.com/es/skills/growth-marketing-ops) |
| [`social-signal-research`](./skills/social-signal-research/SKILL.md) | Last-30-days multi-platform social intelligence, hook deconstruction, buyer objections, and citation-backed briefs | [`signal-rubrics.md`](./skills/social-signal-research/references/signal-rubrics.md) | [PT](https://aulasdeia.com/skills/social-signal-research) · [ES](https://aulasdeia.com/es/skills/social-signal-research) |
| [`seo-keyword-radar`](./skills/seo-keyword-radar/SKILL.md) | Zero-subscription SEO and AI-search pipeline using Keyword Planner, Search Console, intent clustering, and directories | [`cluster_keywords.py`](./skills/seo-keyword-radar/scripts/cluster_keywords.py) · [`directory-and-gsc-playbook.md`](./skills/seo-keyword-radar/references/directory-and-gsc-playbook.md) | [PT](https://aulasdeia.com/skills/seo-keyword-radar) · [ES](https://aulasdeia.com/es/skills/seo-keyword-radar) |
| [`agent-context-diet`](./skills/agent-context-diet/SKILL.md) | Audit and compress `AGENTS.md`, rules, and skills into executable checks with blinded ablation evals (~40% less token burn) | [`context_audit.py`](./skills/agent-context-diet/scripts/context_audit.py) · [`ablation-eval-protocol.md`](./skills/agent-context-diet/references/ablation-eval-protocol.md) | [PT](https://aulasdeia.com/skills/agent-context-diet) · [ES](https://aulasdeia.com/es/skills/agent-context-diet) |
| [`codebase-slop-surgeon`](./skills/codebase-slop-surgeon/SKILL.md) | Branch-first simplification protocol to cut dead abstractions, wrappers, and bloated LOC 2-4x with full test verification | [`slop_scan.py`](./skills/codebase-slop-surgeon/scripts/slop_scan.py) · [`simplification-patterns.md`](./skills/codebase-slop-surgeon/references/simplification-patterns.md) | [PT](https://aulasdeia.com/skills/codebase-slop-surgeon) · [ES](https://aulasdeia.com/es/skills/codebase-slop-surgeon) |

---

## Learn & Build More with Aulas de IA

- **PT-BR Skills Library (50 Agent Skills):** [aulasdeia.com/skills](https://aulasdeia.com/skills)
- **ES Skills Library (50 Agent Skills):** [aulasdeia.com/es/skills](https://aulasdeia.com/es/skills)
- **Free AI Token, Plan & Spreadsheet Cost Calculator (Claude vs ChatGPT vs Gemini):**
  - Português: [aulasdeia.com/ferramentas/calculadora-tokens-ia](https://aulasdeia.com/ferramentas/calculadora-tokens-ia)
  - Español: [aulasdeia.com/es/calculadora-tokens-ia](https://aulasdeia.com/es/calculadora-tokens-ia)
- **Open Machine-Readable AI Pricing & Catalog Datasets (`data.md`):**
  - Português: [aulasdeia.com/data.md](https://aulasdeia.com/data.md)
  - Español: [aulasdeia.com/es/data.md](https://aulasdeia.com/es/data.md)
- **Reproducible AI Benchmarks (RAG pgvector & Speech-to-Text WER):**
  - RAG pgvector: [PT](https://aulasdeia.com/benchmark-rag-pgvector) · [ES](https://aulasdeia.com/es/benchmark-rag-pgvector)
  - Speech Recognition / STT: [PT](https://aulasdeia.com/benchmark-reconhecimento-voz) · [ES](https://aulasdeia.com/es/benchmark-reconocimiento-voz)
- **Aulas de IA Mobile App (iPhone, iPad & Android — free Lesson 1 + offline 50+ Skills):**
  - Web overview: [aulasdeia.com/app](https://aulasdeia.com/app) · [aulasdeia.com/es/app](https://aulasdeia.com/es/app)
  - Stores: [App Store](https://apps.apple.com/app/id6820250725) · [Google Play](https://play.google.com/store/apps/details?id=com.aiclases.app)
- **Courses on AI Agents, MCP, Claude Code, Codex & Video with Code:** [aulasdeia.com/cursos](https://aulasdeia.com/cursos) · [aulasdeia.com/es/cursos](https://aulasdeia.com/es/cursos)

---

## Skill Engineering Standard

Every skill in this repository follows the **Aulas de IA Open Skill Contract**:

1. **Progressive Disclosure:** Concise `SKILL.md` entrypoints (160-240 lines) paired with deep `references/*.md` cookbooks and decision matrices so agents load only what they need.
2. **Executable Verification Helpers:** Zero-dependency Python 3 CLIs with `--help`, read-only defaults, and syntax validation where deterministic checks beat prose instructions.
3. **Zero Paid API Lock-In:** Every workflow is engineered to run locally or with open-source/free tooling first.
4. **Hard Pass/Fail Gates:** Every skill closes with concrete acceptance criteria so coding agents verify output quality before claiming completion.

## License

MIT License — see [LICENSE](./LICENSE). Maintained by [Aulas de IA](https://aulasdeia.com) / [CodeAustral](https://codeaustral.com).
