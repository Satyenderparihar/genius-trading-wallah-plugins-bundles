---
name: autonomous-video-production-playbook
description: Complete Master Setup Guide, Architectural Specifications, Operational Prompts, Google Colab MCP integration, and Premiere Pro post-processing workflow for the Automated Hybrid Tech Video Editing Pipeline (Remotion, Faster-Whisper, Edge-TTS, FFmpeg).
---

# Automated Hybrid Tech Video Editing Pipeline & Autonomous Production Playbook
Complete Master Setup Guide, Architectural Specifications, and Operational Prompts for Remotion, Faster-Whisper, and FFmpeg

## 1. Master Setup Guide
### 1.1 Step 1: Verify & Install Core Tools
Download & Setup Tools: Download and set up all the essential tools and dependencies required for professional AI video editing, including FFmpeg, Hyperframes, Remotion, Whisper, and any other relevant tools. First, check which tools are already installed. Do not download or reinstall anything that is already available. Download and properly configure only the missing tools. Verify that everything is installed and working correctly. Once all tools are successfully set up, simply reply DONE.

Check if the following tools are installed. If any are missing, install them automatically (use `winget` on Windows, `brew` on macOS, and `pip` for Python packages):
- Node.js (LTS) & npm
- Python 3.10+ & pip
- Git
- FFmpeg (ensure `ffmpeg` and `ffprobe` are in system PATH)
- yt-dlp (`pip install -U yt-dlp`)
- Faster-Whisper (`pip install faster-whisper`)

Verify each tool by printing its version before moving to Step 2.

*(Quick 1-click automation: run `setup-tools.bat` on Windows, `bash setup-tools.sh` on macOS/Linux/Termux, or `python scripts/install_tools.py`.)*

### 1.2 Step 2: Create Standardized Workspace Folder Structure
Create the following folders in the current workspace root:
- `assets/voiceover/` (Put `.mp3` or `.wav` voiceover files here)
- `assets/screen-recordings/` (Put `.mp4` screen recordings here)
- `assets/cutouts/` (Put 6–8 transparent PNG presenter poses here: `pointing.png`, `thinking.png`, `surprised.png`, `smiling.png`, `thumbs_up.png`, `warning.png`)
- `assets/sfx/` (Put `whoosh.mp3`, `pop.mp3`, `click.mp3`, `stamp_thud.mp3`, `scoreboard_flip.mp3`, `bass_riser.mp3`)
- `assets/broll/` (Optional B-roll clips)
- `skills/hybrid-tech-video-edit/` (Stores the editing rulebook `SKILL.md`)
- `scripts/` (Python automation & transcription scripts)
- `remotion-studio/` (Main Remotion video engine)
- `out/` (Final rendered `.mp4` videos)

### 1.3 Step 3: Create the Editing Skill Rulebook (`skills/hybrid-tech-video-edit/SKILL.md`)
Create `skills/hybrid-tech-video-edit/SKILL.md` with the following exact rules so future editing prompts automatically follow this dual-mode style:
- **Core Rule**: Never mix light (Mode A) and dark (Mode B) themes inside the same frame. Always use clean slide or masked transitions between modes.
- **Mode A (Monochrome Editorial Motion Graphics)** — Use for hooks, intros, concept explanations, workflow diagrams, and outros:
  - Palette: Studio off-white background (`#F4F4F6` to `#FFFFFF`) with soft horizon gradient, deep charcoal text (`#111111`), muted grey giant background keywords (`#D8D8DC`), selective brand icon colors.
  - 3-Layer Typography: Giant low-opacity uppercase sans-serif background word + bold condensed foreground (Inter Black / Montserrat ExtraBold) + italic serif connectors (Playfair Display Italic).
  - Components: 3D rounded glossy app icon tiles (`border-radius: 24px`, spring damping: 12, stiffness: 180), schematic timeline tracks (MG, V1, A1), workflow node diagrams (Input -> AI -> Output), bottom-center word-level pill captions.
- **Mode B (Gamified Tech-Documentary)** — Use for live tests, screen recordings, comparisons, data stats, and verdicts:
  - Palette: Deep Navy Blue (`#0F172A` and `#13203E`), Warm Gold (`#F5C542`), Crisp White (`#FFFFFF`), Alert Red (`#DC2626`).
  - Typography: Bold uppercase Montserrat ExtraBold headers + JetBrains Mono for timers, source pills, and ticket metadata.
  - Components:
    - `CutoutPresenter`: Transparent PNG presenter sliding into lower corner with drop shadow and spring physics synced to voiceover tone.
    - `MiniScoreboardHUD`: Persistent top-right compact HUD (`SIDE A | 0 - 0 | SIDE B`).
    - `FullScoreboardFlip`: Full-screen 3D flip-card scoreboard between rounds.
    - `BriefTicketCard`: Round-opening ticket (`ROUND X / N`) with barcode accent and typewriter text.
    - `SurgicalScreenZoom`: Smooth 2D/3D camera zoom on screen recordings with `#F5C542` bounding boxes, underline highlights, corner source pills (`OUR TEST`), and timer badges (`~37 SEC`).
    - `ComparisonProof`: Glowing gold vertical before/after wipe slider + macro zoom loupe box.
    - `VerdictStamp`: Angled rubber-stamp slam (`PASS / SEND TO CLIENT` in gold/navy or `FAIL / HUMAN NEEDED` in `#DC2626`).
    - `ProgressChecklist`: Top numbered progress bar (`01` to `05`) and animated takeaway checklist.
- **Pacing, Readability & SFX Rules**:
  - Trigger a visual change every 1.5 to 3.5 seconds. Never leave a screen recording static for more than 4 seconds.
  - Apply 55–70% dark vignette + subtle Gaussian blur behind text/cards over video.
  - Max 2 UI overlays on screen at once.
  - Mandatory SFX sync: `whoosh` (transitions/cards), `pop`/`click` (icons/highlights/ticks), `stamp_thud` (verdicts), `scoreboard_flip` (score updates), `bass_riser` (big reveals).

### 1.4 Step 4: Create the Auto-Transcription & Timeline Script (`scripts/transcribe.py`)
Write a Python script `scripts/transcribe.py` using `faster-whisper` (`small` or `base` model with `compute_type="int8"` for low RAM usage on CPU) that:
- Automatically finds the latest `.mp3` or `.wav` file inside `assets/voiceover/`.
- Transcribes it with `word_timestamps=True`.
- Exports a clean, Remotion-ready JSON file to `remotion-studio/src/data/timeline.json` containing:
  - `fps`: 30
  - `totalDurationInFrames`
  - `words`: array of `{ word, startFrame, endFrame }`
  - `scenes`: auto-chunked 2.5 to 4 second beats with default fields (`mode`, `component`, `cutoutPose`, `sfx`, `text`) ready for the AI agent to customize per video.

### 1.5 Step 5: Initialize Remotion Studio & Build Modular Components
Inside `remotion-studio/`:
- Initialize a clean TypeScript Remotion project (`npx create-video@latest` or manual `package.json` with `remotion`, `@remotion/cli`, `@remotion/google-fonts`, `@remotion/transitions`, `react`, `react-dom`, `typescript`).
- Configure `remotion.config.ts` with 8GB-RAM-safe defaults (`concurrency: 2`, `jpegQuality: 80`).
- Create two ready-to-render compositions in `src/Root.tsx`:
  - `YouTubeLong` (1920x1080, 30fps)
  - `YouTubeShorts` (1080x1920, 30fps)
- Build clean, reusable, zero-overlap React components in `src/components/`:
  - Mode A: `ModeABackground.tsx`, `ThreeLayerTypography.tsx`, `GlossyIconTile.tsx`, `WorkflowNodes.tsx`, `PillCaptions.tsx`
  - Mode B: `ModeBBackground.tsx`, `CutoutPresenter.tsx`, `MiniScoreboardHUD.tsx`, `FullScoreboardFlip.tsx`, `BriefTicketCard.tsx`, `SurgicalScreenZoom.tsx`, `ComparisonProof.tsx`, `VerdictStamp.tsx`, `ProgressChecklist.tsx`
- Build `src/MainVideo.tsx` that dynamically reads `src/data/timeline.json`, plays the voiceover from `public/` (or symlinked `assets/`), syncs SFX cues, switches cleanly between Mode A and Mode B, and renders word-level captions.

### 1.6 Step 6: Verify & Create Quick-Start Guide (`README.md`)
- Run a quick TypeScript check (`npx tsc --noEmit`) inside `remotion-studio/` to guarantee zero syntax or import errors.
- Create a `README.md` in the workspace root explaining the 3-step daily workflow:
  1. Drop voiceover into `assets/voiceover/` (and screen recordings/cutouts if any).
  2. Run `python scripts/transcribe.py` to generate `timeline.json`.
  3. Ask Antigravity: *"Read `skills/hybrid-tech-video-edit/SKILL.md` and `timeline.json`, map every scene to Mode A or Mode B, and render the final video to `out/final.mp4`."*
- Print a clear summary of all created folders, files, and installed tool versions.

---

## 2. Autonomous Production Playbook

### 2.1 System & Workspace Specifications
- **Target System**: Windows HP Laptop (8GB RAM, 512GB SSD)
- **Workspace Folder**: `C:\Users\Anil\Desktop\AI_Video_Studio`
- **Supported Formats**: 9:16 Vertical Reels/Shorts (`1080×1920`) & 16:9 YouTube (`1920×1080`) @ 30fps
- **Core Stack**: Remotion + React + TypeScript, Python 3.11+ (`.venv`), Faster-Whisper (`int8`), Edge TTS, FFmpeg
- **Safety Flags**: `--concurrency=2 --crf=20` (falls back to `--concurrency=1` if memory spikes)

### 2.2 Quick Start Guide (How to Use This Playbook)
1. **Create a Clean Workspace**: Make a new empty folder at `C:\Users\Anil\Desktop\AI_Video_Studio` and open it in Google Antigravity.
2. **Run Prompt 1 (One Time Only)**: Paste the One-Time Auto-Install & Self-Learning Prompt below. Approve any Windows admin/UAC prompt if requested. Wait until Antigravity finishes installing tools, building its permanent `SKILL.md` library, and confirms `STUDIO READY`.
3. **Create Videos Anytime with Prompt 2**: For every new video, open the same workspace, paste the Daily 1-Command Start Prompt, fill in your topic/format/language, and let the studio script, sync, edit, render, and QC-check the final MP4 automatically.
4. **Teach New Styles (Optional)**: Use Prompt 3 whenever you want the agent to study a reference video or GitHub repo and save its style as a reusable skill file inside `skills/`.

### 2.6 Operational Prompts

#### Prompt 1: One-Time Auto-Install & Self-Learning Prompt
Paste this entire prompt into Google Antigravity once inside your empty workspace to install every required tool, create reusable UI components, and build a permanent self-learning `SKILL.md` rulebook:

```text
You are an autonomous AI Video Engineering & Motion Graphics Agent running on a Windows HP laptop (8GB RAM, 512GB SSD). Your job is to transform this workspace (C:\Users\Anil\Desktop\AI_Video_Studio) into a permanent, self-contained, one-command Video Production Studio. Do NOT create any chai tapri story or single-topic template—build a reusable general-purpose system for any tech, AI, coding, explainer, documentary, or viral Shorts/Reels/YouTube topic.
Phase 1: System Audit & Auto-Install All Required Tools
Inspect what is already installed (node -v, npm -v, python --version, ffmpeg version, ffprobe -version, git --version).
Install ONLY missing tools cleanly (prefer official Windows installers / winget where available; if Windows UAC/admin approval is required, pause and tell me clearly before continuing): Node.js LTS + npm, Python 3.11+ (create a local .venv inside this workspace so system Python stays clean), FFmpeg & FFprobe (verify they are accessible on PATH), Git.
Inside this workspace, initialize a clean Remotion + React + TypeScript project following the current official Remotion documentation (do NOT hardcode stale version numbers). Also install useful lightweight packages: lucide-react (icons), @remotion/google-fonts (for crisp fonts like Montserrat, Inter, JetBrains Mono).
Inside .venv, install Python libraries for automated audio, sync, and media prep: faster-whisper (word-level transcription & exact timestamp sync; use small or base CPU int8 model tuned for 8GB RAM), edge-tts (fallback clear Hindi/English AI voiceover generator when no recorded audio file is provided), yt-dlp (optional utility for authorized/royalty-free media workflows), pillow, numpy.
For pure Hindi voiceovers, also install gTTS (pip install gTTS) to generate clean Hindi speech audio assets (gTTS(text=text, lang='hi')).
Verify every installed binary and library with quick version/import checks. Log exact versions inside SETUP_REPORT.md.
Phase 2: Self-Learn & Build Permanent SKILL.md Library
Read current official documentation / README patterns for Remotion, Faster-Whisper, and FFmpeg (only from verified official sources—never invent fake package names or URLs). Then create a permanent, modular skill system inside this workspace so you automatically follow these rules on every future video without needing me to repeat them:
Create folder skills/ and a master SKILL.md (plus .agent/rules/ or project instructions file if Antigravity reads it automatically) containing:
skills/editing-brain.md (Retention & Pacing Rules):
Instant hook in first 0.0s – 1.5s (zero empty top screen).
Visual beat change every 2.0s – 3.0s (no static hold longer than 3.5s).
Dynamic scene timing strictly driven by spoken keyword timestamps from timeline.json (never hardcoded guesses).
Support both 9:16 (1080x1920 Shorts/Reels) and 16:9 (1920x1080 YouTube) compositions automatically.
skills/captions-zero-bug.md (Clean Stylish Captions):
Token-by token rendering: trim every word and place each word in its own element inside a flex container with explicit gap (14px vertical / 10px horizontal) so two words can NEVER stick or merge together.
2–4 words per beat max, bold typography (Montserrat ExtraBold), subtle stroke/drop shadow, active keyword highlight in Warm Gold (#F5C542) or Neon Green (#22C55E).
Dedicated safe zone so captions NEVER overlap main visuals, logos, faces, or platform UI buttons.
skills/realistic-ui-kit.md (Reusable Motion-Graphics Components):
Build clean, reusable React/CSS 3D components inside src/components/: Realistic Code IDE / Terminal window (syntax-highlighted live typing + error-to-fix animation), Clean Glass UI / Comparison / Pricing / Metric Counter cards, Browser / Web-App mockup & Tilted 3D Phone CTA comment-scroll mockup, Animated timeline progress bar, chapter callouts, and stamp/verdict badges, Top-stage logo display slot (loads real PNG/SVG logos from assets/logos/ cleanly without distortion), Subtle procedural SFX cue triggers (whoosh, pop, click, thud, rise).
skills/hardware-8gb-safe.md (8GB RAM Protection):
Use lightweight CSS 3D perspective + SVG + Canvas animations (avoid heavy WebGL shaders that freeze 8GB RAM).
Always run npx tsc --noEmit before rendering.
Always render with --concurrency=2 --crf=20 (and fall back to --concurrency=1 if memory spikes).
Auto-generate lightweight procedural fallback .wav SFX cues via Python/FFmpeg inside assets/sfx/ so the pipeline never crashes when custom SFX files are missing.
Phase 3: Build One-Command Automation Pipeline
Create clean workspace folders and scripts:
Folders: assets/voiceover/, assets/logos/, assets/broll/, assets/sfx/, projects/, pipeline/, out/
pipeline/prepare_audio.py: Takes an input audio file (or generates one via edge-tts if only a script text is given), normalizes loudness with FFmpeg (loudnorm), trims awkward dead silences carefully, runs Faster-Whisper (int8, CPU-safe), and writes clean word-level timeline.json with zero merged tokens.
pipeline/qc_check.py: Uses FFmpeg to extract 5 key verification frames (0.5s, 25%, 50%, 75%, end-2s) from any rendered MP4 so layout, safe zones, and caption spacing can be verified.
```

#### Prompt 2: Daily 1-Command Start Prompt (One Topic = Full Video)
Once your studio reports `STUDIO READY`, paste this short prompt every time you want to produce a new video from scratch:

```text
Read SKILL.md, all files inside skills/, and WORKFLOW.md, then produce a complete finished video from scratch using our installed studio pipeline—zero shortcuts.
TOPIC: [ENTER YOUR TOPIC — e.g., "Top 5 Free AI Tools for Students"]
FORMAT: [9:16 Reel/Short OR 16:9 YouTube]
LANGUAGE: [Hinglish / Hindi / English]
TARGET LENGTH: [e.g., 45 seconds OR 5 minutes]
VOICEOVER: [Auto-generate via edge-tts OR use file inside assets/voiceover/]
CTA KEYWORD (optional): [e.g., AI / LINK / None]
Execute the full pipeline end-to-end:
Write a punchy, high-retention script tailored to the topic & length (natural spoken lines, numbers written in words for clear voiceover).
Run pipeline/prepare_audio.py to generate/process voiceover, normalize loudness, and build word-level timeline.json.
Create a dedicated folder projects/<topic-name>/ and build custom React/Remotion scenes using our src/components/ UI kit synced directly to timeline.json keyword timestamps (authentic logos/UI mockups, visual change every 2–3s, zero empty frames, zero static holds).
Apply clean token-spaced captions strictly inside safe zones + SFX cues + seamless end cut (audio_end + 0.15s).
Run npx tsc --noEmit and fix all errors.
Render the final video to out/<topic-name>.mp4 with --concurrency=2 --crf=20 (8GB RAM safe).
Run pipeline/qc_check.py to verify 5 preview frames, audio sync, duration, and zero merged captions. Fix any issue you catch and re-render only if needed.
Report the final MP4 path, duration, caption/title ideas, and QC result.
```

#### Prompt 3: Optional Style-Learning Prompt
Use this prompt whenever you want Antigravity to learn a new visual style from a reference video or GitHub repository and save it permanently inside your studio:

```text
Study the reference [paste GitHub URL or video path in assets/broll/], extract its core pacing, typography, color tokens, transitions, and layout rules, and save them as a new reusable skill file inside skills/<style-name>.md. Link it in SKILL.md so I can trigger it by name in future start prompts.
```

### 2.7 Pre-Run Checklist & Stability Tips (8GB RAM Safe)
Best practices for smooth renders:
- **Windows Admin Permissions**: Approve any UAC pop-up if `winget` installs Node.js, Python, or FFmpeg during Phase 1.
- **Voiceover Quality**: `edge-tts` is great for fast automated drafts; for the most natural voiceover, drop your recorded `.wav` or `.mp3` into `assets/voiceover/` and pass its filename in Prompt 2.
- **Free Memory Before Rendering**: Close Chrome, CapCut, or Premiere Pro during final exports so `--concurrency=2` runs smoothly without memory spikes.

### 2.3 Antigravity Tools & Workflows for Video Editors
Integrating Google Antigravity into your editing stack unlocks full end-to-end automation. Key specialized workflows and tool integrations include:
- **Automated Voiceover & Audio Alignment**: Generate high-quality voiceovers via Edge TTS or Cartesia TTS and perform zero-gap word-level audio alignment using python scripts like `pipeline/prepare_audio.py` or `core/align.py`.
- **Faster-Whisper Transcription Pipeline**: Extract precise word-level timestamps using `faster-whisper` (CPU-optimized with `int8` model) to automatically format Remotion-ready `timeline.json` files.
- **FFmpeg & Remotion Integration**: Programmatically build, review, and export motion graphics using Remotion compositions coupled with FFmpeg for loudness normalization (`loudnorm`), audio ducking, and quality check frame extraction.
- **Automated Scene & Asset Generation**: Connect directly to image generation models (such as Google Flow) to produce full-bleed scene backgrounds, isolated evidence cutouts with chroma keying (`core/key.py`), and rate-limited asset queues managed via `flow_guard.py`.

### 2.4 Recommended Free Audio, Video, and Image Resources
- **Audio Editing & Processing**: Audacity (audio cleanup & noise reduction), Tenacity, and Ocenaudio.
- **Free Stock Video Footage**: Pexels Video, Pixabay Videos, and Coverr.
- **Free Stock Images & Graphics**: Unsplash, Pexels, Pixabay, and Freepik.
- **Royalty-Free Audio & SFX**: Pixabay Audio, FreeSound.org, and Incompetech.
- **Open Source Video & Image Editors**: OBS Studio (screen recording), Blender, GIMP, and Kdenlive.

### 2.5 Google Colab MCP Server Integration for Cloud Rendering
> **CRITICAL NOTE**: Always include the Google Colab MCP server integration for faster cloud rendering and to prevent local laptop overheating during export tasks.

Connecting Google Antigravity to Google Colab via the official open-source `colab-mcp` server allows seamless remote cloud execution and GPU-accelerated rendering directly from your desktop interface:
1. **Install Browser Automation MCP Plugin**: Ensure the Browser Automation MCP plugin is installed and active in your Antigravity environment to manage automated browser sessions and authentication flow.
2. **Connect Official `colab-mcp` Server**: Add and configure the official open-source repository (`https://github.com/google-gemini/colab-mcp`) under your MCP configuration settings.
3. **Select & Verify GPU Instance**: Launch a new runtime, set the hardware accelerator to **NVIDIA T4 GPU**, and verify system specs (15 GB VRAM, 12.7 GB System RAM, 112.6 GB Cloud Disk).
4. **Troubleshooting & App-Restart Fix**: If the `colab-mcp` server or its 7 live tools do not immediately display under `Settings -> MCP Servers`, force-close and restart the Antigravity application once, then reopen and refresh the settings page.
5. **Verify Live MCP Tools**: Confirm that all 7 live MCP tools are active and ready for remote code execution, file transfer, and render management.

---

## 3. Premiere Pro Editor Timeline Workflow & Post-Render Post-Processing
Follow this structured post-processing workflow to import rendered Remotion MP4 assets into Adobe Premiere Pro for final mastering, professional color grading, audio sweetening, and multi-platform publishing.

### 3.1 Project Setup & Asset Import
- **Import Rendered MP4 Files**: Drag the exported MP4 videos from the `out/` directory into the Premiere Pro Project Panel.
- **Sequence Settings Matching**: Drag the main rendered clip onto the New Item icon to automatically match timeline frame rate (30fps) and sequence dimensions (`1920x1080` horizontal or `1080x1920` vertical).
- **Track Organization**: Maintain strict timeline discipline by separating video layers: `V1` for base Remotion MP4 render, `V2` for custom B-roll/graphics, `A1` for main dialog audio, and `A2`/`A3` for sound effects and background music track stems.

### 3.2 Professional Color Grading & Lumetri Color Preset Application
- **Lumetri Color Panel Adjustments**: Apply a subtle contrast curve, boost midtone clarity (+5 to +10), and adjust saturation (+5%) to make Mode A studio highlights and Mode B dark navy blues pop crisply.
- **Adjustment Layers**: Create a top-level Adjustment Layer spanning the full sequence duration to apply global LUTs or color space corrections uniformly without altering raw video clips.

### 3.3 Audio Sweetening, EQ & Essential Sound Processing
- **Essential Sound Panel Setup**: Tag dialog audio as Dialogue and apply Speech Clarity, Dynamics Compression, and Hard Limiter (`-1.5 dB` peak max).
- **Parametric Equalizer Tuning**: Cut low-end rumble below `80Hz` and apply a subtle high-shelf boost around `3.5kHz` for crisp vocal presence.
- **Audio Ducking**: Auto-duck background music track stems by `-18dB` whenever primary voiceover dialogue is active.

### 3.4 Motion Graphics Overlay Refinement & Fine-Tuning
- **MOGRTs & Graphics Overlay**: Layer Motion Graphics Templates (MOGRTs), animated callouts, lower thirds, or high-resolution overlays directly over `V2`/`V3` tracks.
- **Speed Ramping & Keyframing**: Use Time Remapping on secondary screen-recording inserts to add smooth speed ramps during prolonged UI demonstrations.

### 3.5 Final Multi-Format Export Queue
- **Export Profiles**: Send master timelines to Adobe Media Encoder for parallel queue rendering.
- **YouTube 16:9**: H.264 / HEVC, Target Bitrate 25–35 Mbps, VBR 2-Pass, `1920x1080` @ 30fps, AAC Audio @ 320 kbps.
- **Shorts / Reels 9:16**: H.264, Target Bitrate 15–20 Mbps, `1080x1920` @ 30fps, AAC Audio @ 320 kbps.
