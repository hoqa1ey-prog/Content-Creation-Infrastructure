#!/usr/bin/env python3
# ============================================================
# قالب: تركيب مشاهد (صور + تعليق صوتي) وتصدير MP4 عمودي
#
# التثبيت:   pip install moviepy    (الإصدار 2.2.1 أو أحدث)
#            ولازم FFmpeg متثبت على الجهاز.
#
# الاستخدام (مع تعليق صوتي واحد لكل الفيديو):
#   python compose_moviepy.py --audio voice.wav \
#       --image 01.png --image 02.png --image 03.png --out final.mp4
#
# الاستخدام (من غير صوت، كل صورة لها مدتها):
#   python compose_moviepy.py --image a.png --image b.png --seconds 6 --out final.mp4
#
# لو فيه صوت: مدة كل مشهد بتتوزع بالنسبة لطول التعليق الصوتي،
# فالترجمة والصورة يخلصوا مع بعض.
#
# الكود مكتوب على MoviePy 2.x. الإصدار 1 كان بيستخدم moviepy.editor
# وأسماء دوال مختلفة (set_duration / resize)، مش هتشتغل هنا.
# ============================================================
import argparse

from moviepy import AudioFileClip, ColorClip, CompositeVideoClip, ImageClip, concatenate_videoclips

WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (12, 12, 12)


def make_scene(image_path: str, duration: float) -> CompositeVideoClip:
    """صورة واحدة على خلفية بمقاس 1080×1920، في النص."""
    background = ColorClip(size=(WIDTH, HEIGHT), color=BACKGROUND).with_duration(duration)

    image = ImageClip(image_path).with_duration(duration)

    # نكبّر الصورة على ارتفاع الشاشة (من غير ما نغيّر نسبها)
    image = image.resized(height=HEIGHT)

    # لو العرض زاد عن 1080، نصغّرها بالعرض عشان تفضل جوه الكادر
    if image.w > WIDTH:
        image = image.resized(width=WIDTH)

    return CompositeVideoClip([background, image.with_position("center")])


def main() -> None:
    parser = argparse.ArgumentParser(description="تركيب مشاهد فيديو عمودي")
    parser.add_argument("--image", action="append", required=True, help="مسار صورة (كرّرها لكل مشهد)")
    parser.add_argument("--audio", help="ملف التعليق الصوتي (اختياري)")
    parser.add_argument("--seconds", type=float, default=5.0, help="مدة كل مشهد لو مفيش صوت (افتراضي 5)")
    parser.add_argument("--out", default="final.mp4", help="ملف الخرج")
    args = parser.parse_args()

    if args.audio:
        audio = AudioFileClip(args.audio)
        total_duration = audio.duration
        # كل مشهد بياخد نصيبه من الطول الكلي
        per_scene = total_duration / len(args.image)
        durations = [per_scene] * len(args.image)
    else:
        audio = None
        durations = [args.seconds] * len(args.image)

    scenes = [make_scene(path, duration) for path, duration in zip(args.image, durations)]
    final = concatenate_videoclips(scenes)

    if audio is not None:
        final = final.with_duration(audio.duration).with_audio(audio)

    final.write_videofile(
        args.out,
        fps=30,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        ffmpeg_params=["-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )

    final.close()
    print(f"خلص: {args.out}")


if __name__ == "__main__":
    main()
