#!/usr/bin/env bash
# ============================================================
# قالب: تنضيف صوت مسجّل بالموبايل قبل ما يدخل المونتاج
#
# الاستخدام: ./clean_audio.sh raw.m4a clean.wav
#
# اللي بيعمله:
#   1) يحوّل لـ WAV 48kHz مونو (ده اللي DeepFilterNet بيقبله)
#   2) يظبّط مستوى الصوت على معيار النشر
#
# شيل الدوشة (اختياري): DeepFilterNet بيشتغل على WAV 48kHz بس،
# عشان كده الخطوة 1 لازم تسبقه. بعد ما تثبّته:
#   pip install deepfilternet
# شوف خياراته الأول:  deep-filter --help
# وهو بيكتب الناتج في مجلد الخرج اللي تحدده بـ -o.
# ============================================================
set -euo pipefail

IN="${1:?اكتب ملف الدخل: ./clean_audio.sh raw.m4a clean.wav}"
OUT="${2:-clean.wav}"
MID="${OUT%.wav}_48k.wav"

echo "1) تحويل لـ 48kHz مونو..."
ffmpeg -y -i "$IN" -ar 48000 -ac 1 -c:a pcm_s16le "$MID"

echo "2) تظبيط مستوى الصوت (loudnorm)..."
# I=-16 هو المستوى المناسب للفيديو القصير، TP=-1.5 سقف الذروة
ffmpeg -y -i "$MID" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 "$OUT"

echo "خلص: $OUT   (الملف الوسيط: $MID)"
