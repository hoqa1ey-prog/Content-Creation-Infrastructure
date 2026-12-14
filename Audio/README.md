# Audio، التعليق الصوتي والتفريغ وتنضيف الصوت

## الأدوات

| الأداة | الترخيص | وظيفتها هنا |
| --- | --- | --- |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | تحويل السكريبت لصوت (التعليق الصوتي) |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Apache-2.0 | تشغيل نفس أصوات Piper على الموبايل |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | تفريغ الصوت لمكتوب + توليد الترجمة (SRT) |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | تفريغ على أجهزة ضعيفة |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | توقيت لكل كلمة |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | MIT/Apache-2.0 | شيل دوشة الخلفية |
| [SpeechBrain](https://github.com/speechbrain/speechbrain) | Apache-2.0 | تحسين وفصل الصوت |
| [pydub](https://github.com/jiaaro/pydub) | MIT | قص وتحويل بسيط |
| [Vosk](https://github.com/alphacep/vosk-api) | Apache-2.0 | تفريغ خفيف |
| [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | MIT | استنساخ صوت بموافقة مكتوبة |

## الملفات هنا

- `tts_piper.sh`، توليد تعليق صوتي من ملف نصي.
- `transcribe_whisper.py`، تفريغ الصوت وتوليد ملف SRT عربي.
- `clean_audio.sh`، تنضيف الصوت (شيل دوشة + تظبيط مستوى الصوت).

## تحذير الأصوات

ترخيص Piper بيغطي الكود مش الأصوات. كل صوت ليه ترخيصه. الأصوات العربية المتاحة حاليًا فصحى/أردنية،
مش مصري عامي. التفاصيل في `TOOLS.md`.
