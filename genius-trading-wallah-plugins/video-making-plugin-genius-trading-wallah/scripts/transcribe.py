import json
import math
from pathlib import Path
from faster_whisper import WhisperModel

FPS = 30
VOICEOVER_DIR = Path("assets/voiceover")
OUTPUT_JSON = Path("remotion-studio/src/data/timeline.json")


def find_latest_audio() -> Path:
    if not VOICEOVER_DIR.exists():
        raise FileNotFoundError(f"Missing folder: {VOICEOVER_DIR}")
    files = [
        p for p in VOICEOVER_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in {".mp3", ".wav", ".m4a"}
    ]
    if not files:
        raise FileNotFoundError(f"No .mp3 or .wav files found in {VOICEOVER_DIR}")
    return max(files, key=lambda p: p.stat().st_mtime)


def main() -> None:
    audio_path = find_latest_audio()
    print(f"Transcribing: {audio_path}")

    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(audio_path), word_timestamps=True)

    words = []
    for seg in segments:
        if not seg.words:
            continue
        for w in seg.words:
            token = (w.word or "").strip()
            if not token:
                continue
            words.append({
                "word": token,
                "startFrame": max(0, int(round(w.start * FPS))),
                "endFrame": max(1, int(round(w.end * FPS))),
            })

    total_frames = max(
        int(math.ceil((info.duration or 1.0) * FPS)),
        words[-1]["endFrame"] + 5 if words else FPS,
    )

    # Auto-chunk into 2.5s - 4.0s beats (75 - 120 frames)
    scenes = []
    chunk = []
    chunk_start = 0
    for w in words:
        if not chunk:
            chunk_start = w["startFrame"]
        chunk.append(w)
        duration = w["endFrame"] - chunk_start
        if duration >= 90:  # ~3.0s beat
            scenes.append({
                "startFrame": chunk_start,
                "endFrame": w["endFrame"],
                "mode": "A" if len(scenes) % 2 == 0 else "B",
                "component": "ThreeLayerTypography" if len(scenes) % 2 == 0 else "SurgicalScreenZoom",
                "cutoutPose": "pointing",
                "sfx": "whoosh",
                "text": " ".join(item["word"] for item in chunk),
            })
            chunk = []

    if chunk:
        scenes.append({
            "startFrame": chunk_start,
            "endFrame": chunk[-1]["endFrame"],
            "mode": "A" if len(scenes) % 2 == 0 else "B",
            "component": "ThreeLayerTypography",
            "cutoutPose": "smiling",
            "sfx": "pop",
            "text": " ".join(item["word"] for item in chunk),
        })

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "fps": FPS,
        "audioFile": audio_path.name,
        "totalDurationInFrames": total_frames,
        "words": words,
        "scenes": scenes,
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Exported timeline to {OUTPUT_JSON} ({len(words)} words, {len(scenes)} scenes, {total_frames} frames)")


if __name__ == "__main__":
    main()
