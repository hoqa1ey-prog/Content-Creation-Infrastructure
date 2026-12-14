#!/usr/bin/env python3
# ============================================================
# قالب: كتابة نص عربي على صورة بشكل صح (مع تقسيم لأسطر تلقائي)
#
# التثبيت:   pip install pillow
#            ولو نسخة Pillow عندك قديمة أو من غير دعم RTL:
#            pip install arabic-reshaper python-bidi
#
# الاستخدام:
#   python arabic_text_on_image.py background.png "النص العربي" out.png [مسار الخط]
#
# إزاي بنكتب العربي صح؟
#   نسخ Pillow الحديثة فيها مكتبة اسمها raqm بتفهم العربي، فبنكتب النص
#   زي ما هو ونقول للرسم: direction="rtl". ده أنضف وأسرع طريق.
#   لو النسخة القديمة مفيهاش raqm، بنستخدم arabic-reshaper + python-bidi
#   كخطة بديلة (توصيل الحروف + ترتيب من اليمين للشمال).
#
#   تحذير من تجربتنا: لو استخدمت reshaper مع نسخة فيها raqm، الحروف بتطلع
#   مقلوبة. عشان كده السكربت بيختار الطريقة الصح لوحده.
#
# محتاج ملف خط عربي (ttf)، من خطوط Google مثلاً: Cairo أو Noto Naskh أو Almarai.
# ============================================================
import sys

from PIL import Image, ImageDraw, ImageFont, features

# الخط الافتراضي، بدّله بمسار خط عربي عندك (Cairo أو Noto Naskh أو Almarai)
DEFAULT_FONT = "Cairo-Bold.ttf"
FONT_SIZE = 72
MAX_WIDTH_RATIO = 0.85   # النص ميشغلش أكتر من 85% من عرض الصورة
LINE_SPACING = 1.35      # المسافة بين السطور كنسبة من حجم الخط

# هل Pillow عندها دعم RTL جاهز؟
HAS_RAQM = features.check("raqm")

if not HAS_RAQM:
    import arabic_reshaper
    from bidi.algorithm import get_display


def shape(text: str) -> str:
    """تحضير النص للعرض حسب اللي متاح في نسخة Pillow."""
    if HAS_RAQM:
        return text
    return get_display(arabic_reshaper.reshape(text))


def text_width(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> float:
    if HAS_RAQM:
        return draw.textlength(text, font=font, direction="rtl", language="ar")
    return draw.textlength(shape(text), font=font)


def draw_centered(draw: ImageDraw.ImageDraw, xy: tuple, text: str, font, fill) -> None:
    if HAS_RAQM:
        draw.text(xy, text, font=font, fill=fill, anchor="mm", direction="rtl", language="ar")
    else:
        draw.text(xy, shape(text), font=font, fill=fill, anchor="mm")


def wrap_lines(draw: ImageDraw.ImageDraw, text: str, font, max_width: float) -> list:
    """تقسيم النص لأسطر بحيث كل سطر يدخل جوه العرض المسموح.

    التقسيم بيتم على النص الأصلي (قبل أي توصيل أو ترتيب) عشان ترتيب الكلمات
    يفضل صح.
    """
    words = text.split()
    lines = []
    current = ""

    for word in words:
        trial = f"{current} {word}".strip()
        if text_width(draw, trial, font) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def main() -> None:
    if len(sys.argv) < 3:
        print('الاستخدام: python arabic_text_on_image.py background.png "النص" out.png [مسار الخط]')
        raise SystemExit(1)

    in_path, text = sys.argv[1], sys.argv[2]
    out_path = sys.argv[3] if len(sys.argv) > 3 else "out.png"
    font_path = sys.argv[4] if len(sys.argv) > 4 else DEFAULT_FONT

    image = Image.open(in_path).convert("RGBA")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(font_path, FONT_SIZE)

    lines = wrap_lines(draw, text, font, image.width * MAX_WIDTH_RATIO)

    line_height = FONT_SIZE * LINE_SPACING
    block_height = line_height * len(lines)
    first_y = (image.height - block_height) / 2 + line_height / 2

    for index, line in enumerate(lines):
        y = first_y + index * line_height
        # anchor="mm": النقطة دي هي منتصف النص أفقيًا ورأسيًا
        draw_centered(draw, (image.width / 2, y), line, font, (255, 255, 255, 255))

    image.save(out_path)
    method = "raqm" if HAS_RAQM else "reshaper+bidi"
    print(f"خلص: {out_path} ({len(lines)} سطر، طريقة {method})")


if __name__ == "__main__":
    main()
