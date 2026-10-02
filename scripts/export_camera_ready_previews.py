"""Export PNG previews from the exact editable camera-ready SVG masters."""
from pathlib import Path
import argparse
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--paper', type=Path)
    parser.add_argument('--width', type=int, default=1600)
    args = parser.parse_args()
    if args.width <= 0:
        parser.error('--width must be positive')
    for svg in sorted((ROOT/'figures_camera_ready').glob('*.svg')):
        png = svg.with_suffix('.png')
        subprocess.run(['inkscape',str(svg),'--export-type=png',
                        '--export-width='+str(args.width),
                        '--export-filename='+str(png)],check=True,capture_output=True)
        if args.paper:
            shutil.copy2(png,args.paper/'figs'/png.name)


if __name__ == '__main__':
    main()
