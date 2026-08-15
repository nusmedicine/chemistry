<svelte:options customElement="chem-steady" />

<script>
  import { onMount } from 'svelte';

  // Steady state against equilibrium, in one vessel.
  //
  // The vessel holds A and B, which interconvert inside it at the ratio the
  // equilibrium chapter used (B : A rests at 2). An inflow tap supplies A; an
  // outflow tap takes whatever molecules reach it. With the taps matched the
  // level holds while every molecule passes through, and the through-flow
  // holds B : A below its resting value. Mismatched taps make the level rise
  // or fall (the uncapped bottle, when supply is off). Sealing the vessel
  // shuts both taps, and the mixture relaxes to B : A = 2 and then trades
  // one-for-one, the LeChatelier explorer's picture of a resting mixture.
  //
  // Molecules move like a fluid: they wander inside a liquid whose surface
  // tracks the count, arrivals fall in from the pipe mouth, departures drift
  // to the outlet and out along the pipe. Chemistry and flow advance on a
  // fixed tick; motion runs on animation frames.

  const K = 2;
  const PF = 0.12; // A -> B, expected fraction per tick
  const PB = 0.06; // B -> A; PF / PB = K
  const MAX = 60;
  const SEED = 42;
  const TICK = 500; // ms; taps are per tick, quoted as ×2 per second

  // Geometry (viewBox units).
  const VX0 = 120;
  const VX1 = 320;
  const VTOP = 66;
  const VBOT = 228;
  const PAD = 8;
  const R = 6;
  const PX_PER_MOL = (VBOT - VTOP - 6) / MAX; // liquid height per molecule
  const IN_XY = [200, 30];
  const OUT_MOUTH = [VX1 - 2, 214];
  const OUT_END = [438, 214];
  const SPEED = 55; // wander speed, px/s
  const G = 700; // fall acceleration, px/s²
  const LEAVE_SPEED = 110;
  const MIN_GAP = 2 * R + 2;

  const rnd = (a, b) => a + Math.random() * (b - a);
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const surfaceY = () => VBOT - levelH;
  // Liquid height for a count: at least a puddle one molecule deep while any
  // remain, so the last few sit on the floor instead of below it.
  const heightFor = (count) => (count === 0 ? 0 : Math.max(count * PX_PER_MOL, 2 * PAD));
  // Highest y a molecule may occupy: just under the surface, never below the
  // floor (an empty or near-empty vessel would otherwise invert the bounds).
  const topY = () => Math.min(surfaceY() + PAD, VBOT - PAD);

  let inRate = $state(2);
  let outRate = $state(2);
  let sealed = $state(false);
  let levelH = $state(heightFor(SEED));
  let dots = $state([]);
  let nextId = 0;
  let accF = 0;
  let accB = 0;
  let reduced = false;


  function wander(d) {
    const a = rnd(0, Math.PI * 2);
    d.vx = Math.cos(a) * SPEED;
    d.vy = Math.sin(a) * SPEED;
    d.mode = 'in';
  }

  function seed() {
    dots = [];
    accF = accB = 0;
    levelH = heightFor(SEED);
    for (let i = 0; i < SEED; i++) {
      const d = {
        id: nextId++,
        b: i % 2 === 0,
        x: rnd(VX0 + PAD, VX1 - PAD),
        y: rnd(topY(), VBOT - PAD),
        vx: 0,
        vy: 0,
        mode: 'in',
        leg: 0,
      };
      wander(d);
      dots.push(d);
    }
  }
  seed();

  let inNow = $derived(sealed ? 0 : inRate);
  let outNow = $derived(sealed ? 0 : outRate);
  let inside = $derived(dots.filter((d) => d.mode !== 'leave'));
  let n = $derived(inside.length);
  let nA = $derived(inside.filter((d) => !d.b).length);
  let nB = $derived(n - nA);
  let ratio = $derived(nA === 0 ? null : nB / nA);

  let trend = $derived.by(() => {
    if (n === 0) return 'empty';
    if (inNow === outNow) return 'holding';
    if (inNow > outNow) return n >= MAX ? 'full to the brim' : 'rising';
    return n <= outNow ? 'the outflow tap runs dry' : 'falling';
  });

  let verdict = $derived.by(() => {
    if (inNow === 0 && outNow === 0) {
      return {
        head: 'Equilibrium.',
        body: 'Nothing enters or leaves. A and B keep trading places, and the ratio settles at 2 and stays there.',
      };
    }
    if (inNow === outNow) {
      return {
        head: 'Steady state.',
        body: `The level holds because ${inNow * 2} molecules a second come in and ${outNow * 2} go out. Every molecule is passing through, and the flow keeps B : A below its resting value of 2.`,
      };
    }
    if (inNow > outNow) {
      return n >= MAX
        ? {
            head: 'Full.',
            body: 'Supply outran the drain until the vessel could hold no more. The taps still differ, and a real vessel would now overflow.',
          }
        : { head: 'Filling.', body: 'Supply outruns the drain, so the level rises.' };
    }
    return n <= outNow
      ? {
          head: 'Drained.',
          body: 'Loss outran supply until the outflow had nothing left to take, which is the uncapped bottle gone flat.',
        }
      : {
          head: 'Draining.',
          body: 'Loss outruns supply and the level falls, as it did for the uncapped bottle.',
        };
  });

  function removeDot(d) {
    const i = dots.findIndex((x) => x.id === d.id);
    if (i >= 0) dots.splice(i, 1);
  }

  // Chemistry and flow, once per tick.
  function tick() {
    const pool = dots.filter((d) => d.mode !== 'leave');
    // 1. Interconversion in place. Expected conversions accumulate as
    //    fractions and fire whole molecules; within one molecule of K the
    //    mixture trades one-for-one, so the resting ratio holds still while
    //    the traffic stays visible.
    const as = pool.filter((d) => !d.b);
    const bs = pool.filter((d) => d.b);
    const pick = (arr) => arr.splice(Math.floor(Math.random() * arr.length), 1)[0];
    if (Math.abs(bs.length - K * as.length) <= 1) {
      accF += as.length * PF;
      accB = 0;
      while (accF >= 1 && as.length && bs.length) {
        accF -= 1;
        pick(as).b = true;
        pick(bs).b = false;
      }
    } else {
      accF += as.length * PF;
      accB += bs.length * PB;
      while (accF >= 1 && as.length) {
        accF -= 1;
        pick(as).b = true;
      }
      while (accB >= 1 && bs.length) {
        accB -= 1;
        pick(bs).b = false;
      }
    }
    // 2. Outflow: molecules near the outlet are drawn out through the base.
    //    One of the twelve nearest is taken, so the drain reads as a drain
    //    while the composition of what leaves stays that of the mixture.
    const settled = pool.filter((d) => d.mode === 'in');
    settled.sort(
      (p, q) =>
        Math.hypot(p.x - OUT_MOUTH[0], p.y - OUT_MOUTH[1]) -
        Math.hypot(q.x - OUT_MOUTH[0], q.y - OUT_MOUTH[1])
    );
    for (let k = 0; k < outNow && settled.length > 0; k++) {
      const d = settled.splice(Math.floor(Math.random() * Math.min(12, settled.length)), 1)[0];
      if (reduced) removeDot(d);
      else {
        d.mode = 'leave';
        d.leg = 0;
      }
    }
    // 3. Inflow: A arrives at the pipe mouth and falls in.
    for (let k = 0; k < inNow && dots.filter((d) => d.mode !== 'leave').length < MAX; k++) {
      const d = { id: nextId++, b: false, x: IN_XY[0] + rnd(-3, 3), y: IN_XY[1], vx: 0, vy: 0, mode: 'fall', leg: 0 };
      if (reduced) {
        d.x = rnd(VX0 + PAD, VX1 - PAD);
        d.y = rnd(topY(), VBOT - PAD);
        wander(d);
      }
      dots.push(d);
    }
    if (reduced) levelH = heightFor(dots.length);
  }

  // Motion, once per animation frame.
  function step(dt) {
    const target = heightFor(dots.filter((d) => d.mode !== 'leave').length);
    levelH += (target - levelH) * Math.min(1, dt * 6);
    const top = topY();
    for (const d of [...dots]) {
      if (d.mode === 'in') {
        d.x += d.vx * dt;
        d.y += d.vy * dt;
        if (Math.random() < dt * 1.5) {
          const a = Math.atan2(d.vy, d.vx) + rnd(-1.2, 1.2);
          d.vx = Math.cos(a) * SPEED;
          d.vy = Math.sin(a) * SPEED;
        }
        if (d.x < VX0 + PAD) { d.x = VX0 + PAD; d.vx = Math.abs(d.vx); }
        if (d.x > VX1 - PAD) { d.x = VX1 - PAD; d.vx = -Math.abs(d.vx); }
        if (d.y < top) { d.y = top; d.vy = Math.abs(d.vy); }
        if (d.y > VBOT - PAD) { d.y = VBOT - PAD; d.vy = -Math.abs(d.vy); }
      } else if (d.mode === 'fall') {
        d.vy += G * dt;
        d.y += d.vy * dt;
        if (d.y >= top) {
          d.y = top;
          wander(d);
          d.vy = Math.abs(d.vy) * 0.2 + SPEED * 0.5;
        }
      } else if (d.mode === 'leave') {
        const tgt = d.leg === 0 ? OUT_MOUTH : OUT_END;
        const dx = tgt[0] - d.x;
        const dy = tgt[1] - d.y;
        const dist = Math.hypot(dx, dy);
        const len = LEAVE_SPEED * dt;
        if (dist <= len) {
          d.x = tgt[0];
          d.y = tgt[1];
          if (d.leg === 0) d.leg = 1;
          else {
            removeDot(d);
            continue;
          }
        } else {
          d.x += (dx / dist) * len;
          d.y += (dy / dist) * len;
        }
        // No surface clamp here: when the puddle is shallower than the outlet
        // sits high, a clamped molecule could never reach the mouth.
      }
    }
    // Liquid-like packing: nudge overlapping neighbours apart.
    const ins = dots.filter((d) => d.mode === 'in');
    for (let i = 0; i < ins.length; i++) {
      for (let j = i + 1; j < ins.length; j++) {
        const p = ins[i];
        const q = ins[j];
        const dx = q.x - p.x;
        const dy = q.y - p.y;
        const dist = Math.hypot(dx, dy) || 0.01;
        if (dist < MIN_GAP) {
          const push = (MIN_GAP - dist) / 2;
          const ux = dx / dist;
          const uy = dy / dist;
          p.x = clamp(p.x - ux * push, VX0 + PAD, VX1 - PAD);
          p.y = clamp(p.y - uy * push, top, VBOT - PAD);
          q.x = clamp(q.x + ux * push, VX0 + PAD, VX1 - PAD);
          q.y = clamp(q.y + uy * push, top, VBOT - PAD);
        }
      }
    }
  }

  onMount(() => {
    reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const timer = setInterval(tick, TICK);
    let raf = 0;
    if (!reduced) {
      let last = performance.now();
      const loop = (now) => {
        const dt = Math.min((now - last) / 1000, 0.05);
        last = now;
        step(dt);
        raf = requestAnimationFrame(loop);
      };
      raf = requestAnimationFrame(loop);
    }
    return () => {
      clearInterval(timer);
      cancelAnimationFrame(raf);
    };
  });

  function reset() {
    sealed = false;
    inRate = 2;
    outRate = 2;
    seed();
  }
</script>

<div class="widget" role="group" aria-label="Steady state or equilibrium: a vessel with an inflow tap, an outflow tap and a lid">
  <div class="header"><strong>Level and flow:</strong> one vessel, two taps, and a lid</div>

  <svg
    class="stage"
    viewBox="0 0 440 262"
    role="img"
    aria-label="A vessel holding {n} molecules, {nA} of A and {nB} of B, level {trend}; inflow {inNow === 0 ? 'shut' : `${inNow * 2} A a second`}, outflow {outNow === 0 ? 'shut' : `${outNow * 2} a second`}{sealed ? ', vessel sealed' : ''}"
  >
    <path class="pipe" d="M 8 22 H 200 V 52" />
    <line class="valve" class:shut={inNow === 0} x1="96" y1="22" x2="122" y2="22" />
    <text class="flowlabel" class:on={inNow > 0} x="8" y="42">inflow</text>

    <rect class="level" x={VX0} y={VBOT - levelH} width={VX1 - VX0} height={levelH} />
    <path class="vessel" d="M {VX0} {VTOP} V {VBOT} H {VX1} V {VTOP}" />
    {#if sealed}
      <rect class="lid" x={VX0 - 6} y={VTOP - 6} width={VX1 - VX0 + 12} height="8" rx="3" />
    {/if}

    <path class="pipe" d="M {VX1} 214 H 440" />
    <line class="valve" class:shut={outNow === 0} x1="348" y1="214" x2="374" y2="214" />
    <text class="flowlabel" class:on={outNow > 0} x="332" y="200">outflow</text>

    {#each dots as d (d.id)}
      <circle
        class="m"
        class:b={d.b}
        class:a={!d.b}
        class:out={d.mode === 'leave' && d.leg === 1}
        cx={d.x}
        cy={d.y}
        r={R}
      />
    {/each}

    <text class="key" x={VX0} y="246">
      <tspan class="ka">●</tspan> A, from the inflow &#160;&#160;
      <tspan class="kb">●</tspan> B, made from A inside &#160;&#160; either may leave
    </text>
  </svg>

  <div class="controls" class:off={sealed}>
    <label for="in">Inflow tap</label>
    <input id="in" type="range" min="0" max="4" step="1" bind:value={inRate} disabled={sealed} />
    <span class="val">{inNow === 0 ? 'shut' : `${inNow * 2} A per second`}</span>
    <label for="out">Outflow tap</label>
    <input id="out" type="range" min="0" max="4" step="1" bind:value={outRate} disabled={sealed} />
    <span class="val">{outNow === 0 ? 'shut' : `${outNow * 2} per second`}</span>
  </div>
  <div class="row">
    <button type="button" class="ctrl" class:on={sealed} onclick={() => (sealed = !sealed)}>
      {sealed ? 'Open the vessel' : 'Seal the vessel'}
    </button>
    <button type="button" class="ctrl" onclick={reset}>Start again</button>
  </div>

  <div class="readout">
    Level: <span class="n">{n}</span> molecules, {trend}. B : A =
    <span class="ratio">{ratio === null ? '—' : ratio.toFixed(1)}</span>
    <span class="note">(rests at 2 when nothing enters or leaves)</span>
  </div>
  <div class="verdict"><strong>{verdict.head}</strong> {verdict.body}</div>
  <div class="limit">
    The inflow brings only A, and the outflow takes whatever reaches it. Faster taps hold B : A
    further from 2; shut both, or seal the vessel, and it drifts back.
  </div>
</div>

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #334155;
    --faint: #64748b;
    --accent: #2563eb;
    --accent-strong: #1d4ed8;
    --warm: #f59e0b;
    --warm-strong: #b45309;
    --level: rgba(37, 99, 235, 0.1);
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --accent: #60a5fa;
    --accent-strong: #93c5fd;
    --warm: #fbbf24;
    --warm-strong: #fcd34d;
    --level: rgba(96, 165, 250, 0.14);
  }
  .widget {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    font-family: system-ui, sans-serif;
    font-size: 0.95rem;
    background: var(--bg);
    color: var(--fg);
    max-width: 34rem;
  }
  .header { margin-bottom: 0.5rem; }
  .stage { width: 100%; height: auto; display: block; }
  .vessel { fill: none; stroke: var(--muted); stroke-width: 2; }
  .lid { fill: var(--surface); stroke: var(--muted); stroke-width: 2; }
  .level { fill: var(--level); }
  .pipe { fill: none; stroke: var(--border); stroke-width: 10; }
  .valve {
    stroke: var(--muted);
    stroke-width: 4;
    stroke-linecap: round;
    transform-box: fill-box;
    transform-origin: center;
    transition: transform 300ms;
  }
  .valve.shut { transform: rotate(90deg); }
  .flowlabel { font-size: 11px; fill: var(--faint); }
  .flowlabel.on { fill: var(--muted); font-weight: 600; }
  circle.m { stroke-width: 1; transition: fill 120ms, stroke 120ms, opacity 300ms; }
  circle.a { fill: var(--warm); stroke: var(--warm-strong); }
  circle.b { fill: var(--accent); stroke: var(--accent-strong); }
  circle.out { opacity: 0.55; }
  @media (prefers-reduced-motion: reduce) {
    circle.m, .valve { transition: none; }
  }
  .key { font-size: 11px; fill: var(--faint); }
  .ka { fill: var(--warm-strong); font-weight: 700; }
  .kb { fill: var(--accent); font-weight: 700; }
  .controls {
    display: grid;
    grid-template-columns: auto 1fr auto;
    gap: 0.35rem 0.75rem;
    align-items: center;
    margin: 0.6rem 0 0.4rem;
  }
  .controls.off { opacity: 0.45; }
  .controls label { font-size: 0.85rem; color: var(--muted); }
  .controls input[type='range'] { width: 100%; accent-color: var(--accent); }
  .val {
    font-size: 0.85rem;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
    min-width: 8.5rem;
    text-align: right;
  }
  .row { display: flex; gap: 0.5rem; align-items: center; flex-wrap: wrap; margin-top: 0.4rem; }
  .ctrl {
    font: inherit;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--muted);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 0.25rem 0.7rem;
    cursor: pointer;
  }
  .ctrl:hover { border-color: var(--faint); }
  .ctrl.on { background: var(--muted); color: var(--surface); border-color: var(--muted); }
  .readout { margin-top: 0.7rem; color: var(--muted); }
  .readout .n { font-weight: 600; color: var(--fg); font-variant-numeric: tabular-nums; }
  .readout .ratio { font-weight: 600; color: var(--accent); font-variant-numeric: tabular-nums; }
  .readout .note { color: var(--faint); font-size: 0.85rem; }
  .verdict { margin-top: 0.35rem; }
  .verdict strong { color: var(--fg); }
  .limit {
    color: var(--muted);
    font-size: 0.82rem;
    margin-top: 0.6rem;
    padding-left: 0.6rem;
    border-left: 2px solid var(--border);
  }
</style>
