---
name: video-editing-tools-installer
description: Master Production Playbook & Skill Rulebook (SKILL.md) for Automated Hybrid Tech Video Editing Pipeline, 13-Stage Universal Video Engine v6.0 & Autonomous Production Framework.
---

# Master Production Playbook & Skill Rulebook (SKILL.md)
Automated Hybrid Tech Video Editing Pipeline, 13-Stage Universal Video Engine v6.0 & Autonomous Production Framework

## 0. Post-DONE Interactive Automation Protocol (MANDATORY)
As soon as Step 1 tool verification outputs `DONE` (all core tools verified), the agent MUST **automatically** launch the interactive popup workflow using `ask_question` without waiting for the user to prompt again:

### Step A: Auto-Suggest 20 Topics via Popup (`ask_question`)
Call `ask_question` with **20 trending, high-retention video topics** (plus the built-in `Other` option for custom topics):
1. Top 5 Free AI Tools for Students & Creators in 2026
2. How AI Agents Automate Video Editing End-to-End
3. 5 Hidden Smartphone Tricks Nobody Talks About
4. Dark Psychology Behind Viral Short-Form Hooks
5. How to Build a Faceless YouTube Channel with AI
6. 10x Productivity Workflow Using Local AI Tools
7. Why Most New Creators Fail in Their First 30 Days
8. AI Coding Assistants Compared: Speed vs Accuracy
9. How Algorithms Decide Which Reel Goes Viral
10. 5 Free Open-Source Alternatives to Paid Software
11. The Future of Autonomous AI Swarms in Daily Work
12. How to Turn Any Article or Link into a Documentary Video
13. Trading Psychology: Why 90% Traders Lose Money
14. Secret Sound Design Tricks That Double Watch Time
15. How to Clone Any Viral Editing Style Automatically
16. 5 Automation Scripts That Save 10 Hours Every Week
17. Inside a 13-Stage Autonomous Video Production Engine
18. How to Record Studio-Quality Voiceovers at Home
19. AI vs Human Editors: Where Each Wins in 2026
20. Complete Beginner Guide to Motion Graphics with Code
*(Plus `Other` in the popup so the user can type any custom topic.)*

### Step B: Auto-Ask Script Duration via Popup (`ask_question`)
Immediately after the user selects or enters a topic, call `ask_question` to ask for the target script duration:
- `30 sec` (Ultra-short hook Reel/Short)
- `60 sec` (Standard YouTube Short / Instagram Reel)
- `3 min` (Focused explainer / mini-documentary)
- `5 min` (Deep-dive YouTube tutorial / breakdown)
- `10 min` (Full-length documentary / masterclass)
*(Plus `Other` in the popup so the user can manually type any custom time like `90 sec`, `4 min`, or `15 min`.)*

### Step C: Auto-Ask Language, Aspect Ratio & Audio Source via Popup (`ask_question`)
Immediately ask the remaining production parameters via `ask_question` popups (skipping any parameter already specified by the user):
1. **Language Popup**:
   - `Hinglish` (Recommended for Indian tech/viral content)
   - `Hindi` (Pure Devanagari Hindi)
   - `English` (Global English)
   - `Mixed` (Bilingual Hindi + English)
2. **Aspect Ratio / Format Popup**:
   - `9:16 Reels / Shorts (1080x1920)`
   - `16:9 YouTube (1920x1080)`
3. **Audio / Voiceover Source Popup**:
   - `(Recommended) VoxCPM2 (Free Open-Source 48kHz Voice Cloning - Hindi/30 Langs)`
   - `Edge-TTS (Free Neural)`
   - `Cartesia Sonic-3 (Cloned Voice)`
   - `gTTS (Simple Hindi)`
   - `Custom Recorded Audio (assets/voiceover/)`
4. **Silence Removal & Audio Mastering Popup**:
   - `(Recommended) Auto Silence Remove + -14 LUFS + BGM Ducking (-18dB)`
   - `Auto Silence Remove + -14 LUFS Only`
   - `Keep Natural Pauses (No Silence Trim) + -14 LUFS`
5. **Visual Style / Mode Popup**:
   - `(Recommended) Hybrid Mode A (Light) + Mode B (Dark Documentary)`
   - `Mode A Only (Monochrome Editorial Motion Graphics)`
   - `Mode B Only (Gamified Dark Tech-Documentary)`
6. **Captions & Safe Zone Popup**:
   - `(Recommended) Hormozi Active-Word Highlight + Mobile Safe Zone (160px/300px)`
   - `Clean Minimal Subtitles`
   - `No Captions`
7. **SFX & Visual Pacing Popup**:
   - `(Recommended) Auto SFX (whoosh/pop/thud) + 1.5s Visual Beats`
   - `Minimal SFX Only`
   - `No SFX`
8. **Post-Export SEO & Thumbnail Popup**:
   - `(Recommended) Auto-Generate 5 CTR Titles + SEO Tags + Thumbnail Prompt`
   - `Video Only (Skip SEO & Thumbnail)`

### Step D: Full Autonomous Execution
Once Topic, Duration, Language, Aspect Ratio, and Audio Source are selected, lock all parameters and automatically execute:
1. Generate a high-retention, word-timed script tailored to the chosen topic, language & exact duration.
2. Run audio/voiceover generation using the selected provider (`edge-tts` / `cartesia` / `gTTS` / custom audio) + `faster-whisper` word-level alignment (`timeline.json`).
3. Build/update Remotion Mode A / Mode B scenes for the chosen aspect ratio, apply captions inside safe zones, mix audio (`-14 LUFS`, `-18dB` ducking), render to `out/`, and run `qc_check.py`.

---

## 1. Core Master Setup Guide
### 1.1 Step 1: Core Tools Installation & Environment Verification
#### 1.1.1 Universal Video Tools & Display Fonts Installer (`font-installer`)
This section covers the setup and installation details for essential CLI tools, transcription/TTS engines, and the curated display fonts collection used across the production pipeline.
- **Core CLI Tools & Engines**:
  - `FFmpeg & FFprobe` — Audio/video encoding, decoding, normalization, and frame extraction.
  - `yt-dlp` — Media ingestion and downloader utility.
  - `Faster-Whisper` — High-performance word-level speech transcription (CPU `int8` optimized).
  - `Edge-TTS & gTTS` — Multi-lingual text-to-speech fallback engines for Hindi, Hinglish, and English audio generation.
- **Curated Display Fonts Collection & Directory Architecture**:
  - **Hindi / Devanagari Fonts (8)**: Baloo 2 (Bold, ExtraBold), Khand (Bold), Kruti Dev 501 (Bold), Noto Sans Devanagari (Bold, VF), Noto Serif Devanagari (VF), Yatra One (Regular).
  - **English Display Fonts (19)**: Anton (Regular), Aquawax (Black), Classic Tomato, Inter (SemiBold, Display Black, Display ExtraBold), Liberation Sans (Bold), Lora (Bold), Manrope (Bold, SemiBold), Merriweather (Bold), Metropolis (Bold), Montserrat (Bold, ExtraBold), Noto Serif (Regular), Patrick Hand (Regular), Playfair Display (Bold), Space Mono (Bold), The Godfather.
  - **Nepali Fonts (5)**: Biryani (Heavy Display Sans), Sagarmatha (Traditional Nepali Title), Mukta Nepali (Clean Reader), Sarala (Modern Geometric Devanagari), Karma (Elegant Literary Serif).
  - **FONT SANITIZATION NOTE**: `core/kinetic_text.py` automatically calls `sanitize_scene_text()` to clean script text before mapping characters to font render engines, stripping unsupported special symbols to completely prevent tofu glyphs (`□`) in rendered video frames.

Check if the following tools are installed. If any are missing, install them automatically (using `winget` on Windows, `brew` on macOS, or `pip` for Python packages):
- Node.js (LTS) & npm
- Python 3.10+ & pip
- Git
- FFmpeg (ensure `ffmpeg` and `ffprobe` are added to system PATH)
- yt-dlp (`pip install -U yt-dlp`)
- Faster-Whisper (`pip install faster-whisper`)

Verify each tool by printing its version before moving to Step 2. Output `DONE` when verified, then immediately trigger **Section 0 (Post-DONE Interactive Automation Protocol)**.

### 1.2 Step 2: Workspace Architecture & Directory Structure
Create the following folders in the active workspace root:
- `assets/voiceover/`
- `assets/screen-recordings/`
- `assets/cutouts/`
- `assets/sfx/`
- `assets/broll/`
- `skills/hybrid-tech-video-edit/`
- `scripts/`
- `remotion-studio/`
- `out/`

### 1.3 Step 3: Editing Style Rulebook (`skills/hybrid-tech-video-edit/SKILL.md`)
- **Core Rule**: Never mix light (Mode A) and dark (Mode B) themes inside the same frame. Always use clean slide or masked transitions between modes.
- **Mode A (Monochrome Editorial Motion Graphics)** — Hooks, intros, concept explanations, workflow diagrams, outros (`#F4F4F6` to `#FFFFFF`, `#111111` text, `#D8D8DC` background keywords).
- **Mode B (Gamified Tech-Documentary)** — Live tests, screen recordings, comparisons, data stats, verdicts (`#0F172A` / `#13203E`, `#F5C542` gold, `#FFFFFF`, `#DC2626` alert red).
- **Pacing, Readability & SFX Rules**: Visual change every 1.5–3.5s, 55–70% dark vignette behind text over video, max 2 UI overlays at once, mandatory SFX sync (`whoosh`, `pop`, `click`, `stamp_thud`, `scoreboard_flip`, `bass_riser`).

### 1.4 Step 4: Auto-Transcription & Alignment Pipeline (`scripts/transcribe.py`)
- Uses `faster-whisper` (`small` or `base`, `compute_type="int8"`) to transcribe the latest `.mp3`/`.wav` in `assets/voiceover/` with `word_timestamps=True` and export `remotion-studio/src/data/timeline.json` (`fps: 30`, `totalDurationInFrames`, `words`, `scenes`).

### 1.5 Step 5: Remotion Studio Initialization & Modular Component Architecture
- TypeScript Remotion project in `remotion-studio/` with `remotion.config.ts` (`concurrency: 2`, `jpegQuality: 80`), `YouTubeLong` (`1920x1080`, 30fps) & `YouTubeShorts` (`1080x1920`, 30fps), Mode A & Mode B components, and `src/MainVideo.tsx`.

### 1.6 Step 6: Pipeline Verification & Workflow Standard Operating Procedure
- Run `npx tsc --noEmit` inside `remotion-studio/`, create `README.md`, and summarize all created folders, files, and tool versions.

---

## 2. 13-Stage Universal AI Video Engine v6.0
1. `STAGE_0_INTERACTIVE_INTAKE_ASK_ONCE` (20-Topic Popup + Duration Popup)
2. `STAGE_0_5_ENV_AND_TOOL_HEALTH_CHECK`
3. `STAGE_1_DEEP_PRE_EDIT_VIDEO_CHECK_AND_REFERENCE_DNA`
4. `STAGE_2_SCRIPT_BEAT_AND_CUSTOM_GRAPHICS_MAPPING`
5. `STAGE_2_5_RETENTION_AND_HOOK_PSYCHOLOGY_AUDIT`
6. `STAGE_3_ASSET_AND_VOICEOVER_ENGINEERING`
7. `STAGE_4_SCENE_COMPOSITION_AND_DYNAMIC_GRAPHICS_RENDER`
8. `STAGE_4_5_CAMERA_COLOR_AND_STABILIZATION_PASS`
9. `STAGE_5_MULTITRACK_AUDIO_MASTERING` (`-14 LUFS`, `-18dB` sidechain ducking)
10. `STAGE_6_MULTI_PASS_SELF_HEALING_QC`
11. `STAGE_6_5_COPYRIGHT_AND_PLATFORM_COMPLIANCE_CHECK`
12. `STAGE_7_FINAL_EXPORT_AND_DELIVERY`
13. `STAGE_8_POST_EXPORT_PACKAGING_AND_METADATA`
