# Video_Automation، التركيب والتصدير

## الأدوات

| الأداة | الترخيص | وظيفتها هنا |
| --- | --- | --- |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2+ | القص، التحويل لعمودي، حرق الترجمة، التصدير |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | تجميع مشاهد من صور وصوت ببايثون |
| [Remotion](https://github.com/remotion-dev/remotion) | Remotion License (مجاني لحد 3 موظفين) | موشن جرافيكس بالكود |
| [pyvideotrans](https://github.com/jianchang512/pyvideotrans) | GPL-3.0 | ترجمة ودبلجة بواجهة جاهزة |

## الملفات هنا

- `vertical_video_ffmpeg.sh`، تحويل أي فيديو لـ1080×1920، ونسخة تانية بترجمة محروقة.
- `compose_moviepy.py`، تركيب مشاهد (صور + تعليق صوتي) وتصدير MP4.

## إعدادات التصدير اللي بنستخدمها

- المقاس: 1080×1920
- الكوديك: H.264 (`libx264`) + صوت AAC
- الـ fps: 30
- `-movflags +faststart` عشان الفيديو يبدأ بسرعة على الموبايل

## Remotion

مش مفتوح المصدر بالكامل، لكنه مجاني للأفراد وللشركات لحد 3 موظفين، ومعتمد عندنا من 8 ديسمبر 2026
لفريق هانا. لو الفريق كبر عن 3 موظفين، الموضوع بيتغيّر ولازم يتراجع.
