"""HTML 안의 그림 경로를 파일 속 데이터(data URI)로 바꿔 HTML 한 파일로 만든다.

사용: python3 scripts/embed.py 작업본.html 결과.html

찾는 곳(차례대로): 작업본 HTML이 있는 폴더 → 이 도우미 폴더 → 지금 폴더.
인터넷 주소(http/https)와 이미 넣은 데이터(data:)는 건드리지 않는다.
넣지 못한 그림(못 찾은 파일, 넣을 수 없는 형식, 경로 적는 법이 틀린 것)은 모두 알리고 실패(1)로 끝낸다.
결과 파일에는 열 때 글·군 마크가 잘리거나 가려졌는지 검사하는 poster-check.js를 넣는다.

사진(jpg·png·webp)은 넣기 전에 인쇄에 맞게 자르고 줄인다(Pillow가 있을 때).
- <img src="사진.jpg" data-print="210x142" data-focus="50% 30%">
  data-print: 사진 칸의 인쇄 크기(가로x세로, mm). 이 비율로 자르고 300dpi 크기로 줄인다.
  data-focus: 자를 때 남길 곳(가로% 세로%). 얼굴·건물 쪽으로 둔다. 없으면 가운데.
- data-print가 없으면 자르지 않고, 긴 변만 A4 높이의 300dpi(3508px)로 줄인다.
- 원본이 목표보다 작으면 키우지 않는다.
"""
import base64
import io
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
MIME = {
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}
# 브라우저나 이 프로그램이 넣지 못하는 그림 형식. 남아 있으면 알린다
UNSUPPORTED = {".heic", ".heif", ".bmp", ".tif", ".tiff", ".avif"}
PHOTO = {".png", ".jpg", ".jpeg", ".webp"}  # gif는 움직이는 그림일 수 있어 그대로 둔다
DPI = 300  # 인쇄소 기준. 가까이서 봐도 자글자글하지 않다
JPEG_QUALITY = 85  # 눈으로 원본과 구분 안 되는 선
MM_PER_INCH = 25.4
A4_LONG_MM = 297
# src="…", href="…", xlink:href="…", CSS url(…)
PATTERN = re.compile(r"""(\b(?:src|href|xlink:href)\s*=\s*["']|url\(\s*["']?)([^"')\s]+)""", re.I)
IMG_TAG = re.compile(r"<img\b[^>]*>", re.I)
SRC_ATTR = re.compile(r"""(\bsrc\s*=\s*["'])([^"']+)""", re.I)
# 넣은 뒤 남은 경로를 찾는다. 따옴표 없는 값, url('빈칸 든 이름.png')까지 넓게 잡는다
ANY_REF = re.compile(r"""\b(?:src|href)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))|url\(\s*(?:"([^"]*)"|'([^']*)'|([^)]*?))\s*\)""", re.I)
CHECK_JS = Path(__file__).resolve().parent / "poster-check.js"
CHECK_TAG = re.compile(r'<script id="poster-check">.*?</script>\s*', re.S)
PRINT_ATTR = re.compile(r"""\bdata-print\s*=\s*["']\s*(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)""")
FOCUS_ATTR = re.compile(r"""\bdata-focus\s*=\s*["']\s*(\d+(?:\.\d+)?)%?\s+(\d+(?:\.\d+)?)%?""")


def find(ref, html_dir):
    for base in (html_dir, SKILL_DIR, Path.cwd()):
        path = (base / ref).resolve()
        if path.is_file():
            return path
    return None


def mm_to_px(mm):
    return round(mm / MM_PER_INCH * DPI)


def crop_to_ratio(im, ratio, focus):
    """CSS object-fit: cover + object-position과 같은 방식으로 자른다."""
    w, h = im.size
    fx, fy = focus
    if w / h > ratio:
        nw = round(h * ratio)
        left = round((w - nw) * fx)
        return im.crop((left, 0, left + nw, h))
    nh = round(w / ratio)
    top = round((h - nh) * fy)
    return im.crop((0, top, w, top + nh))


def shrink(path, box_mm, focus):
    """자르고 줄인 (mime, bytes). 더 커지면 원본을 돌려준다."""
    from PIL import Image, ImageOps

    with Image.open(path) as opened:
        # 색 정보(ICC)를 넘겨야 넓은 색 범위 사진(아이폰 등)이 탁해지지 않는다. CMYK 정보는 RGB로 바꾼 뒤 맞지 않아 버린다
        icc = opened.info.get("icc_profile") if opened.mode != "CMYK" else None
        im = ImageOps.exif_transpose(opened)  # 휴대폰 사진이 눕지 않게
        if box_mm:
            im = crop_to_ratio(im, box_mm[0] / box_mm[1], focus)
            limit = (mm_to_px(box_mm[0]), mm_to_px(box_mm[1]))
        else:
            limit = (mm_to_px(A4_LONG_MM),) * 2
        if im.width > limit[0] or im.height > limit[1]:
            im.thumbnail(limit, Image.LANCZOS)
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        buf = io.BytesIO()
        if has_alpha:
            im.save(buf, "PNG", optimize=True, icc_profile=icc)
            mime = "image/png"
        else:
            im.convert("RGB").save(buf, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True, icc_profile=icc)
            mime = "image/jpeg"
    data = buf.getvalue()
    original = path.read_bytes()
    if not box_mm and len(data) >= len(original):
        return MIME[path.suffix.lower()], original
    return mime, data


def encode(path, notes, box_mm=None, focus=(0.5, 0.5)):
    suffix = path.suffix.lower()
    if suffix not in PHOTO:
        return MIME[suffix], path.read_bytes()
    try:
        import PIL  # noqa: F401
    except ImportError:
        notes.add("사진 처리 프로그램(Pillow)이 없어 사진을 원본 그대로 넣었습니다. 파일이 클 수 있습니다.")
        return MIME[suffix], path.read_bytes()
    try:
        return shrink(path, box_mm, focus)
    except Exception as e:  # 깨진 사진이어도 포스터는 만든다
        notes.add(f"{path.name}: 사진을 줄이지 못해 원본을 넣었습니다 ({e})")
        return MIME[suffix], path.read_bytes()


def data_uri(mime, data):
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def read_box(tag):
    m = PRINT_ATTR.search(tag)
    if not m:
        return None
    w, h = float(m.group(1)), float(m.group(2))
    return (w, h) if w > 0 and h > 0 else None


def read_focus(tag):
    m = FOCUS_ATTR.search(tag)
    if not m:
        return (0.5, 0.5)
    return tuple(min(max(float(v) / 100, 0.0), 1.0) for v in m.groups())


def embed(html, html_dir):
    missing, notes = [], set()

    def is_local(ref):
        return not ref.startswith(("http:", "https:", "data:", "#"))

    def replace_img(m):
        tag = m.group(0)
        src = SRC_ATTR.search(tag)
        if not src or not is_local(src.group(2)) or Path(src.group(2)).suffix.lower() not in PHOTO:
            return tag
        path = find(src.group(2), html_dir)
        if path is None:
            return tag  # 아래 replace에서 못 찾은 파일로 기록된다
        uri = data_uri(*encode(path, notes, read_box(tag), read_focus(tag)))
        return tag[:src.start(2)] + uri + tag[src.end(2):]

    def replace(m):
        prefix, ref = m.group(1), m.group(2)
        if MIME.get(Path(ref.split("?")[0]).suffix.lower()) is None or not is_local(ref):
            return m.group(0)
        path = find(ref, html_dir)
        if path is None:
            missing.append(ref)
            return m.group(0)
        return prefix + data_uri(*encode(path, notes))

    html = PATTERN.sub(replace, IMG_TAG.sub(replace_img, html))
    return html, missing, sorted(notes), leftovers(html, missing)


def leftovers(html, missing):
    """파일 속으로 들어가지 못하고 경로로 남은 그림."""
    out = []
    for m in ANY_REF.finditer(html):
        ref = next(g for g in m.groups() if g is not None).strip()
        suffix = Path(ref.split("?")[0]).suffix.lower()
        if ref.startswith(("http:", "https:", "data:", "#")) or ref in missing or ref in out:
            continue
        if suffix in UNSUPPORTED or suffix in MIME:
            out.append(ref)
    return out


def add_check(html):
    tag = f'<script id="poster-check">\n{CHECK_JS.read_text(encoding="utf-8")}</script>\n'
    html = CHECK_TAG.sub("", html)
    at = html.lower().rfind("</body>")
    return html + tag if at < 0 else html[:at] + tag + html[at:]


def main(src, out):
    src_path = Path(src)
    try:
        html = src_path.read_text(encoding="utf-8")
    except OSError as e:
        sys.exit(f"작업본을 읽지 못했습니다: {e}")
    result, missing, notes, skipped = embed(html, src_path.resolve().parent)
    Path(out).write_text(add_check(result), encoding="utf-8")
    size_kb = Path(out).stat().st_size // 1024
    print(f"완성: {out} ({size_kb}KB)")
    for note in notes:
        print(f"알림: {note}")
    if missing:
        print("못 찾은 파일 (경로를 고쳐 다시 실행하세요):")
        for ref in sorted(set(missing)):
            print(f"  - {ref}")
    if skipped:
        print("못 넣은 그림 (HEIC·BMP 등은 JPG·PNG로 바꾸고, 나머지는 src=\"경로\"처럼 따옴표 안에 소문자로, 이름의 빈칸은 없애 다시 실행하세요):")
        for ref in skipped:
            print(f"  - {ref}")
    if missing or skipped:
        sys.exit(1)


def _selftest():
    html = '<img src="assets/common/mark.svg"><img src="https://x/y.png"><div style="background:url(nope.png)"></div>'
    result, missing, _, skipped = embed(html, SKILL_DIR)
    assert 'src="data:image/svg+xml;base64,' in result
    assert 'src="https://x/y.png"' in result
    assert missing == ["nope.png"] and skipped == []
    odd = '<IMG SRC="assets/common/mark.svg"><img src=assets/common/mark.svg><img src="a.heic"><i style="background:url(\'a b.png\')"></i>'
    result, missing, _, skipped = embed(odd, SKILL_DIR)
    assert result.startswith('<IMG SRC="data:') and missing == []
    assert skipped == ["assets/common/mark.svg", "a.heic", "a b.png"], skipped
    once = add_check(add_check("<body></body>"))
    assert once.count('id="poster-check"') == 1 and once.endswith("</body>")
    assert read_box('<img data-print="210x142">') == (210.0, 142.0)
    assert read_focus('<img data-focus="20% 150%">') == (0.2, 1.0)
    try:
        from PIL import Image
    except ImportError:
        print("selftest OK (Pillow 없음: 사진 줄이기 검사는 건너뜀)")
        return
    im = crop_to_ratio(Image.new("RGB", (4000, 1000)), 2.0, (1.0, 0.5))
    assert im.size == (2000, 1000)
    print("selftest OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        _selftest()
    elif len(sys.argv) == 3:
        main(sys.argv[1], sys.argv[2])
    else:
        sys.exit(__doc__)
