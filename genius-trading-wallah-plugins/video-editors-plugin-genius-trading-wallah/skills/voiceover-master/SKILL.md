---
name: voiceover-master
description: Generate high-retention Hindi/Hinglish voiceovers using an interactive selection menu: Google Colab T4 GPU voice cloning (VoxCPM2 48kHz Studio Pro with real emotion / OmniVoice 24kHz Fast Long-Form), Cartesia sonic-3, Google AI Studio, or free unlimited edge-tts fallback.
---

# Viral Voiceover Master Skill

Use this skill whenever generating Hindi/Hinglish voiceovers for Reels, Shorts, or Documentaries.

## 0. Mandatory Interactive Voice Engine Popup (`ask_question`)

Before generating any voiceover (unless the user already named a provider), **always show an interactive selection popup (`ask_question`)** so the user picks with one tap:

1. **`(Recommended) Colab T4 GPU — VoxCPM2 Studio Pro (48 kHz + Real Emotion + Cloned Voice, Free, Apache 2.0)`** — Best for Shorts, Reels & high-impact videos; real emotion/style prompts + broadcast EQ/compressor.
2. **`Colab T4 GPU — OmniVoice Fast Long-Form (24 kHz + Cloned Voice, Free, CC-BY-NC)`** — `debpalash/VoiceStudio` (`k2-fsa/OmniVoice`), ~4.5s/line; best for 5–10+ min scripts.
3. **`Cartesia sonic-3 (API Cloned Voice)`** — Paid key from `~/.gtw/credentials.json` or env (`CARTESIA_API_KEY`); native millisecond word timestamps.
4. **`Google AI Studio (Browser Session)`** — Free expressive speech via Chrome `browser_*` MCP if signed in.
5. **`edge-tts (Free Unlimited Neural)`** — `hi-IN-MadhurNeural` / `hi-IN-SwaraNeural`, zero GPU, WebVTT word cues.
6. **`Custom Recorded Audio`** — Use user's own `.wav` / `.mp3` / `.m4a` file.

## 1. Option A (Recommended Free Best): Google Colab T4 GPU — `openbmb/VoxCPM2` (48 kHz + Real Emotion, Apache 2.0)

> **Low-RAM / Android Rule**: Never run `VoxCPM2` or `OmniVoice` locally on Android/Termux or low-RAM laptops (causes OOM). Always execute on free **Google Colab T4 GPU** via `colab-mcp`.

- **Permanent Voice Profile Reuse**: Check `/sdcard/Download/my-voice-profile/` (`reference.wav` + `reference_text.txt` — pure single-take 24 kHz mono PCM16 WAV, no splice, no 1-pass `loudnorm`, no trailing `"हैं"`; updated locally from `my_voice_pro_energetic_voxcpm2.mp3` — never commit audio files to GitHub or Notes). Never ask the user to re-record unless they want a different tone/energy.
- **Phonetic Devanagari Rule (Zero Slurring)**: Inside Hindi scripts, transliterate English tech words into phonetic Devanagari before synthesis (e.g., `Beta` -> `बीटा`, `AntiGem` -> `एंटीजेम`, `Android` -> `एंड्रॉइड`, `Phone` -> `फ़ोन`, `Update` -> `अपडेट`, `Features` -> `फ़ीचर्स`, `Safe` -> `सेफ़`, `v3.0` -> `वर्ज़न तीन पॉइंट ज़ीरो`) to avoid mispronunciation (`Beta` -> `बेटा`).
- **Setup & Inference (Colab T4)**:
  - Install: `pip install -q voxcpm soundfile numpy`
  - Load: `VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)` (`sr=48000`, peak VRAM ~`5.12 GB`, commercial-safe Apache 2.0, 30 languages incl. Hindi).
  - Emotion/Style Prompting: prepend natural-language direction in parentheses right before text, e.g.:
    `"(energetic, excited, smiling, upbeat YouTube tech creator tone, punchy hook) <text>"`
  - Params: `reference_wav_path=ref_wav, cfg_value=2.0, inference_timesteps=10`.
- **Per-Chunk Silence Removal & Broadcast Mastering**:
  ```bash
  # Per-chunk trim + fade-in (+ 35ms numpy fade-out, tight 0.18s gap between lines)
  highpass=f=80,silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.025,areverse,silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.04,areverse,afade=t=in:st=0:d=0.02

  # Final broadcast mic chain -> 48 kHz mono MP3
  ffmpeg -y -i voxcpm2_joined.wav \
    -af "highpass=f=80,equalizer=f=180:t=q:w=1.2:g=1.8,equalizer=f=3800:t=q:w=1.5:g=2.5,acompressor=threshold=-20dB:ratio=2.8:attack=8:release=120:makeup=2.2,alimiter=limit=0.89" \
    -ar 48000 -ac 1 -c:a libmp3lame -b:a 192k voiceover_voxcpm2.mp3
  ```

## 2. Option B (Free Fast Long-Form): Google Colab T4 GPU — `OmniVoice` (`debpalash/VoiceStudio`, 24 kHz)

Best for 5–10+ minute scripts (fast ~`4.5s/line`, ~`2.1 GB` VRAM; note: `k2-fsa/OmniVoice` weights are CC-BY-NC non-commercial):
- Shallow clone `https://github.com/debpalash/VoiceStudio` on Colab; install `audioop-lts` (+ `defusedxml` if missing on Python 3.13).
- Load: `OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda", dtype=torch.float16, allow_tokenizer_fallback=True)`.
- Generate with `num_step=48, guidance_scale=2.2, denoise=True, postprocess_output=True, class_temperature=0.0` (does NOT support written emotion prompts; transfers reference-clip energy + `[laughter]`/`[sigh]`/`speed`).
- Clean each chunk with `highpass=f=75`, `silenceremove` (`-36dB`), `25ms` fade-in, `45ms` fade-out, `0.30s` gap, peak normalize to `0.89` (`-1 dB`).

### Reliable Colab <-> Phone Transfer & Runtime Cleanup
- **Upload reference**: Encode `reference.wav` as compact `48k` Opus base64 and assert exact `SHA256` on Colab before decoding.
- **Download output**: WebView blocks `google.colab.files.download()`. Print base64 between `B64_START` / `B64_END` markers with `SIZE` and `SHA256`, decode locally, and verify `SHA256` match.
- **Audio QA & Cleanup**: Listen-verify the final MP3 (`read_file` when supported), and **always Disconnect and delete runtime** immediately after saving outputs so GPU units are not wasted.

## 3. Option C: Cartesia `sonic-3` (Original Human Cloned Voice via API)
- **Voice ID**: `d76254b8-178a-4a36-8ce1-3f932acbefb5`
- **API Key**: Auto-lookup `CARTESIA_API_KEY` from environment or `~/.antigem/memory/` (never hardcode or print).
- **Generation Config**: `{"speed": 1.0, "volume": 1.0, "emotion": "excited"}`, `language: "hi"`.

### Preset A: Crazy Viral Reel Edition (Maximum Retention)
Best for fast-paced, high-energy Reels so viewers never skip:
```bash
ffmpeg -y -i voiceover_raw.wav \
  -af "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-42dB:stop_periods=-1:stop_duration=0.10:stop_threshold=-42dB,atempo=1.06,acompressor=threshold=-18dB:ratio=3:attack=5:release=50:makeup=2,bass=g=3:f=100,treble=g=3.5:f=5500,loudnorm=I=-13:TP=-1.0:LRA=9" \
  -c:a libmp3lame -b:a 192k voiceover_crazy.mp3
```

### Preset B: Studio Punchy Edition (Natural 1.0x Speed)
Best for clean, natural-speed explainers with tight pauses:
```bash
ffmpeg -y -i voiceover_raw.wav \
  -af "silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB:stop_periods=-1:stop_duration=0.18:stop_threshold=-45dB,bass=g=2.5:f=110,treble=g=2.5:f=5000,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -c:a libmp3lame -b:a 192k voiceover_upgraded.mp3
```

## 4. Free Unlimited Fallback: `edge-tts`
```bash
edge-tts --voice hi-IN-MadhurNeural --rate="+10%" --pitch="+4Hz" -f script.txt --write-media voiceover_edge_raw.mp3
ffmpeg -y -i voiceover_edge_raw.mp3 \
  -af "silenceremove=start_periods=1:start_silence=0.08:start_threshold=-50dB,bass=g=2:f=110,treble=g=2:f=5000,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -c:a libmp3lame -b:a 192k voiceover_edge.mp3
```

---

## ⚡ Autopilot & Self-Healing Protocol (v2.0)

1. **Zero-Friction & 1-Click Choices**: Use `ask_question` whenever the user needs to pick a preset, style, aspect ratio, or voice so they never have to type manually.
2. **Silent Self-Healing**: Never stop on environment, path, font, or missing-dependency errors. Automatically resolve `ffmpeg` (`shutil.which("ffmpeg")` or `%USERPROFILE%\.local\bin\ffmpeg.EXE`), use `python` on Windows with `pathlib` / `tempfile.gettempdir()`, fall back to `edge-tts` or system fonts if needed, patch any failing script in place, and re-run automatically.
3. **Fast End-to-End Execution**: Once inputs are clear, run the full pipeline automatically without unnecessary pauses or confirmations.
4. **Clean Storage & Links**: Save all outputs inside `D:\Antigravity\<project_name>\` on Windows and return clickable `file:///` links to every final file.

## Usage Examples (English & Hindi)
- **English:** "Run voiceover master for me"
- **Hindi / Hinglish:** "Mere liye voiceover master chalao"


---

## 🔄 Auto-Sync & Unified Video Pipeline
- **Future Auto-Update**: Whenever this skill runs, automatically sync latest rules from `git pull origin master` (or remote GitHub `master`) so all Audio Mix (`-14 LUFS`, `silenceremove`), `faster-whisper` sync, `9:16` Reels export, aur `antigem_plugins` 2D/3D standards stay up to date without manual intervention.
