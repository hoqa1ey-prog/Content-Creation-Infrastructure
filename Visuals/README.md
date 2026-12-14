# Visuals، الصور والكروت والخلفيات

## الأدوات

| الأداة | الترخيص | وظيفتها هنا |
| --- | --- | --- |
| [Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | تجميع الكروت وكتابة النص العربي على الصورة |
| [arabic-reshaper](https://github.com/mpcabd/python-arabic-reshaper) | MIT | توصيل الحروف العربية (خطة بديلة لو Pillow قديمة) |
| [python-bidi](https://github.com/MeirKriheli/python-bidi) | LGPL-3.0 | ترتيب النص من اليمين للشمال (مع الخطة البديلة) |
| [rembg](https://github.com/danielgatis/rembg) | MIT | شيل خلفية صورة |
| [backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | شيل خلفية صورة أو فيديو |
| [OpenCV](https://github.com/opencv/opencv) | Apache-2.0 | اقتصاص وتحجيم ومعالجة |
| [diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | توليد صور (محتاج كارت شاشة) |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | واجهة توليد صور بالعُقد |
| [SD WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | واجهة Stable Diffusion |
| [خطوط Google](https://github.com/google/fonts) | OFL لكل خط | خطوط عربية (Noto Naskh، Cairo، Tajawal، Almarai) |

## الملفات هنا

- `remove_background.py`، شيل خلفية صورة.
- `arabic_text_on_image.py`، كتابة نص عربي على صورة بشكل صح.

## قاعدة ثابتة

النص العربي **يتكتب بـ Pillow فوق الصورة**، مش جوه صورة مولّدة بالذكاء الاصطناعي.
الموديلات بترسم الحروف العربية غلط. الصورة المولّدة تبقى خلفية أو مشهد، والنص يتضاف بعد كده.

## طريقة كتابة العربي صح (اتجربت فعليًا)

نسخ Pillow الحديثة فيها مكتبة `raqm` بتفهم العربي، فبتكتب النص زي ما هو:

```python
draw.text((x, y), "نص عربي", font=font, anchor="mm", direction="rtl", language="ar")
```

وخلاص. **متحطّش** `arabic-reshaper` معاها، لأن الاتنين مع بعض بيطلّعوا حروف مقلوبة.
اتأكد إن نسختك فيها raqm:

```python
from PIL import features
print(features.check("raqm"))
```

لو طلع `False` (نسخة قديمة أو بناء ناقص)، ساعتها بس استخدم `arabic-reshaper` + `python-bidi`.
قالب `arabic_text_on_image.py` بيعمل الحكاية دي لوحده: بيختار الطريقة الصح حسب نسختك.
