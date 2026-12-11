"""Rebuild the eight workshop figures from the archived data and editable concept drawings."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
BUILDERS = ('build_camera_ready_evidence.py', 'make_robot_pilot_assets_v1.py',
            'repair_concept_layout.py', 'classify_camera_ready_vectors.py',
            'export_camera_ready_previews.py', 'write_complete_role_cube.py')
INPUTS = ('results/reference_v2/seed_metrics.csv', 'results/reference_v2/learning_curves.csv',
          'results/camera_ready_sensitivity/summary.csv', 'results/robot_pilot_v1/protocol_bounds.csv',
          'results/robot_pilot_v1/seed_metrics.csv', 'results/robot_pilot_v1/config_resolved.json')


def main():
    if shutil.which('inkscape') is None:
        raise SystemExit('Install Inkscape and add its command to PATH to rebuild the final vector and PNG exports.')
    destination = ROOT / 'build/gallery'
    destination.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as tmp:
        stage = Path(tmp)
        # The original builders use fixed paths for some outputs. Give them a private copy of their inputs.
        for name in (*INPUTS, *(f'scripts/{name}' for name in BUILDERS)):
            (stage / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, stage / name)
        vectors = Path('artifacts/camera_ready_layout/input_vectors')
        shutil.copytree(ROOT / vectors, stage / vectors)
        env = dict(os.environ, PYTHONPATH=str(ROOT / 'src'), MPLCONFIGDIR=str(stage / 'mpl-cache'))

        def run(*args):
            subprocess.run([sys.executable, *args], cwd=stage, env=env, check=True)

        run('-m', 'qcotrust.cli', 'verify', '--root', str(ROOT))
        sensitivity = 'results/camera_ready_sensitivity/summary.csv'
        record = ROOT / 'results/camera_ready_sensitivity/source_data_mapping_camera_ready.json'
        expected = json.loads(record.read_text(encoding='utf-8'))['sources'][sensitivity]
        with (stage / sensitivity).open('rb') as summary:
            if hashlib.file_digest(summary, 'sha256').hexdigest() != expected:
                raise ValueError('The sensitivity summary differs from its archived checksum.')

        # Figures 2–4 use the original CLI cited in the camera-ready evidence guide.
        run('-m', 'qcotrust.cli', 'figures', '--results', 'results/reference_v2', '--output', 'figures_camera_ready')
        run('scripts/make_robot_pilot_assets_v1.py', '--output', 'figures_camera_ready')
        run('scripts/build_camera_ready_evidence.py', '--paper', 'paper')
        run('scripts/write_complete_role_cube.py', '--paper', 'paper')
        for item in (stage / 'paper/figs').glob('fig_camera_ready_sensitivity.*'):
            shutil.copyfile(item, stage / 'figures_camera_ready' / item.name)
        run('scripts/repair_concept_layout.py', '--paper', 'paper')
        run('scripts/classify_camera_ready_vectors.py', 'figures_camera_ready')
        run('scripts/export_camera_ready_previews.py')

        # Check the whole set before updating the reader's generated files.
        originals = ROOT / 'figures_camera_ready'
        masters = sorted(p.stem for p in originals.glob('fig_*.svg'))
        rebuilt = stage / 'figures_camera_ready'
        if len(masters) != 8 or sorted(p.stem for p in rebuilt.glob('fig_*.svg')) != masters:
            raise RuntimeError('The regenerated gallery differs from the eight published figure names.')
        exports = [rebuilt / f'{stem}.{ext}' for stem in masters for ext in ('svg', 'pdf', 'png')]
        if any(not p.is_file() or p.stat().st_size == 0 for p in exports):
            raise RuntimeError('A figure export is missing or empty.')
        destination.mkdir(exist_ok=True)
        for asset in exports:
            os.replace(asset, destination / asset.name)
        shutil.copytree(stage / 'paper/tabs', destination / 'tables', dirs_exist_ok=True)
    print('Rebuilt 8 figures in SVG, PDF and PNG in build/gallery, with generated tables in build/gallery/tables.')


if __name__ == '__main__':
    main()
