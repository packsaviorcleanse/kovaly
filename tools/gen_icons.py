# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""把 RemixIcon 的 SVG 预渲染成界面用的 PNG（构建期工具，运行时不需要）。

为什么这么做：
- Tkinter 只认 PNG/GIF，不认 SVG，运行时也没法解析 <path>；
- 用 Edge 的 headless 截图把 24x24 的矢量图渲染成 192px，再缩成 96px 存起来，
  运行时按尺寸缩放 + 染色（见 icons.py），既能清晰显示也不用打包任何 SVG 库。

用法（需要本机有 Microsoft Edge）：
    .venv\\Scripts\\python.exe tools/gen_icons.py
    .venv\\Scripts\\python.exe tools/gen_icons.py --svg-dir "D:\\桌面\\RemixIcon_Svg_v4.9.1"

产物：assets/icons/<名字>.png（白色 + alpha 蒙版，96x96）
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "icons"
DEFAULT_SVG_DIR = Path(r"D:\桌面\RemixIcon_Svg_v4.9.1")
RENDER = 192          # Edge 渲染尺寸
STORE = 96            # 存盘尺寸（2 倍于最大展示尺寸 48）

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]

# 界面用到的图标：名字 → RemixIcon 相对路径（line 风格，细线）
ICONS: dict[str, str] = {
    "play": r"Media\play-circle-line",
    "stop": r"Media\stop-circle-line",
    "save": r"Device\save-3-line",
    "account": r"User & Faces\account-circle-line",
    "spark": r"Weather\sparkling-line",
    "folder": r"Document\folder-open-line",
    "qr": r"Device\qr-scan-line",
    "global": r"Business\global-line",
    "clipboard": r"Document\clipboard-line",
    "send": r"Business\send-plane-line",
    "delete": r"System\delete-bin-6-line",
    "refresh": r"System\refresh-line",
    "back": r"Arrows\arrow-go-back-line",
    "question": r"System\question-line",
    "image": r"Document\file-image-line",
    "settings": r"System\settings-3-line",
    "quill": r"Design\quill-pen-line",
    "terminal": r"Development\terminal-box-line",
    "book": r"Document\book-open-line",
    "chart": r"Business\line-chart-line",
    "chat": r"Communication\chat-3-line",
    "reply": r"Business\reply-line",
    "robot": r"User & Faces\robot-2-line",
    "eye": r"System\eye-line",
}


def find_edge() -> Path:
    for p in EDGE_CANDIDATES:
        if p.is_file():
            return p
    raise SystemExit("没找到 Microsoft Edge，装一个或者改 EDGE_CANDIDATES")


def render_svg(edge: Path, svg: Path, out_png: Path, profile: Path) -> Image.Image:
    html = (
        '<html><body style="margin:0;padding:0;background:transparent;overflow:hidden">'
        f'<img src="{svg.as_uri()}" style="display:block;width:{RENDER}px;height:{RENDER}px">'
        "</body></html>"
    )
    page = out_png.with_suffix(".html")
    page.write_text(html, encoding="utf-8")
    if out_png.exists():
        out_png.unlink()
    subprocess.run(
        [
            str(edge),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--user-data-dir={profile}",
            "--default-background-color=00000000",
            f"--window-size={RENDER},{RENDER}",
            f"--screenshot={out_png}",
            page.as_uri(),
        ],
        capture_output=True,
        timeout=60,
    )
    if not out_png.exists():
        raise RuntimeError(f"截图没生成：{svg.name}")
    img = Image.open(out_png).convert("RGBA")
    if img.size != (RENDER, RENDER):
        raise RuntimeError(f"截图尺寸不对：{img.size}")
    return img


def to_white_alpha(img: Image.Image) -> Image.Image:
    """黑图标 → 白色 + alpha 蒙版（运行时按颜色重新染色）。"""
    alpha = img.getchannel("A")
    white = Image.new("RGBA", img.size, (255, 255, 255, 255))
    white.putalpha(alpha)
    return white.resize((STORE, STORE), Image.LANCZOS)


def main() -> int:
    ap = argparse.ArgumentParser(description="渲染 RemixIcon 图标")
    ap.add_argument("--svg-dir", default=str(DEFAULT_SVG_DIR))
    args = ap.parse_args()

    svg_dir = Path(args.svg_dir)
    if not svg_dir.is_dir():
        raise SystemExit(f"SVG 目录不存在：{svg_dir}")
    edge = find_edge()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    missing = [n for n, rel in ICONS.items() if not (svg_dir / f"{rel}.svg").is_file()]
    if missing:
        raise SystemExit(f"以下图标找不到：{', '.join(missing)}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        profile = tmp_dir / "profile"
        shot = tmp_dir / "shot.png"
        for i, (name, rel) in enumerate(sorted(ICONS.items()), 1):
            svg = svg_dir / f"{rel}.svg"
            img = render_svg(edge, svg, shot, profile)
            out = OUT_DIR / f"{name}.png"
            to_white_alpha(img).save(out, optimize=True)
            print(f"[{i:2}/{len(ICONS)}] {name:<10} {rel:<40} → {out.relative_to(ROOT)} ({out.stat().st_size // 1024 or 1} KB)")

    print(f"\n完成：{len(ICONS)} 个图标 → {OUT_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
