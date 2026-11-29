import React from 'react';
import {C} from '../theme';
import {draw, lerp, life, pulse, ramp, rnd} from '../anim';
import {Figure, Ground, Label, Orb, Pool} from './Primitives';
import type {SceneProps} from './Scenes';

// Long video 02: the three men trapped in the cave (Bukhari 2272, Muslim 2743). Same 1080 x 1920 stage: centre x 540,
// ground y 860. Ordinary people of an earlier nation, drawn as faceless line figures. No prophet, companion or angel.
const G = 860;
const WARM = '#f3e2b8';
const cueAt = (cue: Record<string, number>, k: string, f: number, len = 14) => (cue[k] !== undefined ? ramp(f, cue[k], cue[k] + len) : 0);
const ease = (t: number) => t * t * (3 - 2 * t);

// an irregular boulder centred on (0, 0), about 150 wide and 170 tall at s = 1
const Rock: React.FC<{x: number; y: number; s?: number; o?: number; rot?: number; stroke?: string}> = ({x, y, s = 1, o = 1, rot = 0, stroke = C.line}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={o}>
    <path d="M -70 60 L -78 -10 L -52 -62 L -6 -86 L 44 -70 L 76 -22 L 70 44 L 30 84 L -34 86 Z" fill="#0a0d10" stroke={stroke} strokeWidth={3 / s}
      strokeLinejoin="round" />
    <path d="M -40 -30 L -12 -6 L -30 30 M 20 -44 L 34 -8 L 14 22" fill="none" stroke={C.lineDim} strokeWidth={2 / s} strokeLinecap="round" />
  </g>
);

// simple grazing animals in line art, about 60 wide at s = 1, standing on y
const Animal: React.FC<{kind: number; x: number; y: number; s?: number; color?: string; o?: number; dir?: number}> = ({kind, x, y, s = 1, color = WARM, o = 1, dir = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s * dir} ${s})`} opacity={o} stroke={color} strokeWidth={2.6 / s} fill="none" strokeLinecap="round" strokeLinejoin="round">
    {kind === 0 && (
      // camel: a hump, a long neck
      <>
        <path d="M -26 -30 Q -14 -62 0 -34 Q 10 -30 22 -34 L 30 -64 L 42 -66" />
        <path d="M -26 -30 L -26 0 M -14 -30 L -14 0 M 12 -32 L 12 0 M 22 -34 L 22 0" />
      </>
    )}
    {kind === 1 && (
      // cow: a long body, small horns
      <>
        <rect x={-26} y={-34} width={48} height={20} rx={8} />
        <path d="M 22 -30 L 34 -36 L 34 -22 L 22 -20 M 32 -38 L 30 -44 M 36 -36 L 40 -42" />
        <path d="M -20 -14 L -20 0 M -8 -14 L -8 0 M 8 -14 L 8 0 M 18 -14 L 18 0" />
      </>
    )}
    {kind === 2 && (
      // sheep: a round woolly body
      <>
        <ellipse cx={-2} cy={-22} rx={18} ry={12} />
        <circle cx={20} cy={-26} r={6} />
        <path d="M -10 -11 L -10 0 M 6 -11 L 6 0" />
      </>
    )}
  </g>
);

// sincerity is drawn as a small light at the chest (the heart), never a ring or a light above the head
const Heart: React.FC<{x: number; y?: number; s?: number; o?: number; f: number}> = ({x, y = G, s = 1, o = 1, f}) => (
  <Orb x={x} y={y - 57 * s} r={4.5 + 1.2 * pulse(f, 80)} o={o} />
);

const Coin: React.FC<{x: number; y: number; r?: number; o?: number}> = ({x, y, r = 9, o = 1}) => (
  <circle cx={x} cy={y} r={r} fill="rgba(242,190,80,0.25)" stroke={C.gold} strokeWidth={2.4} opacity={o} filter="url(#glowGold)" />
);

// the mountain seen from outside, with the cave's mouth at its foot
const Mountain: React.FC<{open: number}> = ({open}) => (
  <g>
    <path d={`M 90 ${G} L 330 ${G - 300} L 470 ${G - 226} L 640 ${G - 372} L 990 ${G} Z`} fill="rgba(5,9,13,0.5)" stroke={C.lineDim} strokeWidth={2.6}
      strokeLinejoin="round" />
    <path d={`M 470 ${G} L 470 ${G - 96} Q 540 ${G - 170} 610 ${G - 96} L 610 ${G} Z`} fill={`rgba(242,190,80,${0.05 + 0.3 * open})`} stroke={C.line}
      strokeWidth={2.6} />
  </g>
);

// 1. hook: three men walk into a cave; a rock comes down and shuts it; then three lights (three deeds)
export const CaveHook: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, a <= 3 ? 0 : 8, 12);
  const walkIn = ramp(f, a <= 3 ? -60 : a, (cue.rock ?? b) - 8);
  const fall = cue.rock !== undefined ? ramp(f, cue.rock, cue.rock + 9) : 0;
  const landed = cue.rock !== undefined ? ramp(f, cue.rock + 9, cue.rock + 30) : 0;
  const alone = cueAt(cue, 'alone', f, 30);
  const three = ['t1', 't2', 't3'].map((k) => cueAt(cue, k, f, 12));
  const shake = fall > 0 && landed < 1 ? Math.sin(f * 2.3) * 5 * (1 - landed) : 0;
  const dust = [];
  for (let i = 0; i < 16; i++) {
    const ang = Math.PI * (1.05 + 0.9 * rnd(i, 2));
    const d = 40 + 150 * landed * (0.4 + rnd(i, 5));
    dust.push(<circle key={i} cx={540 + Math.cos(ang) * d * 1.3} cy={G - 30 + Math.sin(ang) * d * 0.45} r={2 + rnd(i, 7) * 3} fill={C.dust}
      opacity={fall >= 1 ? 0.5 * (1 - landed) : 0} />);
  }
  return (
    <g opacity={o} transform={`translate(0 ${shake})`}>
      <Pool x={540} y={G - 240} r={420} o={0.18 * (1 - 0.6 * alone)} kind="cool" />
      <Mountain open={0.4 * (1 - fall)} />
      <path d={`M 60 ${G} L 1020 ${G}`} stroke={C.ground} strokeWidth={2.4} />
      {[0, 1, 2].map((i) => {
        const x = lerp(150 + i * 60, 505 + i * 22, walkIn);
        return <Figure key={i} x={x} y={G} s={0.62} pose={walkIn < 1 ? 'walk' : 'stand'} phase={f / 6 + i * 2} color={C.line}
          o={1 - ramp(walkIn, 0.82, 1)} />;
      })}
      <Rock x={540} y={lerp(G - 470, G - 74, fall * fall)} s={0.98} o={cue.rock !== undefined && f >= cue.rock - 1 ? 1 : 0} rot={lerp(-24, 4, fall)} />
      {dust}
      <Pool x={540} y={G - 70} r={170} o={0.28 * landed * (1 - 0.5 * three[2])} kind="red" />
      {three.map((v, i) => <Orb key={i} x={390 + i * 150} y={G - 200 - (i === 1 ? -20 : 0) - (i === 2 ? 70 : 0)} r={8 + 2 * pulse(f, 80, i * 20)} o={v} />)}
    </g>
  );
};

// 2. inside the cave: the three, the rock in the mouth. The rock opens in three steps (open1, open2, open3) and at the
// end they walk out. Also used for the first minutes inside: pushing (push), shouting (shout), turning to du'a (dua).
export const CaveInside: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const o1 = cueAt(cue, 'open1', f, 40), o2 = cueAt(cue, 'open2', f, 40), o3 = cueAt(cue, 'open3', f, 60);
  const open = 0.2 * ease(o1) + 0.22 * ease(o2) + 0.58 * ease(o3);
  const push = cue.push !== undefined ? ramp(f, cue.push, cue.push + 16) * (1 - ramp(f, cue.push + 70, cue.push + 90)) : 0;
  const shout = cue.shout !== undefined ? ramp(f, cue.shout, cue.shout + 80, (t: number) => t) : 0;
  const dua = cueAt(cue, 'dua', f, 24);
  const out = cueAt(cue, 'walk', f, 110);
  const mx = 800, mw = 150;                       // the mouth of the cave, on the right
  const rockX = mx + open * 190, rockRot = open * 38;
  const lit = Math.min(1, open * 1.6);
  return (
    <g opacity={o}>
      {/* light that comes in as the rock gives way */}
      <Pool x={mx} y={G - 150} r={160 + 520 * open} o={0.75 * lit} kind="gold" />
      <path d={`M 110 ${G} L 110 ${G - 190} Q 290 ${G - 410} 560 ${G - 400} Q 870 ${G - 390} 980 ${G - 190} L 980 ${G}`} fill="rgba(4,6,8,0.35)"
        stroke={C.lineDim} strokeWidth={2.6} />
      <path d={`M ${mx - mw / 2} ${G} L ${mx - mw / 2} ${G - 150} Q ${mx} ${G - 250} ${mx + mw / 2} ${G - 150} L ${mx + mw / 2} ${G} Z`}
        fill={`rgba(242,190,80,${0.75 * lit})`} stroke={C.line} strokeWidth={2.4} filter={lit > 0.1 ? 'url(#glowGold)' : undefined} />
      {open > 0.02 && (
        <path d={`M ${mx - mw / 2} ${G} L ${mx - mw / 2 - 420 * open} ${G + 70} L ${mx + mw / 2 - 160 * open} ${G + 70} L ${mx + mw / 2} ${G} Z`}
          fill={`rgba(242,190,80,${0.16 * lit})`} />
      )}
      <Ground y={G} x0={110} x1={980} />
      <Rock x={rockX} y={G - 104} s={1.24} rot={rockRot} stroke={open > 0.02 ? WARM : C.line} />
      {[0, 1, 2].map((i) => {
        const home = 300 + i * 120;
        const x = lerp(lerp(home, 610 + i * 34, push), 1090, ease(Math.max(0, out - i * 0.12)));
        const pose = out > 0.02 || (push > 0.05 && push < 0.99) ? 'walk' : dua > 0.5 && out === 0 ? 'bow' : 'stand';
        return (
          <g key={i}>
            <Figure x={x} y={G} s={0.98} pose={pose} phase={f / 6 + i * 2} color={out > 0.3 || dua > 0.5 ? WARM : C.line}
              o={1 - ramp(out, 0.75 + i * 0.06, 0.95 + i * 0.05)} />
            <Heart x={x} s={0.98} o={dua * (1 - ramp(out, 0.6, 0.9))} f={f + i * 30} />
          </g>
        );
      })}
      {/* a shout that nobody hears: rings that die against the walls */}
      {shout > 0 && shout < 1 && [0, 1, 2].map((k) => {
        const t = (shout * 3 - k) / 1.6;
        return t > 0 && t < 1 ? <circle key={k} cx={420} cy={G - 110} r={30 + t * 260} fill="none" stroke={C.lineDim} strokeWidth={2} opacity={0.7 * (1 - t)} /> : null;
      })}
    </g>
  );
};

// 3. the first deed: his old parents asleep, he stands all night with the cup, his children crying at his feet
export const Parents: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const home = cueAt(cue, 'home', f, 40);
  const kids = cueAt(cue, 'kids', f, 20);
  const dawnAt = cue.dawn ?? b;
  const night = ramp(f, cue.home ?? a, dawnAt, (t: number) => t);
  const dawn = cueAt(cue, 'dawn', f, 50);
  const wake = cueAt(cue, 'wake', f, 24);
  const dua = cueAt(cue, 'dua', f, 24);
  const manX = lerp(940, 640, ease(home));
  const stars = [];
  for (let i = 0; i < 26; i++) {
    stars.push(<circle key={i} cx={120 + rnd(i, 3) * 840} cy={G - 620 + rnd(i, 8) * 300} r={1.4 + rnd(i, 5) * 1.6} fill={C.line}
      opacity={(0.25 + 0.5 * pulse(f, 70 + i * 3, i * 13)) * (1 - dawn)} />);
  }
  const mxp = lerp(240, 860, night), myp = G - 500 - Math.sin(Math.PI * night) * 110;
  return (
    <g opacity={o}>
      {stars}
      <g opacity={1 - dawn}>
        <circle cx={mxp} cy={myp} r={30} fill="none" stroke={C.line} strokeWidth={2.4} opacity={0.75} />
        <circle cx={mxp + 13} cy={myp - 9} r={27} fill="#15110b" />
      </g>
      <Pool x={900} y={G - 40} r={240 + 380 * dawn} o={0.7 * dawn} kind="gold" />
      <Ground y={G} x0={160} x1={940} />
      {/* the parents' bed */}
      <path d={`M 230 ${G - 30} L 540 ${G - 30} M 250 ${G - 30} L 250 ${G} M 520 ${G - 30} L 520 ${G}`} stroke={C.lineDim} strokeWidth={3} fill="none" />
      <g opacity={1 - wake}>
        <Figure x={300} y={G - 32} s={0.82} pose="lie" color={C.line} />
        <Figure x={420} y={G - 32} s={0.82} pose="lie" color={C.line} />
        {[0, 1].map((k) => <Label key={k} x={330 + k * 120} y={G - 110 - 14 * pulse(f, 110, k * 40)} t="z" size={26} color={C.lineDim} weight={600}
          o={0.7 * (1 - dawn)} />)}
      </g>
      <g opacity={wake}>
        <Figure x={330} y={G} s={0.92} pose="bow" color={WARM} />
        <Figure x={430} y={G} s={0.92} pose="bow" color={WARM} dir={-1} />
      </g>
      <Figure x={manX} y={G} s={1.05} pose={home < 1 ? 'walk' : 'stand'} phase={f / 6} dir={-1} color={dua > 0.5 ? WARM : C.line} />
      {/* the cup in his hand */}
      <g transform={`translate(${lerp(manX - 34, 392, ease(wake))} ${lerp(G - 70, G - 76, ease(wake))})`} opacity={home}>
        <path d="M -17 -6 Q 0 18 17 -6 Z" fill="rgba(238,241,245,0.85)" stroke={C.line} strokeWidth={2.4} />
      </g>
      {/* his children at his feet */}
      {[0, 1].map((k) => (
        <g key={k} opacity={kids * (1 - 0.6 * wake)}>
          <Figure x={manX + 66 + k * 52} y={G} s={0.6 - k * 0.07} color={C.line} dir={-1} />
          {[0, 1].map((j) => {
            const t = ((f + k * 17 + j * 23) % 46) / 46;
            return <circle key={j} cx={manX + 62 + k * 52 + j * 8} cy={G - 52 + t * 34} r={2.4} fill="#9fc7ff" opacity={(1 - t) * (1 - wake)} />;
          })}
        </g>
      ))}
      <Heart x={manX} s={1.05} o={dua} f={f} />
    </g>
  );
};

// 4. the second deed: he had power over what he wanted, she said "fear Allah", and he walked away and left the gold.
// The woman is never drawn: she is a lit doorway. No light from above: the change happens in his chest.
export const Cousin: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const year = cueAt(cue, 'year', f, 30);
  const need = cueAt(cue, 'need', f, 40);
  const gold = cueAt(cue, 'gold', f, 16);
  const power = cueAt(cue, 'power', f, 30);
  const fear = cueAt(cue, 'fear', f, 24);
  const leave = cueAt(cue, 'leave', f, 80);
  const dua = cueAt(cue, 'dua', f, 24);
  const phone = cueAt(cue, 'phone', f, 16), off = cueAt(cue, 'off', f, 16);
  const manX = lerp(380, 170, ease(leave));
  const dx = 790;
  const cracks = [];
  for (let i = 0; i < 9; i++) {
    const x = 200 + i * 80 + rnd(i, 4) * 30;
    cracks.push(<path key={i} d={`M ${x} ${G + 4} l 8 14 l -10 12 l 9 16`} stroke={C.lineDim} strokeWidth={2} fill="none" opacity={year * (1 - 0.5 * fear)} />);
  }
  return (
    <g opacity={o}>
      <Pool x={470} y={G - 110} r={240} o={0.45 * power * (1 - fear)} kind="red" />
      <Pool x={dx} y={G - 100} r={170} o={0.3 * need} kind="cool" />
      <Ground y={G} x0={120} x1={960} />
      {cracks}
      {/* the doorway */}
      <g opacity={need}>
        <path d={`M ${dx - 48} ${G} L ${dx - 48} ${G - 196} L ${dx + 48} ${G - 196} L ${dx + 48} ${G}`} stroke={C.line} strokeWidth={3}
          fill="rgba(200,211,224,0.10)" />
        <path d={`M ${dx - 48} ${G} L ${dx - 110} ${G + 46} L ${dx + 110} ${G + 46} L ${dx + 48} ${G} Z`} fill="rgba(200,211,224,0.07)" />
      </g>
      <Figure x={manX} y={G} s={1.05} pose={leave > 0.02 && leave < 1 ? 'walk' : 'stand'} phase={f / 6} dir={leave > 0.02 ? -1 : 1}
        color={fear > 0.5 ? WARM : power > 0.5 ? C.red : C.line} />
      {/* the gold: offered, then left behind at the door */}
      {[0, 1, 2, 3, 4].map((i) => (
        <Coin key={i} x={lerp(470, dx - 30, ease(leave)) + (i % 3) * 20 + (i > 2 ? 10 : 0)} y={G - 12 - (i > 2 ? 17 : 0)} o={gold} />
      ))}
      {/* today: the same test sits in a phone, behind a closed door */}
      <g opacity={phone} transform={`translate(${manX + 96} ${G - 210})`}>
        <rect x={-26} y={-48} width={52} height={96} rx={9} fill={off > 0.5 ? 'rgba(5,9,13,0.8)' : 'rgba(229,87,78,0.16)'} stroke={off > 0.5 ? C.lineDim : C.red}
          strokeWidth={2.6} filter={off > 0.5 ? undefined : 'url(#glowRed)'} />
        <circle cx={0} cy={36} r={3.5} fill={off > 0.5 ? C.lineDim : C.red} />
      </g>
      <Heart x={manX} s={1.05} o={Math.max(fear, dua)} f={f} />
    </g>
  );
};

// 5. the third deed: the worker who left his wage, the wage that grew into herds, and the day he came back
export const Worker: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const pay = cue.pay !== undefined ? ramp(f, cue.pay, cue.pay + 50, (t: number) => t) : 0;
  const gone = cueAt(cue, 'gone', f, 60);
  const grow = cue.grow !== undefined ? ramp(f, cue.grow, (cue.back ?? cue.grow + 220) - 20, (t: number) => t) : 0;
  const back = cueAt(cue, 'back', f, 60);
  const all = cueAt(cue, 'all', f, 30);
  const take = cueAt(cue, 'take', f, 120);
  const dua = cueAt(cue, 'dua', f, 24);
  const others = 1 - cueAt(cue, 'grow', f, 30);
  const herd = [];
  const N = 15;
  for (let i = 0; i < N; i++) {
    const on = Math.max(0, Math.min(1, grow * N - i));
    const row = i % 3, col = Math.floor(i / 3);
    const x = 230 + col * 112 + (row % 2) * 48 + rnd(i, 3) * 14 - 900 * ease(take);
    const y = G - 6 - row * 96;
    herd.push(<Animal key={i} kind={i % 3} x={x} y={y} s={1.4 + 0.15 * rnd(i, 6)} o={on * (0.55 + 0.45 * all)} color={all > 0.5 ? C.gold : WARM} dir={take > 0 ? -1 : 1} />);
  }
  const wX = gone > 0 && back === 0 ? lerp(330, 40, ease(gone)) : lerp(40, 190, ease(back)) - 500 * ease(take);
  return (
    <g opacity={o}>
      <Pool x={460} y={G - 120} r={300 + 160 * all} o={0.12 + 0.5 * all * (1 - take)} kind="gold" />
      <Ground y={G} x0={60} x1={1020} />
      {/* the other workers, each with his wage */}
      {[1, 2, 3].map((i) => (
        <g key={i} opacity={others}>
          <Figure x={330 + i * 90} y={G} s={0.74} color={C.line} />
          <Coin x={330 + i * 90 + 26} y={G - 70} r={8} o={ramp(pay, i * 0.22, i * 0.22 + 0.2)} />
        </g>
      ))}
      {/* the one who left: he walks away and his wage stays; later he comes back */}
      <Figure x={wX} y={G} s={0.74} pose={(gone > 0 && gone < 1) || (back > 0 && back < 1) || take > 0 ? 'walk' : 'stand'} phase={f / 6}
        dir={gone > 0 && back === 0 ? -1 : take > 0 ? -1 : 1} color={back > 0.5 ? WARM : C.line} o={gone > 0 && back === 0 ? 1 - ramp(gone, 0.7, 1) : 1} />
      <Coin x={lerp(356, 300, grow)} y={G - 70} r={8 + 2 * pulse(f, 70)} o={ramp(pay, 0, 0.2) * (1 - ramp(grow, 0.02, 0.12))} />
      {herd}
      {/* the owner of the work */}
      <Figure x={850} y={G} s={1.05} color={dua > 0.5 || all > 0.5 ? WARM : C.line} dir={-1} />
      {all > 0 && take === 0 && <path d={`M 800 ${G - 96} L ${lerp(800, 660, all)} ${G - 110}`} stroke={C.gold} strokeWidth={2.4} strokeDasharray="5 9" opacity={0.8} />}
      <Heart x={850} s={1.05} o={dua} f={f} />
    </g>
  );
};

// 6. what opened the rock: three deeds, one reason ("seeking Your Face"); then the deed done to be seen
export const ThreeDeeds: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const no = cueAt(cue, 'no', f, 16) * (1 - cueAt(cue, 'i1', f, 16));
  const it = ['i1', 'i2', 'i3'].map((k) => cueAt(cue, k, f, 16));
  const one = cueAt(cue, 'one', f, 40);
  const riya = cueAt(cue, 'riya', f, 24);
  const small = cueAt(cue, 'small', f, 30);
  const X = [250, 540, 830], Y = G - 250;
  const dim = 1 - 0.75 * riya * (1 - small);
  return (
    <g opacity={o}>
      <Pool x={540} y={G - 200} r={300 + 160 * one} o={0.4 * one * (1 - 0.6 * riya * (1 - small))} kind="gold" />
      {/* strength and money did not open it */}
      <g opacity={no}>
        <Rock x={540} y={G - 120} s={1.3} />
      </g>
      <g opacity={dim * (1 - no)}>
        {X.map((x, i) => (
          <g key={i} opacity={0.25 + 0.75 * it[i]}>
            <circle cx={x} cy={Y} r={86} fill="rgba(5,9,13,0.5)" stroke={it[i] > 0.5 ? C.gold : C.lineDim} strokeWidth={2.6}
              filter={it[i] > 0.5 ? 'url(#glowGold)' : undefined} />
            {i === 0 && <path d={`M ${x - 34} ${Y - 12} Q ${x} ${Y + 44} ${x + 34} ${Y - 12} Z`} fill="rgba(238,241,245,0.8)" stroke={WARM} strokeWidth={3} />}
            {i === 1 && (
              <g>
                <rect x={x + 6} y={Y - 44} width={36} height={78} fill="rgba(229,87,78,0.14)" stroke={C.red} strokeWidth={2.6} />
                <g transform={`translate(${x - 26} ${Y + 34}) scale(0.62)`}><Figure x={0} y={0} s={1} pose="walk" phase={1.2} dir={-1} color={WARM} /></g>
              </g>
            )}
            {i === 2 && (
              <g>
                <Coin x={x - 34} y={Y + 8} r={10} />
                <Animal kind={2} x={x + 14} y={Y + 30} s={0.9} />
                <Animal kind={0} x={x + 2} y={Y - 2} s={0.62} />
              </g>
            )}
            <g transform={`translate(${x} ${Y + 132})`} opacity={one}>
              <path d="M 0 14 C -26 -6 -12 -26 0 -10 C 12 -26 26 -6 0 14 Z" fill="rgba(242,190,80,0.3)" stroke={C.gold} strokeWidth={2.6}
                filter="url(#glowGold)" />
            </g>
          </g>
        ))}
      </g>
      {/* a deed done so that people look */}
      <g opacity={riya * (1 - small)}>
        <Figure x={540} y={G} s={1.0} color={C.red} />
        {[0, 1, 2, 3, 4].map((k) => {
          const ex = 320 + k * 110, ey = G - 210 - (k % 2) * 46;
          return (
            <g key={k} stroke={C.red} strokeWidth={2.4} fill="none" opacity={0.8}>
              <path d={`M ${ex - 24} ${ey} Q ${ex} ${ey - 20} ${ex + 24} ${ey} Q ${ex} ${ey + 20} ${ex - 24} ${ey} Z`} />
              <circle cx={ex} cy={ey} r={6} fill={C.red} />
            </g>
          );
        })}
      </g>
      {/* a small deed between you and your Lord */}
      <g opacity={small}>
        <Figure x={540} y={G} s={1.0} color={WARM} />
        <Heart x={540} s={1.0} f={f} />
      </g>
      <Ground y={G} x0={240} x1={840} o={Math.max(riya, small, no)} />
    </g>
  );
};

// 7. your own rock: a debt, an illness, a worry; ask Allah by a deed done for Him alone; or start one tonight
export const YourRock: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 12);
  const w = ['w1', 'w2', 'w3'].map((k) => cueAt(cue, k, f, 12));
  const dua = cueAt(cue, 'dua', f, 30);
  const move = cueAt(cue, 'move', f, 80);
  const start = cueAt(cue, 'start', f, 20);
  const s3 = ['s1', 's2', 's3'].map((k) => cueAt(cue, k, f, 12));
  const words = ['ديون', 'مرض', 'همّ'];
  return (
    <g opacity={o}>
      <Pool x={800} y={G - 140} r={150 + 90 * move} o={0.35 * move} kind="gold" />
      <Ground y={G} x0={140} x1={980} />
      <Rock x={lerp(650, 690, ease(move))} y={G - 126} s={1.5} rot={move * 7} stroke={move > 0.05 ? WARM : C.line} />
      {words.map((t, i) => (
        <Label key={i} x={520 + i * 130} y={G - 290 - (i === 1 ? 40 : 0)} t={t} size={44} color={C.red} weight={700} o={w[i] * (1 - dua)} />
      ))}
      <Figure x={340} y={G} s={1.08} pose={dua > 0.5 && start < 0.5 ? 'bow' : 'stand'} color={dua > 0.5 ? WARM : C.line} />
      <Heart x={340} s={1.08} o={dua} f={f} />
      <g opacity={start}>
        {s3.map((v, i) => <Orb key={i} x={250 + i * 90} y={G - 210} r={9} o={0.25 + 0.75 * v} />)}
      </g>
    </g>
  );
};

// 8. the close: they walk out into the light; then one figure and a question for the viewer
export const CaveOut: React.FC<SceneProps> = ({f, a, b, cue}) => {
  const o = life(f, a, b, 12, 20);
  const out = ramp(f, a, a + 150, (t: number) => t);
  const shut = cueAt(cue, 'shut', f, 30);
  const you = cueAt(cue, 'you', f, 30);
  return (
    <g opacity={o}>
      <Pool x={540} y={G - 110} r={220 + 80 * pulse(f, 140)} o={0.6 * (1 - shut) + 0.5 * you} kind="gold" />
      <g opacity={1 - you}>
        <g opacity={1 - shut}><Mountain open={1} /></g>
        {[0, 1, 2].map((i) => (
          <Figure key={i} x={lerp(540, 760 + i * 70, ease(Math.max(0, Math.min(1, out * 1.3 - i * 0.12))))} y={G} s={0.62} pose={out < 0.9 ? 'walk' : 'stand'}
            phase={f / 6 + i * 2} color={WARM} o={ramp(out, i * 0.1, i * 0.1 + 0.12) * (1 - shut)} />
        ))}
        <g opacity={shut}>
          {[0, 1, 2, 3].map((k) => (
            <rect key={k} x={250 + k * 150} y={G - 190} width={84} height={190} fill="rgba(5,9,13,0.7)" stroke={C.lineDim} strokeWidth={2.6} />
          ))}
        </g>
      </g>
      <path d={`M 60 ${G} L 1020 ${G}`} stroke={C.ground} strokeWidth={2.4} />
      <g opacity={you}>
        <Figure x={540} y={G} s={1.15} color={WARM} />
        <Label x={540} y={G - 250} t="؟" size={84} color={C.gold} weight={800} />
      </g>
    </g>
  );
};
