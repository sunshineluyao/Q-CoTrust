// Compose the field studio, two data-driven Wanim charts, and the paper card.
// Run from any directory after following README.md in this folder.
import { spawn, spawnSync } from 'node:child_process';
import { once } from 'node:events';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createCanvas, GlobalFonts, loadImage } from '@napi-rs/canvas';
import { Create, Dot, Line, PreviewCamera, drawVmobject, linear, setCanvasTransform } from '@wanimjs/wanim';
import QRCode from 'qrcode';
import { writePreview } from './preview.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '../..');
const build = path.join(root, 'build/highlight');
const stage = process.env.QCOTRUST_STAGE || path.join(build, 'studio');
const stillsOnly = process.argv.includes('--stills');
const film = path.join(here, 'Q-CoTrust-30s.mp4');
const paper = 'https://openreview.net/forum?id=meGaGboi1G';
const W = 1920,
  H = 1080,
  fps = 24,
  seconds = 30;
const p = {
  white: '#F6F4FC',
  light: '#D3D7E8',
  dim: '#A3ACC5',
  ink: '#13162B',
  grid: '#41465F',
  rail: '#363B56',
  mint: '#85EACB',
  lilac: '#C6B3FF',
  amber: '#FFD18D',
};

// Explicit paths let a collaborator substitute the same fonts on any system.
function fontFile(variable, family, style, alias) {
  const match = spawnSync('fc-match', ['-f', '%{file}', family + ':style=' + style], { encoding: 'utf8' });
  const file = process.env[variable] || match.stdout?.trim();
  return file && GlobalFonts.registerFromPath(file, alias) ? '"' + alias + '"' : 'sans-serif';
}
const head = fontFile('QCOTRUST_TITLE_FONT', 'Barlow Condensed', 'Bold', 'FilmHead');
const body = fontFile('QCOTRUST_BODY_FONT', 'Inter', 'Regular', 'FilmBody');
const bold = fontFile('QCOTRUST_BOLD_FONT', 'Inter', 'Bold', 'FilmBold');

async function table(rel) {
  const [header, ...lines] = (await fs.readFile(path.join(root, rel), 'utf8')).trim().split(/\r?\n/);
  const keys = header.split(',');
  return lines.map((line) => Object.fromEntries(line.split(',').map((v, i) => [keys[i], v])));
}
function exactlyOne(rows, predicate, name) {
  const found = rows.filter(predicate);
  if (found.length !== 1) throw Error('Expected exactly one data row for ' + name);
  return found[0];
}
function fraction(value) {
  for (let denominator = 1; denominator <= 108; denominator++) {
    const numerator = Math.round(value * denominator);
    if (Math.abs(numerator / denominator - value) < 1e-8) return numerator + '/' + denominator;
  }
  throw Error('Expected a simple exact probability, received ' + value);
}
const protocols = await table('results/robot_pilot_v1/protocol_bounds.csv');
const scenarios = [
  ['classical_no_communication', 'Conventional rule', 'No message', p.mint],
  ['ideal_quantum_no_communication', 'Shared quantum pair', 'Ideal pair, no message', p.lilac],
  ['classical_one_way_one_bit', 'One timely message', 'One yes-or-no bit', p.amber],
].map(([key, title, detail, color]) => {
  const row = exactlyOne(protocols, (r) => r.protocol === key, key);
  const value = Number(row.success_probability);
  if (!(value > 0 && value <= 1)) throw Error('Invalid meeting probability');
  return { title, detail, color, value, ratio: fraction(value), percent: (value * 100).toFixed(1) + '%' };
});
const contrasts = await table('results/camera_ready_sensitivity/matched_role_contrasts.csv');
const comparisons = [
  ['111--000', 'Conventional team', 'Without the extra safeguards', p.mint],
  ['111--001', 'Conventional team', 'With equal safeguards', p.lilac],
].map(([key, title, detail, color]) => {
  const row = exactlyOne(contrasts, (r) => r.adapter === 'all' && r.contrast === key, key);
  const mean = Number(row.mean),
    low = Number(row.ci95_low),
    high = Number(row.ci95_high);
  if (!(low <= mean && mean <= high && low >= -0.02 && high <= 0.1))
    throw Error('Check the interval and update the axis for ' + key);
  return { title, detail, color, mean, low, high, pairs: Number(row.n_pairs) };
});
const sign = (n, decimals = 3) => (n < 0 ? '−' : n > 0 ? '+' : '') + Math.abs(n).toFixed(decimals);
const matched = comparisons[1];
const matchedReading =
  matched.low <= 0 && matched.high >= 0
    ? 'either team could lead'
    : matched.low > 0
      ? 'the full system leads'
      : 'the conventional team leads';
const clamp = (x) => Math.max(0, Math.min(1, x));
function ease(x) {
  const t = clamp(x);
  return t * t * (3 - 2 * t);
}

const canvas = createCanvas(W, H),
  ctx = canvas.getContext('2d');
const overlay = createCanvas(W, H),
  g = overlay.getContext('2d');
const layer = createCanvas(W, H),
  b = layer.getContext('2d');
const units = 100;
const cam = new PreviewCamera({
  pixel_width: W,
  pixel_height: H,
  frame_width: W / units,
  frame_height: H / units,
  cairo_line_width_multiple: 1 / units,
});
setCanvasTransform(g, cam);
const world = (x, y) => [(x - W / 2) / units, (H / 2 - y) / units, 0];
function animatedLine(x, y, x2, y2, color, width) {
  const shape = new Line(world(x, y), world(x2, y2), { color, stroke_width: width });
  const animation = new Create(shape, { rate_func: linear });
  animation.begin();
  return (alpha) => {
    if (alpha <= 0) return;
    animation.interpolate(ease(alpha));
    drawVmobject(g, cam, shape);
  };
}
function dot(x, y, radius, color) {
  return new Dot(world(x, y), radius / units, 0, 1, color);
}
function paintDot(shape) {
  drawVmobject(g, cam, shape);
}
function clearGraph() {
  g.save();
  g.resetTransform();
  g.clearRect(0, 0, W, H);
  g.restore();
}
function text(value, x, y, size, color = p.white, family = body, align = 'left') {
  ctx.font = size + 'px ' + family;
  ctx.textAlign = align;
  ctx.textBaseline = 'alphabetic';
  ctx.fillStyle = color;
  ctx.fillText(value, x, y);
}
function rule(x1, y1, x2, y2, color, width = 2, context = ctx) {
  context.beginPath();
  context.moveTo(x1, y1);
  context.lineTo(x2, y2);
  context.lineWidth = width;
  context.strokeStyle = color;
  context.stroke();
}
function round(x, y, w, h, r) {
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
}
function triangle(context, x, y, scale) {
  const pt = [
    [0, 34],
    [18, 1],
    [38, 34],
  ].map(([a, d]) => [x + a * scale, y + d * scale]);
  [p.mint, p.lilac, p.amber].forEach((col, i) => {
    const [xa, ya] = pt[i],
      [xb, yb] = pt[(i + 1) % 3];
    rule(xa, ya, xb, yb, p.grid, 2.5 * scale, context);
    context.fillStyle = col;
    context.beginPath();
    context.arc(xa, ya, 3.6 * scale, 0, Math.PI * 2);
    context.fill();
  });
}
const bg = b.createLinearGradient(0, 0, W, H);
bg.addColorStop(0, '#101628');
bg.addColorStop(0.55, '#181B34');
bg.addColorStop(1, '#282037');
b.fillStyle = bg;
b.fillRect(0, 0, W, H);
triangle(b, 92, 63, 1);
function base(kicker) {
  ctx.drawImage(layer, 0, 0);
  text('Q-CoTrust', 151, 96, 38, p.white, bold);
  text(kicker, W - 92, 91, 29, p.light, body, 'right');
  rule(92, 132, W - 92, 132, p.grid, 2);
}
function small(textValue, x, y, color = p.mint) {
  text(textValue, x, y, 29, color, bold);
}
function heading(value, y = 287) {
  text(value, 96, y, 105, p.white, head);
}

const stageInfo = JSON.parse(await fs.readFile(path.join(stage, 'stage.json'), 'utf8'));
if (stageInfo.frames !== 97 || stageInfo.fps !== 12) throw Error('Render all 97 studio frames at 12 fps');
const available = (await fs.readdir(stage)).filter((x) => /^stage-\d{3}\.jpg$/.test(x)).sort();
if ((!stillsOnly && available.length !== stageInfo.frames) || !available.length)
  throw Error('Studio frames are missing');
const indices = available.map((v) => Number(v.slice(6, 9)));
const stageCache = new Map();
async function studioFrame(id) {
  if (stillsOnly && !indices.includes(id))
    id = indices.reduce((a, v) => (Math.abs(v - id) < Math.abs(a - id) ? v : a));
  if (!stageCache.has(id)) {
    if (stageCache.size > 3) stageCache.delete(stageCache.keys().next().value);
    const file = path.join(stage, 'stage-' + String(id).padStart(3, '0') + '.jpg');
    stageCache.set(id, await loadImage(file));
  }
  return stageCache.get(id);
}
async function opening(t) {
  base('The triangle game');
  small('Human-supervised robot coordination', 96, 248);
  text('Can two', 90, 392, 145, p.white, head);
  text('robots meet', 90, 525, 145, p.white, head);
  text('in one move?', 90, 658, 145, p.white, head);
  const cue = (alpha, lines) => {
    if (alpha <= 0) return;
    ctx.save();
    ctx.globalAlpha = alpha;
    text(lines[0], 97, 779, 43, p.light);
    text(lines[1], 97, 837, 43, p.light);
    ctx.restore();
  };
  cue(1 - ease((t - 3.85) / 0.16), ['A human sets the rules.', 'Each robot sees its own corner.']);
  cue(ease((t - 4.01) / 0.16), ['Each must take one edge.', 'Both choose the same corner.']);
  const x = 823,
    y = 185,
    w = 1005,
    h = 754;
  ctx.save();
  round(x, y, w, h, 26);
  ctx.clip();
  const f = Math.min(96, t * 12);
  const lo = Math.floor(f),
    blend = f - lo;
  ctx.drawImage(await studioFrame(lo + 1), x, y, w, h);
  if (blend > 0.001 && lo < 96) {
    ctx.globalAlpha = blend;
    ctx.drawImage(await studioFrame(lo + 2), x, y, w, h);
  }
  ctx.restore();
  round(x, y, w, h, 26);
  ctx.strokeStyle = p.grid;
  ctx.lineWidth = 2;
  ctx.stroke();
  text('One possible play in the triangle game', x + w, 993, 32, p.dim, body, 'right');
}
const xP = 673,
  wP = 793,
  ysP = [468, 637, 806];
const proShapes = scenarios.map((r, i) => ({
  line: animatedLine(xP, ysP[i], xP + wP * r.value, ysP[i], r.color, 14),
  tip: dot(xP + wP * r.value, ysP[i], 11, r.color),
}));
function chances(t) {
  base('Two-robot game  /  exact probabilities');
  heading('How often do the robots meet?');
  text('Chance of meeting after one move, across all starting positions', 98, 355, 39, p.light);
  clearGraph();
  for (let i = 0; i < scenarios.length; i++) {
    const r = scenarios[i],
      y = ysP[i],
      a = clamp((t - 0.25 - i * 0.48) / 1.05);
    text(r.title, 99, y + 1, 45, p.white, bold);
    text(r.detail, 100, y + 51, 35, p.dim);
    rule(xP, y, xP + wP, y, p.rail, 5);
    proShapes[i].line(a);
    if (a >= 0.99) paintDot(proShapes[i].tip);
    ctx.save();
    ctx.globalAlpha = ease((a - 0.27) / 0.73);
    text(r.ratio, 1605, y + 20, 66, r.color, head, 'right');
    text(r.percent, 1826, y + 15, 43, p.white, bold, 'right');
    ctx.restore();
  }
  ctx.drawImage(overlay, 0, 0);
  [0, 0.5, 1].forEach((n) => {
    rule(xP + wP * n, 872, xP + wP * n, 887, p.dim, 2);
    text(Math.round(n * 100) + '%', xP + wP * n, 925, 30, p.dim, body, 'center');
  });
  rule(96, 957, 1826, 957, p.grid);
  text(
    'A shared quantum pair can link the robots’ choices without carrying a message.',
    98,
    1019,
    36,
    p.light,
  );
}
const xC = 759,
  wC = 770,
  ysC = [527, 724];
const axis = (value) => xC + ((value + 0.02) / 0.12) * wC;
const effectShapes = comparisons.map((r, i) => {
  const y = ysC[i];
  return {
    interval: animatedLine(axis(r.low), y, axis(r.high), y, r.color, 7),
    caps: [r.low, r.high].map((v) => animatedLine(axis(v), y - 14, axis(v), y + 14, r.color, 4)),
    point: dot(axis(r.mean), y, 12, r.color),
  };
});
function effects(t) {
  base('Separate human–AI team simulation');
  heading('What changes with equal safeguards?');
  text(
    'Full system minus conventional team at the default prices, in points per task after costs',
    98,
    355,
    37,
    p.light,
  );
  const gridY = 842;
  for (const tick of [-0.02, 0, 0.04, 0.08, 0.1]) {
    rule(axis(tick), 432, axis(tick), gridY, tick === 0 ? p.light : p.rail, tick === 0 ? 3 : 1);
    text(
      tick === 0 ? '0' : sign(tick, 2),
      axis(tick),
      gridY + 54,
      29,
      tick === 0 ? p.white : p.dim,
      body,
      'center',
    );
  }
  text('Equal value', axis(0), 413, 27, p.light, body, 'center');
  text('Mean and 95% interval', 1827, 413, 27, p.light, body, 'right');
  clearGraph();
  for (let i = 0; i < comparisons.length; i++) {
    const r = comparisons[i],
      y = ysC[i],
      a = clamp((t - 0.18 - i * 1.12) / 0.74);
    text(r.title, 99, y - 11, 43, p.white, bold);
    text(r.detail, 99, y + 43, 35, r.color);
    effectShapes[i].interval(a);
    if (a >= 0.2) paintDot(effectShapes[i].point);
    effectShapes[i].caps.forEach((cap) => cap(clamp((a - 0.55) / 0.45)));
    ctx.save();
    ctx.globalAlpha = ease(a);
    text(sign(r.mean), 1827, y + 18, 69, r.color, head, 'right');
    text(sign(r.low) + ' to ' + sign(r.high), 1827, y + 64, 29, p.light, body, 'right');
    ctx.restore();
  }
  ctx.drawImage(overlay, 0, 0);
  rule(96, 922, 1826, 922, p.grid);
  const n = comparisons[1].pairs;
  text(
    'With equal checks, backup and access to human review, ' + matchedReading + '.',
    98,
    977,
    37,
    p.white,
    bold,
  );
  text('Estimates average three scenarios across ' + n + ' paired runs.', 98, 1031, 31, p.dim);
}
const qr = QRCode.create(paper, { errorCorrectionLevel: 'M' }).modules;
function close() {
  base('Luyao Zhang  /  Duke Kunshan University');
  small('Q-CoTrust  /  Reproduce the study', 98, 269);
  text('What would a quantum', 90, 442, 122, p.white, head);
  text('pair be worth to you?', 90, 577, 122, p.white, head);
  text('Give both teams the same safeguards.', 98, 729, 44, p.light);
  text('Then rerun the comparison at your prices.', 98, 794, 44, p.light);
  const scale = 9,
    total = (qr.size + 8) * scale,
    left = 1444,
    top = 288;
  ctx.fillStyle = '#FFFFFF';
  ctx.fillRect(left, top, total, total);
  ctx.fillStyle = '#101426';
  for (let row = 0; row < qr.size; row++)
    for (let col = 0; col < qr.size; col++) {
      if (qr.get(row, col)) ctx.fillRect(left + (col + 4) * scale, top + (row + 4) * scale, scale, scale);
    }
  text('Read the paper', left + total / 2, top + total + 73, 40, p.white, bold, 'center');
  rule(96, 936, 1826, 936, p.grid);
  text(
    'Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark',
    98,
    1003,
    32,
    p.light,
  );
}
async function frame(t) {
  if (t < 8.25) await opening(t);
  else if (t < 16.75) chances(t - 8.25);
  else if (t < 25.5) effects(t - 16.75);
  else close();
}

function subtitles() {
  const cues = [
    [
      '00:00:00,000',
      '00:00:04,000',
      'A human sets the rules. Two robots each see\nonly their own corner of a triangle.',
    ],
    ['00:00:04,000', '00:00:08,250', 'They have one move to meet.\nHere, both choose the same corner.'],
    [
      '00:00:08,250',
      '00:00:12,500',
      'Across all starts, the best conventional rule\nwithout a message succeeds with probability ' +
        scenarios[0].ratio +
        '.',
    ],
    [
      '00:00:12,500',
      '00:00:16,750',
      'An ideal shared quantum pair gives ' +
        scenarios[1].ratio +
        '.\nOne timely yes-or-no message gives ' +
        scenarios[2].ratio +
        '.',
    ],
    [
      '00:00:16,750',
      '00:00:21,000',
      'In a separate human–AI simulation, the full system’s\nestimated gain is ' +
        sign(comparisons[0].mean) +
        ' points per task at default prices.',
    ],
    [
      '00:00:21,000',
      '00:00:25,500',
      'With equal safeguards the estimate is ' +
        sign(matched.mean) +
        '.\nThe 95% interval suggests ' +
        matchedReading +
        '.',
    ],
    [
      '00:00:25,500',
      '00:00:30,000',
      'What price would make a quantum pair worthwhile?\nRerun the comparison at your prices.',
    ],
  ];
  return cues
    .map(([start, end, copy], i) => i + 1 + '\n' + start + ' --> ' + end + '\n' + copy + '\n')
    .join('\n');
}

// An original score marks the start, comparison reveals, and final card.
function score() {
  const rate = 48000,
    samples = new Float32Array(rate * seconds);
  function tone(start, freq, duration, level) {
    const first = Math.round(start * rate),
      count = Math.floor(duration * rate);
    for (let i = 0; i < count && i + first < samples.length; i++) {
      const t = i / rate,
        e = Math.min(1, t / 0.025) * Math.exp((-4.3 * t) / duration) * Math.min(1, (duration - t) / 0.11);
      samples[first + i] +=
        level * e * (Math.sin(2 * Math.PI * freq * t) + 0.18 * Math.sin(2 * Math.PI * freq * 2 * t));
    }
  }
  [
    [0.16, 220, 1.9, 0.13],
    [0.38, 330, 1.7, 0.08],
    [2.12, 440, 0.58, 0.055],
    [6.36, 493.88, 1.4, 0.09],
    [6.54, 659.26, 1.8, 0.07],
    [8.46, 293.66, 1.3, 0.09],
    [9.03, 369.99, 1.3, 0.07],
    [9.58, 440, 1.55, 0.085],
    [16.93, 246.94, 1.5, 0.09],
    [18.05, 329.63, 1.65, 0.085],
    [25.62, 220, 2.4, 0.11],
    [25.92, 329.63, 2.7, 0.085],
    [26.24, 440, 2.9, 0.06],
  ].forEach((args) => tone(...args));
  const out = Buffer.alloc(44 + samples.length * 2);
  out.write('RIFF', 0);
  out.writeUInt32LE(out.length - 8, 4);
  out.write('WAVEfmt ', 8);
  out.writeUInt32LE(16, 16);
  out.writeUInt16LE(1, 20);
  out.writeUInt16LE(1, 22);
  out.writeUInt32LE(rate, 24);
  out.writeUInt32LE(2 * rate, 28);
  out.writeUInt16LE(2, 32);
  out.writeUInt16LE(16, 34);
  out.write('data', 36);
  out.writeUInt32LE(samples.length * 2, 40);
  for (let i = 0; i < samples.length; i++) out.writeInt16LE(Math.round(samples[i] * 32767), 44 + 2 * i);
  return out;
}
await fs.mkdir(build, { recursive: true });
if (stillsOnly) {
  for (const [label, t] of [
    ['question', 1.25],
    ['meeting', 6.9],
    ['odds', 14],
    ['safeguards', 23],
    ['paper', 28],
  ]) {
    await frame(t);
    await fs.writeFile(path.join(build, label + '.jpg'), canvas.toBuffer('image/jpeg', 92));
  }
} else {
  const wav = path.join(build, 'score.wav');
  await fs.writeFile(wav, score());
  const srt = path.join(build, 'narration.srt');
  await fs.writeFile(srt, subtitles());
  const temp = path.join(build, 'highlight.encoding.mp4');
  const processVideo = spawn(
    'ffmpeg',
    [
      '-hide_banner',
      '-loglevel',
      'warning',
      '-y',
      '-f',
      'rawvideo',
      '-pix_fmt',
      'rgba',
      '-s',
      W + 'x' + H,
      '-r',
      String(fps),
      '-i',
      'pipe:0',
      '-i',
      wav,
      '-i',
      srt,
      '-map',
      '0:v',
      '-map',
      '1:a',
      '-map',
      '2:s',
      '-c:v',
      'libx264',
      '-preset',
      'fast',
      '-crf',
      '22',
      '-threads',
      '4',
      '-pix_fmt',
      'yuv420p',
      '-color_primaries',
      'bt709',
      '-color_trc',
      'bt709',
      '-colorspace',
      'bt709',
      '-vf',
      'scale=out_color_matrix=bt709',
      '-c:a',
      'aac',
      '-b:a',
      '96k',
      '-c:s',
      'mov_text',
      '-metadata:s:s:0',
      'language=eng',
      '-disposition:s:0',
      '0',
      '-movflags',
      '+faststart',
      '-metadata',
      'title=Q-CoTrust | Can two robots meet in one move?',
      temp,
    ],
    { stdio: ['pipe', 'inherit', 'inherit'] },
  );
  const finished = once(processVideo, 'close');
  processVideo.stdin.on('error', () => {}); // The child exit code reports an encoder failure.
  for (let n = 0; n < fps * seconds; n++) {
    await frame(n / fps);
    if (n === 30) await fs.writeFile(path.join(build, 'cover.jpg'), canvas.toBuffer('image/jpeg', 92));
    const bytes = canvas.data();
    if (!processVideo.stdin.write(bytes))
      await Promise.race([
        once(processVideo.stdin, 'drain'),
        finished.then(() => {
          throw Error('FFmpeg closed early');
        }),
      ]);
  }
  processVideo.stdin.end();
  const [code] = await finished;
  if (code !== 0) throw Error('FFmpeg returned ' + code);
  const preview = path.join(build, 'Q-CoTrust-30s.gif');
  writePreview(temp, preview);
  await fs.copyFile(temp, film);
  await fs.copyFile(preview, path.join(here, 'Q-CoTrust-30s.gif'));
  await fs.copyFile(path.join(build, 'cover.jpg'), path.join(here, 'cover.jpg'));
  await fs.copyFile(srt, path.join(here, 'narration.srt'));
  console.log('Saved ' + film);
}
