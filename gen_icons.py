#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_icons.py
產生「探索大阪」PWA 所需的各尺寸圖示 (icons/ 資料夾)。

用法：
    pip install Pillow
    python3 gen_icons.py

會在 ./icons 資料夾中產生：
    icon-72x72.png
    icon-96x96.png
    icon-128x128.png
    icon-144x144.png
    icon-152x152.png
    icon-192x192.png
    icon-384x384.png
    icon-512x512.png
    icon-maskable-192x192.png
    icon-maskable-512x512.png
"""

import os
import math
from PIL import Image, ImageDraw, ImageFont

# 品牌色
BG_COLOR = (230, 0, 18)       # osaka-red
ACCENT_COLOR = (255, 255, 255)
DARK_COLOR = (26, 26, 26)

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")

# 標準（non-maskable）圖示尺寸
STANDARD_SIZES = [72, 96, 128, 144, 152, 192, 384, 512]
# maskable 圖示尺寸（需要更大的安全邊界，內容縮小置中）
MASKABLE_SIZES = [192, 512]


def find_cjk_font(size):
    """嘗試尋找系統上可用的中文字型，找不到則回傳預設字型。"""
    candidate_paths = [
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    ]
    for path in candidate_paths:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_torii(draw, cx, cy, scale, color):
    """在畫布上以簡化線條繪製「鳥居」圖案，代表大阪/日本意象。"""
    w = scale
    h = scale

    # 兩根柱子
    pillar_w = w * 0.09
    pillar_h = h * 0.55
    left_x = cx - w * 0.28
    right_x = cx + w * 0.28 - pillar_w

    top_of_pillars = cy - h * 0.05

    draw.rectangle(
        [left_x, top_of_pillars, left_x + pillar_w, top_of_pillars + pillar_h],
        fill=color,
    )
    draw.rectangle(
        [right_x, top_of_pillars, right_x + pillar_w, top_of_pillars + pillar_h],
        fill=color,
    )

    # 上方橫梁（笠木，兩端微翹）
    beam_y = top_of_pillars - h * 0.02
    beam_h = h * 0.09
    beam_left = cx - w * 0.40
    beam_right = cx + w * 0.40
    draw.rounded_rectangle(
        [beam_left, beam_y - beam_h, beam_right, beam_y],
        radius=beam_h * 0.4,
        fill=color,
    )

    # 下方橫梁（貫）
    beam2_y = top_of_pillars + h * 0.16
    beam2_h = h * 0.06
    beam2_left = cx - w * 0.30
    beam2_right = cx + w * 0.30
    draw.rectangle(
        [beam2_left, beam2_y, beam2_right, beam2_y + beam2_h],
        fill=color,
    )

    # 中央柱（額束）
    mid_w = w * 0.06
    draw.rectangle(
        [cx - mid_w / 2, beam_y - beam_h * 0.2, cx + mid_w / 2, beam2_y],
        fill=color,
    )


def make_icon(size, maskable=False):
    """產生一張正方形圖示，回傳 PIL Image 物件。"""
    img = Image.new("RGB", (size, size), BG_COLOR)
    draw = ImageDraw.Draw(img)

    if maskable:
        # maskable icon 需要保留約 20% 的安全邊界，圖形內容縮小並置中
        # 直接填滿背景色（已完成），內容縮放比例較小
        content_scale = size * 0.5
        cx, cy = size / 2, size / 2 + size * 0.02
    else:
        # 標準圖示：背景加上圓角矩形底，內容置中
        content_scale = size * 0.62
        cx, cy = size / 2, size / 2 + size * 0.04

    # 繪製鳥居圖案（白色）
    draw_torii(draw, cx, cy, content_scale, ACCENT_COLOR)

    # 下方加上小圓點裝飾，呼應網站的紅色圓點主題
    dot_r = size * 0.02
    draw.ellipse(
        [cx - dot_r, cy + content_scale * 0.32 - dot_r,
         cx + dot_r, cy + content_scale * 0.32 + dot_r],
        fill=ACCENT_COLOR,
    )

    return img


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for size in STANDARD_SIZES:
        img = make_icon(size, maskable=False)
        out_path = os.path.join(OUTPUT_DIR, f"icon-{size}x{size}.png")
        img.save(out_path, "PNG")
        print(f"已產生：{out_path}")

    for size in MASKABLE_SIZES:
        img = make_icon(size, maskable=True)
        out_path = os.path.join(OUTPUT_DIR, f"icon-maskable-{size}x{size}.png")
        img.save(out_path, "PNG")
        print(f"已產生：{out_path}")

    print("\n所有圖示已產生完成！請確認 icons/ 資料夾與 manifest.json 中的路徑一致。")


if __name__ == "__main__":
    main()
