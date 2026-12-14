#!/usr/bin/env bash
# ============================================================
# قالب: تحويل أي فيديو لعمودي 1080×1920 (وبترجمة محروقة لو عايز)
#
# الاستخدام:
#   ./vertical_video_ffmpeg.sh input.mp4 out.mp4
#   ./vertical_video_ffmpeg.sh input.mp4 out.mp4 subs.srt
#
# الفلتر بيكبّر الفيديو لحد ما يغطي الشاشة، وبعدين يقص الزيادة من الجناب
# (يعني مش بيضغط الصورة ولا بيغير نسبها).
#
# ملاحظة: فلتر الترجمة (subtitles) محتاج بناء FFmpeg فيه libass.
# لو طلع خطأ "No such filter: 'subtitles'" يبقى البناء ناقص، نزّل بناء كامل.
# ============================================================
set -euo pipefail

IN="${1:?اكتب ملف الدخل: ./vertical_video_ffmpeg.sh input.mp4 out.mp4 [subs.srt]}"
OUT="${2:-out_vertical.mp4}"
SRT="${3:-}"

# المقاس والقص
VF="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"

# لو فيه ترجمة، نضيفها على نفس الفلتر مع ستايل الخط
if [ -n "$SRT" ]; then
  VF="$VF,subtitles=$SRT:force_style='FontName=Cairo,FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=80'"
fi

ffmpeg -y -i "$IN" \
  -vf "$VF" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k \
  -movflags +faststart \
  "$OUT"

echo "خلص: $OUT"
