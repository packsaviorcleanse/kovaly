# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""界面图标：把 assets/icons/*.png 按尺寸和颜色变成 Tk 能用的图片。

assets/icons 里存的是「白色 + alpha 蒙版」（由 tools/gen_icons.py 从 RemixIcon 的
SVG 预渲染而来），所以运行时换主题只需要换颜色重新染色，不用为每套主题各存一套图。
"""
from __future__ import annotations

import logging
from typing import Optional

from PIL import Image, ImageTk

from config import resource_path

log = logging.getLogger(__name__)


def _rgba(color: str) -> tuple[int, int, int, int]:
    """'#456070' → (69, 96, 112, 255)。"""
    c = (color or "").strip().lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    try:
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    except (ValueError, IndexError):
        r, g, b = 69, 96, 112
    return r, g, b, 255


class IconSet:
    """小图标缓存：同一个 (名字, 尺寸, 颜色) 只做一次。"""

    def __init__(self) -> None:
        self._cache: dict[tuple[str, int, str], ImageTk.PhotoImage] = {}
        self._missing: set[str] = set()
        self._warned = False

    def get(self, name: str, size: int = 16, color: str = "#456070") -> Optional[ImageTk.PhotoImage]:
        """取一张染好色的图标；缺图时返回 None（界面照常能用，只是没图标）。"""
        key = (name, int(size), color)
        cached = self._cache.get(key)
        if cached is not None:
            return cached

        path = resource_path(f"assets/icons/{name}.png")
        try:
            src = Image.open(path).convert("RGBA")
        except Exception as exc:
            if name not in self._missing:
                self._missing.add(name)
                log.warning("图标 %s 加载失败：%s", name, exc)
            return None

        tinted = Image.new("RGBA", src.size, _rgba(color))
        tinted.putalpha(src.getchannel("A"))
        if tinted.width != int(size):
            tinted = tinted.resize((int(size), int(size)), Image.LANCZOS)
        try:
            photo = ImageTk.PhotoImage(tinted)
        except Exception as exc:  # 没有 Tk 根窗口时
            if not self._warned:
                self._warned = True
                log.warning("图标转 Tk 图片失败：%s", exc)
            return None
        self._cache[key] = photo
        return photo


ICONS = IconSet()
