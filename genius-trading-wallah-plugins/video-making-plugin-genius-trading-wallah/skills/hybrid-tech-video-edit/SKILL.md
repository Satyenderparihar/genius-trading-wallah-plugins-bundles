---
name: hybrid-tech-video-edit
description: Automated Hybrid Tech Video Editing Pipeline & Autonomous Production Playbook for Remotion, Faster-Whisper, and FFmpeg. Enforces Mode A (Monochrome Editorial Motion Graphics) and Mode B (Gamified Tech-Documentary) with 8GB-RAM-safe rendering.
---

# Hybrid Tech Video Editing Rulebook

## Core Rule
- **Never mix light (Mode A) and dark (Mode B) themes inside the same frame.**
- Always use clean slide or masked transitions between modes.

## Mode A: Monochrome Editorial Motion Graphics
Use for **hooks, intros, concept explanations, workflow diagrams, and outros**:
- **Palette**: Studio off-white background (`#F4F4F6` to `#FFFFFF`) with soft horizon gradient, deep charcoal text (`#111111`), muted grey giant background keywords (`#D8D8DC`), selective brand icon colors.
- **3-Layer Typography**:
  1. Giant low-opacity uppercase sans-serif background word
  2. Bold condensed foreground (`Inter Black` / `Montserrat ExtraBold`)
  3. Italic serif connectors (`Playfair Display Italic`)
- **Components**:
  - 3D rounded glossy app icon tiles (`border-radius: 24px`, spring `damping: 12`, `stiffness: 180`)
  - Schematic timeline tracks (`MG`, `V1`, `A1`)
  - Workflow node diagrams (`Input -> AI -> Output`)
  - Bottom-center word-level pill captions (`PillCaptions`)

## Mode B: Gamified Tech-Documentary
Use for **live tests, screen recordings, comparisons, data stats, and verdicts**:
- **Palette**: Deep Navy Blue (`#0F172A` and `#13203E`), Warm Gold (`#F5C542`), Crisp White (`#FFFFFF`), Alert Red (`#DC2626`).
- **Typography**: Bold uppercase `Montserrat ExtraBold` headers + `JetBrains Mono` for timers, source pills, and ticket metadata.
- **Components**:
  - `CutoutPresenter`: Transparent PNG presenter sliding into lower corner with drop shadow and spring physics synced to voiceover tone.
  - `MiniScoreboardHUD`: Persistent top-right compact HUD (`SIDE A | 0 - 0 | SIDE B`).
  - `FullScoreboardFlip`: Full-screen 3D flip-card scoreboard between rounds.
  - `BriefTicketCard`: Round-opening ticket (`ROUND X / N`) with barcode accent and typewriter text.
  - `SurgicalScreenZoom`: Smooth 2D/3D camera zoom on screen recordings with `#F5C542` bounding boxes, underline highlights, corner source pills (`OUR TEST`), and timer badges (`~37 SEC`).
  - `ComparisonProof`: Glowing gold vertical before/after wipe slider + macro zoom loupe box.
  - `VerdictStamp`: Angled rubber-stamp slam (`PASS / SEND TO CLIENT` in gold/navy or `FAIL / HUMAN NEEDED` in `#DC2626`).
  - `ProgressChecklist`: Top numbered progress bar (`01` to `05`) and animated takeaway checklist.

## Pacing, Readability & SFX Rules
- Trigger a visual change every **1.5 to 3.5 seconds**. Never leave a screen recording static for more than **4 seconds**.
- Apply **55–70% dark vignette** + subtle Gaussian blur behind text/cards over video.
- **Max 2 UI overlays** on screen at once.
- **Mandatory SFX sync**:
  - `whoosh`: transitions / cards
  - `pop` / `click`: icons / highlights / ticks
  - `stamp_thud`: verdicts
  - `scoreboard_flip`: score updates
  - `bass_riser`: big reveals

## Captions & 8GB RAM Safety Rules
- **Token-by-token rendering**: Trim every word and place each word in its own element inside a flex container with explicit gap (`14px` vertical / `10px` horizontal) so two words never stick or merge.
- **2–4 words per beat max**, bold typography, subtle stroke/drop shadow, active keyword highlight in Warm Gold (`#F5C542`) or Neon Green (`#22C55E`).
- Always run `npx tsc --noEmit` before rendering.
- Always render with `--concurrency=2 --crf=20` (fall back to `--concurrency=1` if memory spikes).
