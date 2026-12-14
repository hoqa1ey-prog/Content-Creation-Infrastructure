#!/usr/bin/env bash
# ============================================================
# قالب: تعليق صوتي من ملف نصي باستخدام Piper
#
# التثبيت:   pip install piper-tts
#
# الاستخدام: ./tts_piper.sh script.txt out.wav
#
# الأصوات العربية المتاحة حاليًا:
#   ar_JO-kareem-medium    (صوت أردني، ملف الصوت ≈ 63 ميجا)
#   ar_JO-clartts-medium   (عربي فصحى، قراءة كتاب صوتي)
# عايز تشوف كل الأصوات:  python3 -m piper_tts.download_voices
#
# تحذير: الترخيص GPL بيغطي الكود بس. ترخيص كل صوت منفصل،
# راجعه في TOOLS.md قبل النشر.
# ============================================================
set -euo pipefail

TEXT_FILE="${1:?اكتب مسار ملف النص: ./tts_piper.sh script.txt out.wav}"
OUT="${2:-out.wav}"
VOICE="${VOICE:-ar_JO-kareem-medium}"

# 1) تنزيل الصوت، مرة واحدة بس. لو نزّلته قبل كده، اعلّق السطر ده.
python3 -m piper_tts.download_voices "$VOICE"

# 2) توليد الصوت.
#    بنحوّل الأسطر لمسافات لأن النص بيتبعت كوسيط واحد للأمر.
python3 -m piper_tts -m "$VOICE" -f "$OUT" -- "$(tr '\n' ' ' < "$TEXT_FILE")"

echo "خلص: $OUT"
