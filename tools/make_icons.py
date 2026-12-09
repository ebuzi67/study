"""학습지 모음 앱 아이콘을 만들어요.

실행: python3 tools/make_icons.py  →  icons/icon-192.png, icon-512.png, icon-180.png, icon-maskable-512.png
파란 바탕 위에 펼친 책과 연필을 그려요. (그림 글자·이모지 없이 도형만 사용)
"""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "icons"
OUT.mkdir(exist_ok=True)
S = 1024  # 크게 그린 뒤 줄여서 가장자리를 매끄럽게


def background(img, rounded):
    d = ImageDraw.Draw(img)
    top, bottom = (37, 99, 235), (30, 58, 138)  # #2563eb → #1e3a8a
    grad = Image.new("RGB", (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / (S - 1)
        gd.line([(0, y), (S, y)], fill=tuple(round(top[i] * (1 - t) + bottom[i] * t) for i in range(3)))
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    if rounded:
        md.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    else:
        md.rectangle([0, 0, S, S], fill=255)
    img.paste(grad, (0, 0), mask)
    return d


def book(d, scale=1.0):
    c = S / 2
    def p(x, y):  # 가운데 기준 좌표 → 실제 좌표
        return (c + (x - 512) * scale, c + (y - 512) * scale)
    white, line, page2 = (255, 255, 255), (191, 210, 245), (224, 236, 255)
    # 책 그림자
    d.polygon([p(150, 360), p(512, 420), p(874, 360), p(874, 760), p(512, 820), p(150, 760)], fill=(23, 42, 110))
    # 왼쪽·오른쪽 쪽
    d.polygon([p(170, 330), p(500, 390), p(500, 790), p(170, 730)], fill=white)
    d.polygon([p(524, 390), p(854, 330), p(854, 730), p(524, 790)], fill=page2)
    # 줄
    for i in range(4):
        y = 450 + i * 70
        d.line([p(225, y - 10 + i * 0), p(450, y + 30)], fill=line, width=int(22 * scale))
    # 오른쪽 쪽: 체크 표시 (풀었어요!)
    d.line([p(600, 560), p(670, 630), p(790, 480)], fill=(22, 163, 74), width=int(46 * scale), joint="curve")
    # 연필 (오른쪽 아래에서 비스듬히)
    body = [p(640, 860), p(860, 640), p(920, 700), p(700, 920)]
    d.polygon(body, fill=(250, 204, 21))
    d.polygon([p(640, 860), p(700, 920), p(600, 960)], fill=(253, 230, 190))
    d.polygon([p(616, 914), p(632, 930), p(600, 960)], fill=(55, 65, 81))
    d.polygon([p(860, 640), p(920, 700), p(950, 670), p(890, 610)], fill=(244, 114, 182))


def make(rounded, scale):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = background(img, rounded)
    book(d, scale)
    return img


normal = make(rounded=True, scale=0.9)
for size in (192, 512):
    normal.resize((size, size), Image.LANCZOS).save(OUT / f"icon-{size}.png")
# 아이폰 홈 화면용: 모서리는 아이폰이 둥글게 깎으니 꽉 찬 사각형
make(rounded=False, scale=0.9).convert("RGB").resize((180, 180), Image.LANCZOS).save(OUT / "icon-180.png")
# 안드로이드 마스커블: 가장자리가 잘려도 그림이 남도록 작게
make(rounded=False, scale=0.68).resize((512, 512), Image.LANCZOS).save(OUT / "icon-maskable-512.png")
print("아이콘을 만들었어요:", ", ".join(sorted(f.name for f in OUT.glob("*.png"))))
