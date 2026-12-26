import subprocess
import sys
from pathlib import Path


def extract_qc_frames(video_path: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    probe = subprocess.run(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(video_path),
        ],
        capture_output=True, text=True, check=True,
    )
    duration = float(probe.stdout.strip())
    timestamps = [
        ("01_start.png", min(0.5, max(0.0, duration - 0.1))),
        ("02_q1.png", duration * 0.25),
        ("03_mid.png", duration * 0.50),
        ("04_q3.png", duration * 0.75),
        ("05_end.png", max(0.0, duration - 2.0)),
    ]
    for name, ts in timestamps:
        target = out_dir / name
        subprocess.run(
            ["ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", str(video_path), "-frames:v", "1", str(target)],
            capture_output=True, check=True,
        )
        print(f"Saved QC frame: {target}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/qc_check.py out/final.mp4")
        sys.exit(1)
    extract_qc_frames(Path(sys.argv[1]), Path("out/qc_frames"))
