#!/usr/bin/env python3
# ============================================================
# قالب: تفريغ صوت عربي وتوليد ملف ترجمة SRT
#
# التثبيت:   pip install faster-whisper
#
# الاستخدام: python transcribe_whisper.py audio.mp3
#            python transcribe_whisper.py audio.mp3 out.srt
#
# الموديلات: tiny / base / small / medium / large-v3
#   small  ≈ 0.5 جيجا ويمشي على لابتوب عادي (الأبطأ = medium)
#   أول تشغيل بينزّل الموديل لوحده.
#
# ملاحظة من تجربتنا: التفريغ الآلي بيسيب الهمزة أحيانًا،
# فلازم مراجعة بشرية للترجمة قبل النشر.
# ============================================================
import os
import sys

from faster_whisper import WhisperModel


def to_srt_time(seconds: float) -> str:
    """تحويل الثواني لصيغة التوقيت اللي SRT بيطلبها: 00:00:00,000"""
    total_ms = int(round(seconds * 1000))
    hours, total_ms = divmod(total_ms, 3_600_000)
    minutes, total_ms = divmod(total_ms, 60_000)
    secs, ms = divmod(total_ms, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def main() -> None:
    if len(sys.argv) < 2:
        print("الاستخدام: python transcribe_whisper.py audio.mp3 [out.srt]")
        raise SystemExit(1)

    audio_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(audio_path)[0] + ".srt"

    # device="cpu" و compute_type="int8" = أسرع إعداد على لابتوب من غير كارت شاشة.
    # لو عندك كارت شاشة: device="cuda", compute_type="float16"
    model = WhisperModel("small", device="cpu", compute_type="int8")

    # segments مولد (generator): التفريغ الفعلي بيحصل وقت المرور عليه في اللوب.
    segments, info = model.transcribe(
        audio_path,
        language="ar",      # عربي، شيل السطر ده لو عايز كشف اللغة تلقائي
        beam_size=5,
        vad_filter=True,    # يشيل السكتات الصامتة
    )

    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")

    count = 0
    with open(out_path, "w", encoding="utf-8") as f:
        for index, segment in enumerate(segments, start=1):
            text = segment.text.strip()
            if not text:
                continue
            f.write(f"{index}\n")
            f.write(f"{to_srt_time(segment.start)} --> {to_srt_time(segment.end)}\n")
            f.write(f"{text}\n\n")
            count += 1

    print(f"خلصت {count} مقطع، الملف: {out_path}")


if __name__ == "__main__":
    main()
