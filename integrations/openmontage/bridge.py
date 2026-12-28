#!/usr/bin/env python3
"""Bridge the existing Thi Su Hùng Ca workflow to a separate OpenMontage checkout.

No network calls for speech, no paid generation, no publishing, and no secret storage.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROFILE = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))


def run(cmd: list[str], cwd: Path | None = None, capture: bool = False) -> str:
    r = subprocess.run(cmd, cwd=cwd, check=True, text=True, capture_output=capture)
    return r.stdout.strip() if capture else ""


def check_revision(checkout: Path) -> None:
    if (checkout / ".git").exists():
        actual = run(["git", "rev-parse", "HEAD"], checkout, capture=True)
    else:
        marker = checkout / ".thisuhungca-openmontage-revision"
        if not marker.is_file() or not (checkout / "AGENT_GUIDE.md").is_file():
            raise ValueError(f"Not an OpenMontage checkout or bridge-installed archive: {checkout}")
        actual = marker.read_text(encoding="utf-8").strip()
    if actual != PROFILE["revision"]:
        raise ValueError(f"OpenMontage revision {actual} differs from pinned {PROFILE['revision']}; use a separate checkout.")


def link_skills(checkout: Path, source: Path = ROOT / ".claude" / "skills") -> None:
    target = checkout / ".agents" / "skills"
    # Validate every source and destination before creating any links.
    links = [(source / name, target / name) for name in PROFILE["skills"]]
    for src, dst in links:
        if not (src / "SKILL.md").is_file() and src.name != "shared":
            raise ValueError(f"Missing skill: {src}")
        if not src.is_dir():
            raise ValueError(f"Missing shared directory: {src}")
        if (dst.exists() or dst.is_symlink()) and dst.resolve() != src.resolve():
            raise ValueError(f"Refusing to overwrite an existing OpenMontage skill: {dst}")
    target.mkdir(parents=True, exist_ok=True)
    for src, dst in links:
        if not dst.is_symlink() and not dst.exists():
            dst.symlink_to(src.resolve(), target_is_directory=True)


def install_archive(archive: Path, checkout: Path) -> None:
    """Install the exact source archive downloaded from GitHub with verified TLS."""
    with tempfile.TemporaryDirectory(prefix="openmontage-extract-", dir=checkout.parent) as tmp:
        target = Path(tmp)
        with tarfile.open(archive, "r:gz") as tar:
            tar.extractall(target, filter="data")
        expected = target / f"OpenMontage-{PROFILE['revision']}"
        if not (expected / "AGENT_GUIDE.md").is_file() or not (expected / "tools/audio/elevenlabs_tts.py").is_file():
            raise ValueError("Invalid OpenMontage source archive or wrong revision")
        (expected / ".thisuhungca-openmontage-revision").write_text(PROFILE["revision"] + "\n", encoding="utf-8")
        expected.rename(checkout)


def setup(checkout: Path, install: bool, archive: bool = False) -> None:
    if checkout == ROOT or ROOT in checkout.parents:
        raise ValueError("Keep the AGPL OpenMontage checkout outside thisuhungca.")
    if not checkout.exists():
        checkout.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="openmontage-", dir=checkout.parent) as tmp:
            if archive:
                tar_path = Path(tmp) / "source.tar.gz"
                url = f"https://codeload.github.com/OpenMontageInc/OpenMontage/tar.gz/{PROFILE['revision']}"
                run(["curl", "--fail", "--location", "--silent", "--show-error", "--max-time", "180", "--output", str(tar_path), url])
                install_archive(tar_path, checkout)
            else:
                repo = Path(tmp) / "repo"
                run(["git", "init", str(repo)])
                run(["git", "remote", "add", "origin", PROFILE["repository_url"]], repo)
                run(["git", "fetch", "--depth", "1", "origin", PROFILE["revision"]], repo)
                run(["git", "checkout", "--detach", "FETCH_HEAD"], repo)
                check_revision(repo)
                repo.rename(checkout)
    check_revision(checkout)
    link_skills(checkout)
    if install:
        run(["make", "setup"], checkout)
    print(f"OpenMontage: {checkout}\nRevision: {PROFILE['revision']}\nLinked {len(PROFILE['skills'])} channel skills.")
    print("Set ELEVENLABS_API_KEY via the environment or OpenMontage's ignored .env; never commit it.")


def doctor(checkout: Path, preflight: bool) -> None:
    check_revision(checkout)
    for exe in ("python3", "git", "node", "npm", "ffmpeg", "ffprobe", "make"):
        print(f"{exe}: {'available' if shutil.which(exe) else 'missing'}")
    for name in PROFILE["skills"]:
        linked = checkout / ".agents" / "skills" / name
        expected = ROOT / ".claude" / "skills" / name
        print(f"skill {name}: {'linked' if linked.is_dir() and linked.resolve() == expected.resolve() else 'not linked'}")
    # Do not read, print, or copy any credential.
    print(f"ELEVENLABS_API_KEY in environment: {'present' if os.getenv('ELEVENLABS_API_KEY') else 'not present'}")
    print(f"OpenMontage .env file: {'exists (values not inspected)' if (checkout / '.env').is_file() else 'absent'}")
    if preflight:
        py = checkout / ".venv" / "bin" / "python"
        if not py.is_file():
            raise ValueError("OpenMontage .venv missing; run setup --install first.")
        run([str(py), "-c", "import json; from tools.tool_registry import registry; registry.discover(); print(json.dumps(registry.provider_menu_summary(), indent=2))"], checkout)


def episode_path(value: str) -> Path:
    episode = (ROOT / value).resolve()
    if ROOT not in episode.parents or not (episode / "kich-ban.md").is_file():
        raise ValueError("Episode must be inside thisuhungca and have a kich-ban.md.")
    return episode


def brief(episode: Path) -> str:
    voice = PROFILE["voice"]
    return f"""Đọc AGENT_GUIDE.md của OpenMontage và .agents/skills/video-poem-commentary/SKILL.md.
Đọc nguyên văn kịch bản {episode / 'kich-ban.md'} và backlog của series; không tự sửa lời đã chốt.
Sử dụng pipeline cinematic; đề xuất và giải thích HyperFrames (khuyến nghị vì engine tranh/three.js hiện có) so với Remotion, khóa render_runtime=hyperframes và composition_mode=atelier sau khi duyệt.
Video dọc 9:16, nháp 540x960, bản cuối 1080x1920. Giữ nguyên tl.py, canh.py, am.py và dung.py của kênh làm engine bình thơ; OpenMontage quản lý stage, quyết định, chi phí, Backlot và checkpoint. Không thay bằng template có sẵn.
Preflight trước khi sản xuất. Chưa duyệt lời thì dừng ở kịch bản. Giọng: tool elevenlabs_tts trực tiếp, model {voice['model_id']}, language_code=vi, with_timestamps=true, output_format=mp3_44100_128; không dùng fallback hay model khác nếu chưa hỏi. Giọng bình: {voice['roles']['binh']}; xướng: {voice['roles']['tho']} (kiểm tra người dùng có muốn hai giọng khác nhau không). Nếu dùng audio gốc của kênh, không thu lại.
Trước mỗi lần thu, báo model, chi phí/credit và xin duyệt. Tạo hai bản đọc riêng cho mỗi vai sau khi được duyệt; không tự retry. Lưu audio và .mp3.alignment.json vào projects/<id>/assets/audio/ của OpenMontage, sau đó dùng bridge.py import-voice để nhập ứng viên về tập; người dùng nghe và chọn rồi mới dùng select-voice.
Mọi cảnh dùng tranh cùng bảng màu, chỉ code hóa chuyển động, chữ và VFX. Nhạc dùng tài nguyên người dùng cung cấp/được cấp phép hoặc sáng tác mới; không tự chọn nhạc có bản quyền.
Đưa người dùng duyệt bảng cảnh, giọng, từng ảnh và ảnh so/từng cảnh, rồi phim nháp. Kiểm dung.py soi, soat, nghe, kiểm vùng an toàn, nhịp và mốc chữ; giọng bình và thơ đã duyệt mới render. Nếu dùng engine graphics-3d, chạy dung.py so trước khi xuất. Không render bản cuối hoặc đăng bài trước khi được duyệt. Không commit audio mp3, ảnh ứng viên, out/, .env hoặc dự án OpenMontage.
"""


def convert_words(payload: object) -> list[dict]:
    """Normalize OpenMontage's word/start/end into shared/scripts/moc.py's contract."""
    if isinstance(payload, dict):
        payload = payload.get("words", payload.get("word_timestamps"))
    if not isinstance(payload, list) or not payload:
        raise ValueError("Missing nonempty word timestamps in alignment JSON")
    result = []
    prev = -1.0
    for w in payload:
        if not isinstance(w, dict):
            raise ValueError("Invalid word entry")
        word = w.get("word", w.get("text"))
        start, end = w.get("start"), w.get("end")
        if not isinstance(word, str) or not word.strip() or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in (start, end)) or not (0 <= start <= end and start >= prev):
            raise ValueError(f"Invalid or nonmonotone word timestamp at index {len(result)}")
        result.append({"text": word, "type": "word", "start": start, "end": end})
        prev = start
    return result


def import_voice(episode: Path, role: str, variant: str, mp3: Path, alignment: Path | None) -> None:
    if not mp3.is_file() or mp3.suffix.lower() != ".mp3" or not mp3.stat().st_size:
        raise ValueError("Expected a nonempty MP3 from OpenMontage")
    alignment = alignment or mp3.with_name(mp3.name + ".alignment.json")
    words = convert_words(json.loads(alignment.read_text(encoding="utf-8")))
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(mp3)], capture=True))
    if not math.isfinite(dur) or dur <= 0 or max(w["end"] for w in words) > dur + 0.25:
        raise ValueError("Alignment exceeds the audio duration")
    folder = episode / "audio" / "candidates"
    folder.mkdir(parents=True, exist_ok=True)
    dst = folder / f"{role}-{variant}"
    if dst.with_suffix(".mp3").exists() or dst.with_suffix(".json").exists():
        raise ValueError(f"Candidate already exists: {dst}; choose another variant or archive it first.")
    shutil.copyfile(mp3, dst.with_suffix(".mp3"))
    dst.with_suffix(".json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    print(f"Candidate: {dst} (not selected), {len(words)} words, {dur:.2f}s")


def select_voice(episode: Path, role: str, variant: str, replace: bool) -> None:
    folder = episode / "audio"
    src = folder / "candidates" / f"{role}-{variant}"
    files = [(src.with_suffix(ext), folder / f"{role}{ext}") for ext in (".mp3", ".json")]
    if not all(s.is_file() for s, _ in files):
        raise ValueError(f"Candidate missing: {src}")
    if not replace and any(d.exists() for _, d in files):
        raise ValueError("Canonical voice exists; only use --replace after explicit approval.")
    for s, d in files:
        shutil.copyfile(s, d)
    print(f"Selected {role}-{variant}: {folder / role}.mp3/.json. Listen and verify before building timeline.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--openmontage", type=Path, default=ROOT.parent / "OpenMontage")
    sub = p.add_subparsers(dest="command", required=True)
    setup_p = sub.add_parser("setup")
    setup_p.add_argument("--install", action="store_true", help="Run upstream make setup after linking")
    setup_p.add_argument("--archive", action="store_true", help="Use pinned GitHub source archive instead of Git (TLS verification stays enabled)")
    doctor_p = sub.add_parser("doctor")
    doctor_p.add_argument("--preflight", action="store_true")
    brief_p = sub.add_parser("brief")
    brief_p.add_argument("episode")
    for name in ("import-voice", "select-voice"):
        voice_p = sub.add_parser(name)
        voice_p.add_argument("episode")
        voice_p.add_argument("--role", required=True, choices=("tho", "binh"))
        voice_p.add_argument("--variant", required=True, choices=("a", "b"))
        if name == "import-voice":
            voice_p.add_argument("--mp3", required=True, type=Path)
            voice_p.add_argument("--alignment", type=Path)
        else:
            voice_p.add_argument("--replace", action="store_true")
    a = p.parse_args()
    checkout = a.openmontage.resolve()
    if a.command == "setup":
        setup(checkout, a.install, a.archive)
    elif a.command == "doctor":
        doctor(checkout, a.preflight)
    elif a.command == "brief":
        print(brief(episode_path(a.episode)))
    elif a.command == "import-voice":
        import_voice(episode_path(a.episode), a.role, a.variant, a.mp3, a.alignment)
    else:
        select_voice(episode_path(a.episode), a.role, a.variant, a.replace)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"OpenMontage bridge: {exc}")
