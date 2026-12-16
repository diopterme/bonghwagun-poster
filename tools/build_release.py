"""그림 목록과 그림 파일을 검사한 뒤, 도우미(스킬) 파일을 Claude 올리기용 zip으로 묶어 release/에 만든다.

사용: python3 tools/build_release.py
그림을 더하거나 고친 뒤, GitHub에 올리기 전에 실행한다(docs/그림_추가.md).

- bonghwagun-poster-claude.zip : 맨 위에 bonghwagun-poster/ 폴더
Finder 압축은 __MACOSX·.DS_Store가 섞여 업로드 실패 원인이 되므로 이 스크립트로만 만든다.
"""
import re
import zipfile
from pathlib import Path

NAME = "bonghwagun-poster"
ROOT = Path(__file__).resolve().parent.parent / "skills" / NAME
INCLUDE = ["SKILL.md", "assets", "references", "scripts"]
SKIP = {".DS_Store", "__pycache__"}
MAX_SVG_KB = 500  # 이보다 크면 AI가 읽을 때 사용 한도를 크게 쓰고 포스터 파일도 무거워진다
EXTERNAL_REF = re.compile(r"""(?:href|src)\s*=\s*["'](?![#]|data:)""")


def check_assets():
    """목록(catalog.md)과 그림 파일이 맞는지, 그림이 따로 쓰기에 안전한지 본다."""
    assets = ROOT / "assets"
    listed = set(re.findall(r"^\|\s*((?:common|characters)/[^|\s]+\.svg)", (assets / "catalog.md").read_text(encoding="utf-8"), re.M))
    files = {p.relative_to(assets).as_posix() for p in assets.rglob("*.svg")}
    errors = [f"목록에만 있고 파일이 없음: {f}" for f in sorted(listed - files)]
    errors += [f"파일만 있고 목록에 없음: {f}" for f in sorted(files - listed)]
    for f in sorted(files):
        path = assets / f
        text = path.read_text(encoding="utf-8")
        if path.stat().st_size > MAX_SVG_KB * 1024:
            errors.append(f"{f}: {path.stat().st_size // 1024}KB — {MAX_SVG_KB}KB 이하로 줄일 것(안에 든 사진 해상도 낮추기)")
        if "<text" in text:
            errors.append(f"{f}: 글자가 글씨체에 기대고 있음 — 일러스트레이터에서 '윤곽선 만들기' 후 다시 저장")
        if EXTERNAL_REF.search(text):
            errors.append(f"{f}: 바깥 파일을 가리킴 — 저장할 때 이미지 '포함(Embed)'으로")
    if errors:
        raise SystemExit("그림 검사 실패:\n  " + "\n  ".join(errors))
    print(f"그림 검사 통과: {len(files)}개")


def skill_files():
    for item in INCLUDE:
        path = ROOT / item
        if not path.exists():
            raise SystemExit(f"없음: {path}")
        files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
        for f in files:
            if not SKIP.intersection(f.relative_to(ROOT).parts):
                yield f


def build(zip_path, prefix):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in skill_files():
            z.write(f, prefix + f.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
    assert prefix + "SKILL.md" in names, f"{zip_path}: SKILL.md 위치가 틀림"
    print(f"{zip_path.name}: 파일 {len(names)}개, {zip_path.stat().st_size // 1024}KB")


def main():
    check_assets()
    out = ROOT.parent.parent / "release"
    out.mkdir(exist_ok=True)
    build(out / f"{NAME}-claude.zip", f"{NAME}/")


if __name__ == "__main__":
    main()
