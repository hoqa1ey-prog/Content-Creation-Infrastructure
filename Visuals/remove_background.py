#!/usr/bin/env python3
# ============================================================
# قالب: شيل خلفية صورة
#
# التثبيت:   pip install rembg pillow   (محتاج بايثون 3.12 أو أحدث)
# الاستخدام: python remove_background.py input.png output.png
#
# أول تشغيل بينزّل الموديل الافتراضي (u2net ≈ 176 ميجا).
# لو عايز موديل أخف وأسرع:  python remove_background.py in.png out.png u2netp
# ============================================================
import sys

from PIL import Image
from rembg import new_session, remove


def main() -> None:
    if len(sys.argv) < 3:
        print("الاستخدام: python remove_background.py input.png output.png [اسم الموديل]")
        raise SystemExit(1)

    in_path, out_path = sys.argv[1], sys.argv[2]
    model_name = sys.argv[3] if len(sys.argv) > 3 else "u2net"

    # بنعمل session مرة واحدة ونستخدمه، أسرع بكتير لو بتعالج كذا صورة
    session = new_session(model_name)

    with Image.open(in_path) as image:
        result = remove(image, session=session)
        result.save(out_path)

    print(f"خلص: {out_path}")


if __name__ == "__main__":
    main()
