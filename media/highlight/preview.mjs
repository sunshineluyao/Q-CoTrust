import { spawnSync } from 'node:child_process';
import { mkdtempSync, renameSync, rmSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

// Keep the full 30-second running time. A shared palette keeps the chart colors stable.
export function writePreview(film, preview) {
  const tmp = mkdtempSync(path.join(path.dirname(preview), '.gif-'));
  try {
    const output = path.join(tmp, 'highlight.gif');
    const filter = [
      '[0:v]fps=10,scale=800:-2:flags=lanczos,split[a][b]',
      '[a]palettegen=stats_mode=full:max_colors=256[p]',
      '[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
    ].join(';');
    const result = spawnSync('ffmpeg', [
      '-hide_banner', '-loglevel', 'error', '-i', film, '-an',
      '-filter_complex_threads', '2', '-filter_complex', filter, '-loop', '0', output,
    ], { stdio: 'inherit' });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error('FFmpeg could not build the animated preview');
    renameSync(output, preview);
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
}

const script = fileURLToPath(import.meta.url);
if (process.argv[1] && path.resolve(process.argv[1]) === script) {
  const dir = path.dirname(script);
  writePreview(path.join(dir, 'Q-CoTrust-30s.mp4'), path.join(dir, 'Q-CoTrust-30s.gif'));
}
