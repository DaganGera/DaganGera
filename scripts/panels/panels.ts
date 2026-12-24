/*
  Draws the README panels, one frame at a time, from the site's own figure,
  machines, type and colours. capture.mjs opens this page and calls __frame(i).
    /panels.html?panel=hero      wide version
    /panels.html?panel=hero&m    phone version
*/
import '@fontsource-variable/anybody/wdth.css';
import '@fontsource-variable/host-grotesk/wght.css';
import * as THREE from 'three';
import { worlds, type WorldKey } from './content';
import { Figure, FIGURE_HEIGHT, type FigurePose } from './gl/figure';
import { Stage, type PageRect } from './gl/stage';
import { extras } from './gl/minis';

const q = new URLSearchParams(location.search);
const id = q.get('panel')!;
const m = q.has('m');

// every run draws the same frames
let a = 20261224;
Math.random = () => {
  a = (a + 0x6d2b79f5) | 0;
  let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};

const FPS = 24;
const clamp = (x: number) => Math.min(1, Math.max(0, x));
const ease = (x: number) => { x = clamp(x); return x * x * (3 - 2 * x); };
/* rises over [a,b], falls over [c,d], in seconds */
const hill = (t: number, a: number, b: number, c: number, d: number) => ease((t - a) / (b - a)) * (1 - ease((t - c) / (d - c)));

interface Man { pose: FigurePose; x: number; foot: number; h: number; yaw: number; depth?: number }
interface Panel {
  size: [number, number];
  secs: number;
  crop?: number; // keep only this much of the height
  start?: number; // the second the finished loop begins on: this is also the still
  world: WorldKey;
  title?: string[][];
  top?: number;
  gap?: number; // room left between two words, for the figure
  body?: (box: HTMLElement) => void;
  man?: Man;
  object?: { key: string; rect: PageRect };
  extra?: { key: string; rect: PageRect };
  deck?: 'cluster' | 'outro';
  warm?: number; // seconds run before the first frame
  step?: (t: number, s: Stage, f?: Figure) => void;
}

const el = (html: string) => { const d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstElementChild as HTMLElement; };
const stat = (n: string, words: string, o: { x?: number; r?: number; b: number; size: number; text: number; w: number }) => (box: HTMLElement) => {
  const pos = o.r !== undefined ? `right:${o.r}px` : `left:${o.x}px`;
  box.append(el(`<div class="stat" style="${pos};bottom:${o.b}px;width:${o.w}px"><b class="d" style="font-size:${o.size}px">${n}</b><p style="font-size:${o.text}px;margin-top:${o.text * 0.45}px">${words}</p></div>`));
};

const PLUM = new THREE.Color('#2A1023');
const CREAM = new THREE.Color('#FBEFDF');

const mini = (world: WorldKey, key: string, name: string, dy = 0, k = 1): Panel => ({
  size: [426, 440], secs: 5, world, warm: 3,
  extra: { key, rect: { cx: 213, cy: 180 + dy, w: 300 * k, h: 280 * k } },
  body: (box) => box.append(el(`<div class="d" style="left:24px;bottom:26px;font-size:55px">${name}</div>`)),
});

/* 1,089 squares of 10 KB: what one image moved before. 81 of them, a 9 by 9 corner, is what it moves now. */
const N33 = 33;
const CELL = 13;
const order = Array.from({ length: N33 * N33 }, () => Math.random());
let field: CanvasRenderingContext2D;
function drawField(gone: number) {
  field.clearRect(0, 0, N33 * CELL, N33 * CELL);
  for (let i = 0; i < N33 * N33; i++) {
    const [cx, cy] = [i % N33, Math.floor(i / N33)];
    const stays = cx < 9 && cy >= N33 - 9;
    const k = stays ? 1 : 1 - 0.8 * ease((gone * 1.25 - order[i]) / 0.25);
    field.globalAlpha = k;
    field.fillStyle = stays ? '#8E2A60' : '#4C7F99';
    field.fillRect(cx * CELL, cy * CELL, CELL - 2, CELL - 2);
  }
}
const TAX: [string, number][] = [['English', 1], ['Hindi', 2.05], ['Bengali', 2.2], ['Marathi', 2.33], ['Tamil', 2.58], ['Telugu', 2.85], ['Gujarati', 3.08], ['Kannada', 3.09], ['Malayalam', 3.13], ['Punjabi', 3.9], ['Odia', 3.92]];

const P: Record<string, Panel> = {
  triton: {
    size: [640, 780], secs: 7, start: 4.4, world: 'tide', warm: 0, title: [['Fewer trips'], ['to memory']], top: 32,
    body: (box) => {
      const c = document.createElement('canvas');
      c.width = c.height = N33 * CELL * 4;
      Object.assign(c.style, { left: '32px', top: '262px', width: `${N33 * CELL}px`, height: `${N33 * CELL}px` });
      field = c.getContext('2d')!;
      field.scale(4, 4);
      const label = (n: string, w: string, at: string) => el(`<div class="stat" style="left:482px;${at};width:150px"><b class="d" style="font-size:42px">${n}</b><p style="font-size:23px;margin-top:8px">${w}</p></div>`);
      box.append(c, label('10.89', 'MB for one image, before', 'top:262px'), label('0.81', 'MB once the kernel is fused', `top:${262 + 24 * CELL}px`));
    },
    step: (t) => drawField(hill(t, 1, 3.4, 5.4, 6.8)),
  },
  tokenizer: {
    size: [640, 780], secs: 1, start: 0, world: 'night', warm: 0, title: [['The tokenizer'], ['tax']], top: 32,
    body: (box) => {
      const [x0, w, y0, dy] = [160, 380, 262, 38.6];
      TAX.forEach(([name, v], i) => {
        const y = y0 + i * dy;
        const ends = i === 0 || i === TAX.length - 1;
        box.append(
          el(`<div style="left:32px;top:${y}px;font-size:23px;line-height:28px;font-weight:500">${name}</div>`),
          el(`<div style="left:${x0}px;top:${y + 3}px;width:${(w * v) / 3.92}px;height:22px;border-radius:0 4px 4px 0;background:${i ? '#FF8F6B' : '#FBEFDF'}"></div>`),
        );
        if (ends) box.append(el(`<div class="d" style="left:${x0 + (w * v) / 3.92 + 10}px;top:${y + 2}px;font-size:29px">${v}x</div>`));
      });
      box.append(el(`<p style="left:32px;bottom:26px;width:580px;font-size:23px;line-height:1.25;font-weight:500">Energy to decode the same sentence, against English</p>`));
    },
  },
  hero: {
    size: m ? [640, 640] : [1280, 690], crop: m ? 484 : 592, secs: 12, start: 0.6, world: 'scale', deck: 'cluster', warm: 4,
    title: [['Marcben'], ['James', 'Samuel']], gap: m ? 74 : 120,
    top: m ? 40 : 52,
    man: { pose: 'hero', x: m ? 320 : 640, foot: -1, h: m ? 292 : 420, yaw: 0.2 },
    step: (t, s) => {
      // lights on, the turntable brings the next machine round, lights off, only him, lights on again
      const off = t > 6.6 && t < 10;
      s.lit = off ? 0 : 1;
      const x = s as any;
      if (t > 8.6 && t < 8.7) x.turn = x.step = 0; // nobody sees it: the machines are down
      if (t > 1.2 && t < 1.25) x.turn = 1;
    },
  },
  hello: {
    size: m ? [640, 640] : [1280, 690], crop: m ? 484 : 600, secs: 8, start: 1.2, world: 'sprout', deck: 'outro', warm: 4,
    title: [['Say', 'hello']], gap: m ? 110 : 215, top: m ? 40 : 50,
    man: { pose: 'contact', x: m ? 320 : 640, foot: -1, h: m ? 300 : 430, yaw: -0.05 },
  },
  spottap: {
    size: m ? [640, 780] : [1280, 640], secs: 9, start: 5.2, world: 'temper', warm: 3, title: [['SPOT-TAP']], top: m ? 32 : 34,
    man: m ? { pose: 'spot', x: 120, foot: 590, h: 300, yaw: 0.34 } : { pose: 'spot', x: 235, foot: 606, h: 350, yaw: 0.34 },
    object: { key: 'plate', rect: m ? { cx: 402, cy: 400, w: 395, h: 420 } : { cx: 640, cy: 418, w: 520, h: 420 } },
    body: m ? stat('+11.2 points', 'over its training-free counterpart', { x: 32, b: 34, size: 74, text: 34, w: 590 })
      : stat('+11.2', 'points over its training-free counterpart', { r: 40, b: 42, size: 74, text: 25, w: 250 }),
    step: (t, s) => (s.progress.plate = hill(t, 0.2, 4.6, 6.4, 8.8)),
  },
  emergent: {
    size: [640, 780], secs: 9, start: 5.5, world: 'agar', warm: 1, title: [['Emergent'], ['attention']], top: 32,
    man: { pose: 'emergent', x: 120, foot: m ? 730 : 590, h: 330, yaw: 0.95 },
    object: { key: 'dish', rect: m ? { cx: 390, cy: 520, w: 480, h: 440 } : { cx: 400, cy: 445, w: 440, h: 370 } },
    body: m ? undefined : stat('81.91%', 'on CIFAR-100, with a quarter of the parameters Swin-Tiny needs', { x: 32, b: 32, size: 64, text: 25, w: 560 }),
    step: (t, s) => {
      if (t < 0.03) (s.actors.dish as any).w = 0; // wipe it, and let it grow again
      s.progress.dish = 0.15 + 0.7 * ease(t / 9);
    },
  },
  prga: {
    size: [640, 780], secs: 9, start: 4.4, world: 'skin', warm: 3, title: [['PRGA']], top: 32,
    man: { pose: 'prga', x: 112, foot: m ? 740 : 610, h: m ? 330 : 290, yaw: 0.12 },
    object: { key: 'onion', rect: m ? { cx: 382, cy: 520, w: 480, h: 480 } : { cx: 394, cy: 452, w: 470, h: 410 } },
    body: m ? undefined : stat('0.890', 'macro-F1 from four photos of each kind of onion', { x: 32, b: 32, size: 64, text: 25, w: 560 }),
    step: (t, s) => (s.progress.onion = hill(t, 0.2, 4.6, 5.8, 8.8)),
  },
  syshealth: {
    size: m ? [640, 780] : [1280, 640], secs: 8, start: 4, world: 'mask', warm: 3, title: [['SysHealth+']], top: m ? 38 : 48,
    man: m ? { pose: 'sys', x: 112, foot: 548, h: 310, yaw: 0.2 } : { pose: 'sys', x: 1040, foot: 606, h: 350, yaw: -0.2 },
    object: { key: 'drive', rect: m ? { cx: 408, cy: 368, w: 400, h: 380 } : { cx: 660, cy: 452, w: 560, h: 318 } },
    body: m ? stat('Winner', 'Cyber Guardians ’26, a national hackathon', { x: 32, b: 34, size: 74, text: 34, w: 590 })
      : stat('Winner', 'Cyber Guardians ’26, a national hackathon', { x: 40, b: 42, size: 74, text: 25, w: 290 }),
    step: (t, s) => (s.progress.drive = hill(t, 0.2, 3.6, 5.2, 7.8)),
  },
  phishguard: mini('vinyl', 'hook', 'PhishGuard'),
  medikiosk: mini('sprout', 'stethoscope', 'MediKiosk'),
  shoal: mini('tide', 'shoal', 'SHOAL', 0, 1.12),
  kalaisol: mini('agar', 'dictionary', 'KalaiSol'),
  gesturecanvas: mini('scale', 'stroke', 'GestureCanvas', 0, 1.1),
  safelobby: mini('temper', 'bubbles', 'SafeLobby'),
};

const panel = P[id];
const [W, H] = panel.size;
const world = worlds[panel.world];
const box = document.querySelector<HTMLElement>('#p')!;
const SHOWN = panel.crop ?? H;
Object.assign(box.style, { width: `${W}px`, height: `${SHOWN}px`, background: world.ground, color: world.ink });
box.append(el('<div id="pool" class="fill"></div>'), el('<div id="dark" class="fill"></div>'));

function setTitle(lines: string[][]) {
  const pad = W > 1000 ? 38 : 30;
  const t = el(`<div class="d" id="title" style="left:${pad}px;right:${pad}px;top:${panel.top}px;color:${world.title}"></div>`);
  box.append(t);
  const rows = lines.map((words) => {
    const l = el(`<div class="line">${words.map((w) => `<span>${w}</span>`).join('')}</div>`);
    l.style.fontSize = '100px';
    t.append(l);
    const w = [...l.children].reduce((s, c) => s + (c as HTMLElement).offsetWidth, 0) / 100;
    return { l, size: (t.clientWidth * 1.01 - (words.length > 1 ? panel.gap! : 0)) / w };
  });
  // the first name fills its own line; the lines of a project's title share one size
  const same = id !== 'hero';
  const least = Math.min(...rows.map((r) => r.size));
  rows.forEach((r) => {
    const s = Math.min(same ? least : r.size, W > 1000 ? 400 : 300);
    r.l.style.fontSize = `${s}px`;
  });
}

const canvas = document.createElement('canvas');
canvas.id = 'gl';
Object.assign(canvas.style, { height: `${H}px` });

async function main() {
  await Promise.all([document.fonts.load("800 80px 'Anybody Variable'"), document.fonts.load("500 20px 'Host Grotesk Variable'")]);
  if (panel.title) setTitle(panel.title);
  box.append(canvas);
  panel.body?.(box);
  const s = new Stage(canvas);
  const x = s as any;
  s.renderer.setPixelRatio(+(q.get('dpr') ?? 1));
  s.renderer.setSize(W, H, false);
  s.setWorld(world);
  if (!panel.deck && !panel.object && !panel.extra) canvas.style.display = 'none'; // a chart: no stage
  s.held = true;
  s.lit = 1;
  s.mode = panel.deck ?? panel.object?.key ?? panel.extra?.key ?? 'away';
  if (panel.object) s.place('solo', panel.object.key, panel.object.rect);
  if (panel.extra) {
    const e = extras[panel.extra.key];
    const spec = e.build({ renderer: s.renderer, emit: () => {}, scrollSpeed: () => 0 });
    const shadow = x.makeShadow();
    spec.group.visible = false;
    x.root.add(spec.group);
    s.extras[panel.extra.key] = { spec, q: new THREE.Quaternion().setFromEuler(new THREE.Euler(...e.tilt)), ext: e.ext, shadow, shadowSize: e.shadow, order: 0, w: 0 };
    s.seat(panel.extra.key, panel.extra.rect);
    const line = spec.group.getObjectByName('line');
    if (line) line.visible = true;
  }

  let fig: Figure | undefined;
  if (panel.man) {
    const man = panel.man;
    fig = new Figure(false);
    fig.viewer = s.camera.position;
    fig.pose = man.pose;
    await fig.load('/figure/marcben.bin');
    const f = fig;
    const shadow = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: s.shadowTex, transparent: true, opacity: 0.42, depthWrite: false, color: '#12040d', toneMapped: false }));
    s.scene.add(f.group, shadow);
    f.group.visible = true;
    s.guest = {
      tick(dt, t) {
        const spot = panel.deck ? s.deckSpot() : undefined;
        const depth = spot?.depth ?? man.depth ?? 2.6;
        const foot = spot ? spot.y + 6 : man.foot;
        const k = (2 * (s.camera.position.z - depth) * Math.tan(THREE.MathUtils.degToRad(s.camera.fov / 2))) / H;
        const z = (man.h * k) / FIGURE_HEIGHT;
        const [px, py] = [(man.x - W / 2) * k, -(foot - H / 2) * k];
        f.group.scale.setScalar(z);
        f.group.position.set(px, py + (FIGURE_HEIGHT - 2.9) * z, depth);
        s.follow(px, py, FIGURE_HEIGHT * z, depth);
        f.group.rotation.y = man.yaw;
        const wide = man.pose === 'emergent' ? 1.45 : 1;
        shadow.position.set(px, py + 0.1 * z, depth - 0.3);
        shadow.scale.set(9.5 * z * wide, 2.3 * z * wide, 1);
        f.tick(dt, t);
        return true;
      },
    };
  }

  const dark = document.querySelector<HTMLElement>('#dark')!;
  const title = document.querySelector<HTMLElement>('#title');
  const c = new THREE.Color();
  const N = Math.round(panel.secs * FPS);
  let clock = 0;
  const run = (i: number) => {
    const t = (((i % N) + N) % N) / FPS;
    panel.step?.(t, s, fig);
    // two small steps a frame: the springs were tuned for 60 a second
    for (let j = 0; j < 2; j++) s.tick((clock += 0.5 / FPS), 0.5 / FPS);
    if (id === 'hero') {
      const lit = x.level as number;
      dark.style.opacity = `${1 - ease(lit)}`;
      if (title) title.style.color = `#${c.copy(CREAM).lerp(PLUM, ease(lit)).getHexString()}`;
    }
  };
  s.snap();
  for (let i = -Math.round((panel.warm ?? 2) * FPS); i < 0; i++) run(i);
  let next = 0;
  Object.assign(window, {
    __info: { w: W, h: SHOWN, frames: N, start: Math.round((panel.start ?? 0) * FPS), fps: FPS },
    __frame: (i: number) => { while (next <= i) run(next++); },
  });
}
main().catch((e) => { console.error(e); (window as any).__fail = String(e); });
