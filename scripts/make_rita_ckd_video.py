from pathlib import Path
import math
import textwrap

import imageio.v2 as imageio
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "07_输出成品"
OUT_DIR.mkdir(exist_ok=True)

WIDTH, HEIGHT = 1920, 1080
FPS = 24


def font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\simsun.ttc",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_TITLE = font(76, True)
F_SUB = font(42)
F_H = font(52, True)
F_BODY = font(36)
F_SMALL = font(28)
F_NUM = font(34, True)

INK = (31, 42, 52)
MUTED = (96, 111, 124)
GREEN = (44, 125, 96)
TEAL = (36, 120, 135)
AMBER = (183, 121, 44)
RED = (168, 68, 64)
BLUE = (65, 104, 160)
BG = (246, 248, 247)


def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def wrap_zh(text, width):
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
        else:
            lines.extend(textwrap.wrap(para, width=width, break_long_words=True, replace_whitespace=False))
    return lines


def draw_multiline(draw, xy, text, fnt, fill=INK, line_gap=12, max_chars=26):
    x, y = xy
    for line in wrap_zh(text, max_chars):
        draw.text((x, y), line, font=fnt, fill=fill)
        bbox = draw.textbbox((x, y), line or " ", font=fnt)
        y += (bbox[3] - bbox[1]) + line_gap
    return y


def base_canvas():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((-260, -220, 640, 520), fill=(211, 229, 224, 140))
    od.ellipse((1360, 690, 2180, 1370), fill=(232, 218, 190, 110))
    od.rectangle((0, 0, WIDTH, 16), fill=(57, 118, 112, 255))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    return img


def add_footer(draw, idx, total):
    draw.text((86, 996), "Rita CKD 连续病历 | 供就医沟通，不替代线下兽医诊疗", font=F_SMALL, fill=MUTED)
    draw.text((1720, 996), f"{idx}/{total}", font=F_SMALL, fill=MUTED)


def slide_title(title, subtitle):
    img = base_canvas()
    draw = ImageDraw.Draw(img)
    draw.text((118, 260), title, font=F_TITLE, fill=INK)
    draw_multiline(draw, (126, 374), subtitle, F_SUB, fill=(59, 76, 86), max_chars=31, line_gap=18)
    rounded_rect(draw, (126, 650, 720, 760), 20, (255, 255, 255), outline=(219, 226, 224), width=2)
    draw.text((162, 682), "核心：不要只看单项数值，要看趋势 + 症状 + 用药安全", font=F_BODY, fill=TEAL)
    return img


def slide_cards(title, cards, accent=TEAL):
    img = base_canvas()
    draw = ImageDraw.Draw(img)
    draw.text((86, 78), title, font=F_H, fill=INK)
    x0, y0 = 92, 198
    card_w, card_h = 530, 260
    for i, (head, body, color) in enumerate(cards):
        x = x0 + (i % 3) * 590
        y = y0 + (i // 3) * 320
        rounded_rect(draw, (x, y, x + card_w, y + card_h), 18, (255, 255, 255), outline=(220, 226, 224), width=2)
        draw.rectangle((x, y, x + 12, y + card_h), fill=color or accent)
        draw.text((x + 34, y + 28), head, font=F_BODY, fill=color or accent)
        draw_multiline(draw, (x + 34, y + 92), body, F_SMALL, fill=INK, max_chars=18, line_gap=10)
    return img


def draw_line_chart(draw, box, title, labels, series, colors):
    x0, y0, x1, y1 = box
    rounded_rect(draw, box, 20, (255, 255, 255), outline=(218, 226, 224), width=2)
    draw.text((x0 + 34, y0 + 26), title, font=F_BODY, fill=INK)
    plot = (x0 + 70, y0 + 102, x1 - 42, y1 - 78)
    px0, py0, px1, py1 = plot
    all_vals = [v for vals in series.values() for v in vals]
    mn, mx = min(all_vals), max(all_vals)
    pad = (mx - mn) * 0.16 or 1
    mn, mx = mn - pad, mx + pad
    for k in range(5):
        y = py1 - (py1 - py0) * k / 4
        draw.line((px0, y, px1, y), fill=(229, 234, 232), width=1)
    xs = [px0 + (px1 - px0) * i / (len(labels) - 1) for i in range(len(labels))]
    for name, vals in series.items():
        pts = []
        for x, val in zip(xs, vals):
            y = py1 - (val - mn) / (mx - mn) * (py1 - py0)
            pts.append((x, y))
        col = colors[name]
        draw.line(pts, fill=col, width=5)
        for (x, y), val in zip(pts, vals):
            draw.ellipse((x - 8, y - 8, x + 8, y + 8), fill=col)
            draw.text((x - 28, y - 44), str(val), font=F_SMALL, fill=col)
        draw.text((px1 - 260, py0 + 16 + 36 * list(series.keys()).index(name)), name, font=F_SMALL, fill=col)
    for x, lab in zip(xs, labels):
        draw.text((x - 54, py1 + 26), lab, font=F_SMALL, fill=MUTED)


def slide_trends():
    img = base_canvas()
    draw = ImageDraw.Draw(img)
    draw.text((86, 70), "Rita 的三次关键趋势", font=F_H, fill=INK)
    labels = ["4/6", "4/13", "4/27"]
    draw_line_chart(
        draw,
        (84, 168, 930, 560),
        "肾功能与代谢负担",
        labels,
        {
            "BUN/UREA": [21.05, 17.09, 33.86],
            "CREA/10": [26.39, 22.9, 25.2],
        },
        {"BUN/UREA": AMBER, "CREA/10": BLUE},
    )
    draw_line_chart(
        draw,
        (990, 168, 1836, 560),
        "磷钙管理",
        labels,
        {
            "PHOS": [2.18, 1.49, 2.14],
            "Ca": [1.68, 2.99, 3.17],
        },
        {"PHOS": RED, "Ca": TEAL},
    )
    draw_line_chart(
        draw,
        (84, 612, 930, 954),
        "蛋白尿改善",
        labels,
        {"UPC": [2.85, 2.33, 0.68]},
        {"UPC": GREEN},
    )
    draw_line_chart(
        draw,
        (990, 612, 1836, 954),
        "酸碱改善",
        labels,
        {"TCO2": [12.2, 15.0, 21.1]},
        {"TCO2": GREEN},
    )
    return img


def slide_checklist(title, sections):
    img = base_canvas()
    draw = ImageDraw.Draw(img)
    draw.text((86, 72), title, font=F_H, fill=INK)
    y = 178
    for head, items, color in sections:
        rounded_rect(draw, (92, y, 1828, y + 172), 18, (255, 255, 255), outline=(218, 226, 224), width=2)
        draw.text((132, y + 30), head, font=F_BODY, fill=color)
        draw_multiline(draw, (520, y + 28), "；".join(items), F_BODY, fill=INK, max_chars=32, line_gap=12)
        y += 206
    return img


def slide_question():
    img = base_canvas()
    draw = ImageDraw.Draw(img)
    draw.text((86, 76), "明天问医生的 4 个问题", font=F_H, fill=INK)
    qs = [
        "BUN/PHOS/Ca 是否已随严格肾脏饮食和控磷回落？",
        "替米沙坦 1/2 片后，血压、K、CREA 是否安全？",
        "LEU+ 是否需要尿沉渣，必要时膀胱穿刺尿培养？",
        "ALP 明显升高是否需要 GGT/TBIL 或腹部超声？",
    ]
    y = 208
    for i, q in enumerate(qs, 1):
        rounded_rect(draw, (130, y, 1770, y + 140), 18, (255, 255, 255), outline=(218, 226, 224), width=2)
        draw.ellipse((168, y + 38, 232, y + 102), fill=TEAL)
        draw.text((187, y + 48), str(i), font=F_NUM, fill=(255, 255, 255))
        draw_multiline(draw, (270, y + 38), q, F_BODY, fill=INK, max_chars=42, line_gap=8)
        y += 166
    return img


slides = [
    (
        slide_title(
            "犬慢性肾病：看懂复查重点",
            "结合 Rita 的连续病历：CKD 2期范围管理，同时保留 AKI on CKD / 急性失代偿恢复期判断。",
        ),
        6,
    ),
    (
        slide_cards(
            "Rita 当前病例快照",
            [
                ("身份", "Rita，犬，当前记录体重 26 kg。", TEAL),
                ("最新归档", "4月23日尿试纸；4月27日血检、血气、UPC。", BLUE),
                ("当前方案", "肾脏饮食、每日补液、替米沙坦、控磷和肝胆支持。", GREEN),
                ("核心任务", "判断反弹是否回落，并确认用药安全边界。", AMBER),
                ("不能忽略", "蛋白尿、血压、血磷、钾、酸碱和尿沉渣。", RED),
                ("沟通定位", "这份视频用于复查前梳理，不替代兽医诊疗。", MUTED),
            ],
        ),
        7,
    ),
    (slide_trends(), 10),
    (
        slide_cards(
            "目前比较好的信号",
            [
                ("UPC", "2.85 -> 2.33 -> 0.68，蛋白尿控制方向明显改善。", GREEN),
                ("钾 K", "6.19 -> 4.65 -> 4.84，高钾已纠正，但仍需复查。", GREEN),
                ("酸碱", "TCO2/HCO3- 已较前恢复，酸中毒明显改善。", GREEN),
            ],
        ),
        7,
    ),
    (
        slide_cards(
            "仍需要盯紧的风险",
            [
                ("BUN/CREA", "4月27日 BUN 明显反弹，CREA 也回升。", AMBER),
                ("PHOS/Ca", "磷和总钙反弹，说明饮食与控磷仍是重点。", RED),
                ("USG", "尿比重持续偏低，浓缩功能仍差。", AMBER),
                ("LEU+", "尿白细胞连续阳性，需尿沉渣/培养排除干扰。", RED),
                ("ALP", "ALP 563 明显升高，需结合肝胆指标复核。", AMBER),
                ("血压", "RAAS 药物下，血压是安全监测核心。", BLUE),
            ],
        ),
        8,
    ),
    (
        slide_checklist(
            "明天复查：血检项目",
            [
                ("基础生化", ["富士基础生化：BUN/UREA、CREA、ALT、ALP、TP/ALB、GLU"], TEAL),
                ("矿物质", ["磷 PHOS", "钙 Ca：看上次反弹是否回落"], RED),
                ("血气", ["斯玛特血气：K、Na、Cl、pH、HCO3-/TCO2、iCa、Hct"], BLUE),
                ("可加项目", ["SDMA：辅助判断肾功能真实趋势", "CBC：看贫血、炎症、血小板"], GREEN),
            ],
        ),
        9,
    ),
    (
        slide_checklist(
            "明天复查：尿检项目",
            [
                ("蛋白尿", ["爱德士 + UPC：UPRO、UCRE、UPC"], GREEN),
                ("尿常规", ["USG、PRO、BLD/HGB、GLU、LEU、pH"], TEAL),
                ("尿沉渣", ["看白细胞、细菌、管型、结晶；解释 LEU+ 是否可信"], BLUE),
                ("必要时", ["若 LEU+ 或沉渣可疑，优先膀胱穿刺尿培养 + 药敏"], RED),
            ],
        ),
        9,
    ),
    (slide_question(), 8),
    (
        slide_cards(
            "复查前后家庭执行",
            [
                ("复查前", "不要临时加入新罐头、新肉类或新补剂，以免干扰结果。", RED),
                ("带记录", "带上近 7 天饮食、补液、用药、呕吐、排尿和血压记录。", BLUE),
                ("复查后", "按趋势判断是否调整饮食、控磷、补液或药物。", GREEN),
            ],
        ),
        7,
    ),
    (
        slide_cards(
            "需要立即就医的红旗",
            [
                ("进食", "完全拒食或明显恶心、反复呕吐。", RED),
                ("排尿", "少尿、无尿、排尿困难或明显痛苦。", RED),
                ("状态", "明显虚弱、站不稳、塌陷或神经异常。", RED),
                ("呼吸", "呼吸急促、咳嗽加重，尤其补液后出现。", RED),
                ("水合", "明显脱水或补液包长时间不吸收。", AMBER),
                ("血压", "明显低血压表现或高血压相关异常。", AMBER),
            ],
        ),
        7,
    ),
    (
        slide_title(
            "复查目标：把不确定性变小",
            "Rita 的重点不是追一个完美数字，而是确认：肾值是否回落、磷钙是否受控、蛋白尿是否稳定、替米沙坦是否安全。",
        ),
        6,
    ),
]


def fade_frame(img, alpha):
    if alpha >= 0.999:
        return img
    bg = Image.new("RGB", (WIDTH, HEIGHT), BG)
    return Image.blend(bg, img, alpha)


def main():
    total = len(slides)
    rendered = []
    for idx, (img, duration) in enumerate(slides, 1):
        img = img.copy()
        draw = ImageDraw.Draw(img)
        add_footer(draw, idx, total)
        rendered.append((img, duration))

    video_path = OUT_DIR / "Rita_犬慢性肾病复查重点_短视频_2026-05-06.mp4"
    writer = imageio.get_writer(
        video_path,
        fps=FPS,
        codec="libx264",
        quality=8,
        pixelformat="yuv420p",
        macro_block_size=1,
    )
    for img, duration in rendered:
        frames = int(duration * FPS)
        arr = np.array(img)
        for f in range(frames):
            alpha = min(1.0, (f + 1) / (FPS * 0.35))
            frame_img = fade_frame(img, alpha) if f < FPS * 0.35 else img
            writer.append_data(np.array(frame_img))
    writer.close()

    script_path = OUT_DIR / "Rita_犬慢性肾病复查重点_分镜脚本_2026-05-06.md"
    lines = [
        "# Rita 犬慢性肾病复查重点短视频分镜脚本",
        "",
        "说明：本视频结合 Rita 项目内三次正式检查趋势制作，用于复查前沟通，不替代线下兽医诊疗。",
        "",
    ]
    for i, (_, duration) in enumerate(slides, 1):
        lines.append(f"## 镜头 {i}（约 {duration} 秒）")
        lines.append("- 内容见视频画面文字。")
        lines.append("")
    script_path.write_text("\n".join(lines), encoding="utf-8")
    print(video_path)
    print(script_path)


if __name__ == "__main__":
    main()
