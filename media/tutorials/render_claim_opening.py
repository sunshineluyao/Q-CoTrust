"""Animate a human and an AI committing to one ClaimVerify case (Pillow and FFmpeg)."""
import argparse
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT, FPS, SECONDS = 960, 540, 15, 10
BACKGROUND, CARD, WHITE, MUTED = '#121B29', '#213046', '#F6F4FA', '#C2D0DB'
HUMAN, AI = '#CCB1F8', '#73DFCD'


def draw_frame(t):
    image = Image.new('RGB', (WIDTH, HEIGHT), BACKGROUND)
    canvas = ImageDraw.Draw(image)

    def label(x, y, value, size, color, bold=False):
        face = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
        font = ImageFont.truetype(face, size)
        canvas.text((x, y), value, font=font, anchor='lt', fill=color)

    label(32, 25, 'CLAIM VERIFICATION   /   TWO-SITE HANDOFF', 17, AI, True)
    label(31, 65, 'One claim. Two local decisions.', 38, WHITE, True)
    label(33, 125, 'Each desk has its own evidence and its own authority to submit.', 21, MUTED)
    for left, color, title, flag in [(32, HUMAN, 'A   Human analyst', 'Warning on local record'),
                                     (488, AI, 'B   AI service', 'No warning on local record')]:
        canvas.rounded_rectangle((left, 183, left + 435, 335), 17, fill=CARD)
        if left == 32:
            canvas.ellipse((left+20, 208, left+51, 239), outline=color, width=4)
            canvas.arc((left+9, 241, left+64, 282), 185, 355, fill=color, width=4)
        else:
            canvas.rounded_rectangle((left+16, 214, left+53, 250), 6, outline=color, width=4)
            for x in (22, 30, 38, 46):
                canvas.line((left+x, 207, left+x, 214), fill=color, width=2)
                canvas.line((left+x, 250, left+x, 258), fill=color, width=2)
        label(left+78, 210, title, 26, color, True)
        label(left+78, 268, flag, 20, WHITE)
    label(33, 363, 'Example timeline', 20, WHITE, True)
    pos = (79, 418, 707, 884)
    canvas.line((pos[0], 420, pos[-1], 420), fill='#597084', width=3)
    for x in pos:
        canvas.ellipse((x-5, 415, x+5, 425), fill=MUTED)
    marker = pos[0] + (pos[-1] - pos[0]) * min(t / 8.7, 1)
    canvas.ellipse((marker-9, 411, marker+9, 429), fill=AI)
    for x, txt in [(32, 'Both flags arrive'), (349, 'A sends its flag'), (600, 'Both commit'), (793, 'Bit arrives at B')]:
        label(x, 444, txt, 17, MUTED)
    label(33, 493, 'The bit arrives after commitment. How else could two local actions fit both clues?', 20, AI)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('--poster', type=Path)
    args = parser.parse_args()
    if args.poster:
        draw_frame(7).save(args.poster)
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt',
           'rgb24', '-s', f'{WIDTH}x{HEIGHT}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
           '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(args.video)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(FPS * SECONDS):
            encoder.stdin.write(draw_frame(i / FPS).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit('FFmpeg failed')


if __name__ == '__main__':
    main()
