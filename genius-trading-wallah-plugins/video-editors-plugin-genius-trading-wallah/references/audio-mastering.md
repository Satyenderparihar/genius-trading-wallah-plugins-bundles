# Audio, Voiceover, Timing, SFX & BGM Mastering Playbook

Complete broadcast-quality audio workflow for all **Genius Trading Wallah** video-making & editing skills (AntiGem-ready, works on Android/Termux, Windows, macOS, and Linux).

## 1. Private Save-Once API Key Vault (Zero-Leak Rule)

- Store optional paid voice/AI keys **only** in `~/.gtw/credentials.json` (mode `0600` on Unix/Termux; user profile folder on Windows).
- **Never** hardcode, print, echo, paste into scripts, or commit API keys/tokens to any repository.
- Once saved, read silently and **never re-ask** the user. If missing, fall back cleanly to free providers below.

## 2. Humanized Voiceover Provider Chain (Interactive `ask_question` Popup)

Always offer an interactive `ask_question` selection popup when no provider is pre-selected, and pick the highest-quality available voice provider (never ship robotic flat audio):

| Priority | Provider | Best Hindi / English Voices | Cost / Notes |
| :---: | :--- | :--- | :--- |
| 1 | **Colab T4 GPU — `VoxCPM2` Studio Pro** *(Recommended Free Best)* | User's saved voice profile (`/sdcard/Download/my-voice-profile/`) + real emotion/style prompts (`48 kHz`, 30 languages incl. Hindi) | Free on Google Colab T4 via `colab-mcp`; Apache 2.0 (commercial-safe). Disconnect & delete runtime after finishing. |
| 2 | **Colab T4 GPU — `OmniVoice` Fast Long-Form** (`debpalash/VoiceStudio`) | User's saved voice profile (`24 kHz`, `num_step=48`, ~`4.5s/line`) | Free on Google Colab T4 via `colab-mcp`; best for 5–10+ min scripts. `k2-fsa/OmniVoice` weights are CC-BY-NC (non-commercial). |
| 3 | **Cartesia (`sonic-3`)** | User's cloned voice / expressive neural voices | Supports native millisecond `word_timestamps` via SSE. Requires key in vault. |
| 4 | **Google AI Studio** | Natural Hindi/Hinglish/English expressive speech | Use Chrome/`browser_*` MCP only if signed in; pick up `.wav` from Downloads. |
| 5 | **`edge-tts` (Free default)** | `hi-IN-MadhurNeural` (male), `hi-IN-SwaraNeural` (female), `en-US-ChristopherNeural`, `en-US-AriaNeural` | Free, zero key, emits WebVTT word cues. Retry up to 3× on transient network errors. |
| 6 | **`piper-tts` (Offline fallback)** | Local `.onnx` voice models | Works 100% offline when network is down. |

### Anti-Robotic & Pronunciation Rules
- **Phonetic Devanagari (Hindi TTS/Cloning):** Transliterate English tech words inside Hindi scripts into phonetic Devanagari (e.g., `Beta` -> `बीटा`, `AntiGem` -> `एंटीजेम`, `Android` -> `एंड्रॉइड`, `Update` -> `अपडेट`, `Features` -> `फ़ीचर्स`, `v3.0` -> `वर्ज़न तीन पॉइंट ज़ीरो`) so engines never slur or misread (`Beta` -> `बेटा`).
- Write spoken punctuation (`...` short beat, `—` emphasis, `?` rising hook, short 6–12 word sentences).
- Keep numbers, acronyms, and Hinglish loanwords easy to pronounce (avoid dense parentheticals in VO text).
- **Low-RAM / Android:** Never run `VoxCPM2` or `OmniVoice` locally on Termux/phone — run on Google Colab T4 via `colab-mcp`, transfer MP3 via `B64_START`/`B64_END` + `SHA256` verify, and **Disconnect and delete runtime** when done.
- Strip leading/trailing dead air before timing alignment.

## 3. Silence / Dead-Air Removal (Mode-Specific)

Measure level first with `volumedetect`, then detect silences:

```bash
ffmpeg -i raw_vo.wav -af volumedetect -f null -
ffmpeg -i raw_vo.wav -af "silencedetect=noise=-35dB:d=0.40" -f null -
```

| Mode | Silence Threshold | Min Silence | Keep Padding | Max Pause Target |
| :--- | :---: | :---: | :---: | :---: |
| **Shorts / Reels (9:16)** | `-33 dB` | `0.30 s` | `140 ms` | `<= 0.32 s` |
| **Tutorial / Explainer (16:9)** | `-35 dB` | `0.45 s` | `220 ms` | `<= 0.45 s` |
| **Documentary / Horror (16:9)** | `-38 dB` | `0.90 s` | `400 ms` | Keep intentional beats |

Quick single-pass VO tightening (only for voiceover tracks, never for music):
```bash
ffmpeg -y -i raw_vo.wav -af "silenceremove=start_periods=1:start_threshold=-38dB:stop_periods=-1:stop_duration=0.35:stop_threshold=-38dB" vo_tight.wav
```

## 4. Millisecond Word-Level Alignment Chain

1. **Primary (Desktop / Server):** `faster-whisper` (`compute_type="int8"`, CPU-safe on 8 GB RAM laptops).
2. **Fast Free Fallback:** `edge-tts --write-subtitles cues.vtt` WebVTT timing cues.
3. **Android / Termux Fallback:** `SpeechRecognition` or acoustic pause-energy DP splitting across sentence beats (never block on compiling `ctranslate2`).
4. **Rule:** Always generate `.ass` captions from real aligned timestamps so every word lands on time.

## 5. Audience Background Music (BGM) Control & Sidechain Ducking

Always respect explicit user choice before mixing music:
- **Option A — Bundled / Instrumental BGM:** Low-energy bed matched to mood (suspense, warm acoustic, corporate tech, epic drums).
- **Option B — Custom user track (`--bgm-audio`):** Loop cleanly with `-stream_loop -1` and fade in/out (`afade`).
- **Option C — Pure Voiceover (`--no-bgm`):** Skip BGM and master clean VO only.

### Exact Broadcast Voice + Sidechain-Ducked BGM Command (`-14 LUFS`, `-1.0 dBTP`)

```bash
# 1. Clean & compress voiceover
ffmpeg -y -i vo_tight.wav -af "highpass=f=80,lowpass=f=14000,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=10:release=120:makeup=2,aresample=48000" vo_clean.wav

# 2. Mix VO + sidechain-ducked BGM and normalize to -14 LUFS / -1.0 dBTP
ffmpeg -y -i vo_clean.wav -stream_loop -1 -i bgm.mp3 \
  -filter_complex "[1:a]volume=0.16,aresample=48000[bgm];[bgm][0:a]sidechaincompress=threshold=0.03:ratio=8:attack=25:release=400[ducked];[0:a][ducked]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.0:LRA=11[aout]" \
  -map "[aout]" -ar 48000 -c:a pcm_s16le mix_master.wav
```

- **Pure VO only (no BGM):**
```bash
ffmpeg -y -i vo_clean.wav -af "loudnorm=I=-14:TP=-1.0:LRA=11" -ar 48000 mix_master.wav
```

## 6. SFX Layering Guide

Place subtle, beat-locked SFX at `-10 dB` to `-16 dB` relative to VO peaks (never overpower speech):
- **Whoosh / Swipe:** scene transitions & whip pans (`0.08 s` before cut)
- **Pop / Tick:** bullet callouts, stat cards, pop-in props
- **Stamp / Thud / Bass Hit:** twist reveals, chapter titles, evidence-board pins
- **Riser:** `1.0–2.0 s` build-up before big reveal or cliffhanger (duck immediately at hit!)
- **Paper / Typewriter / Click:** documentary dates, quotes, archive headlines

## 7. Exact A/V Frame Lock & Loudness Verification

```bash
# Measure video & audio duration — target |video - audio| <= 0.05s
ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 final.mp4
ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 final.mp4

# Verify integrated loudness (-14 LUFS ± 1.0) and true peak (<= -1.0 dBTP)
ffmpeg -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 15
```

- If audio is longer than video by `> 0.05 s`, trim with `-af "atrim=0:<VIDEO_DUR>,apad=whole_dur=<VIDEO_DUR>"` or `-shortest` safely (after fading the last `0.4 s`).
- Always encode final MP4 audio as `AAC 192 kbps, 48 kHz, stereo` with `-movflags +faststart`.

## 8. Bundled Royalty-Free Audio Library (`assets/audio/`)

This plugin ships **28 studio SFX** (`camera`, `click`, `impact`, `pop`, `riser`, `ui`, `whoosh`) and **8 mood BGM beds** (`acoustic`, `documentary`, `mystery_ambient`, `tension_build`, `history_serious`, `action_drums`, `dark_synth`, `tech_modern`).

- Machine-readable index: `assets/audio/catalog.json`
- Query live via MCP tool: `gtw_vm_list_audio` / `gtw_ve_list_audio`.
