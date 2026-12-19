// LumiLine website: mobile menu and demo film. No libraries.
(() => {
  // Mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', e => {
      if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Demo film: chapter buttons seek one video; the active chapter follows playback.
  const video = document.getElementById('demo-video');
  const chapters = [...document.querySelectorAll('.tab[data-at]')];
  const toggle = document.querySelector('.vid-toggle');
  if (video) {
    const still = matchMedia('(prefers-reduced-motion: reduce)');
    const mark = () => {
      const t = video.currentTime;
      let on = chapters[0];
      for (const c of chapters) if (t >= Number(c.dataset.at)) on = c;
      chapters.forEach(c => c.setAttribute('aria-pressed', String(c === on)));
    };
    const label = () => {
      if (!toggle) return;
      toggle.textContent = video.paused ? '▶' : '❚❚';
      toggle.setAttribute('aria-label', video.paused ? 'Play demo' : 'Pause demo');
    };
    chapters.forEach(c => c.addEventListener('click', () => {
      video.currentTime = Number(c.dataset.at);
      if (!still.matches) video.play().catch(() => {});
      mark();
    }));
    toggle?.addEventListener('click', () => { if (video.paused) video.play().catch(() => {}); else video.pause(); });
    video.addEventListener('timeupdate', mark);
    video.addEventListener('play', label);
    video.addEventListener('pause', label);
    // Play only while on screen, and never on its own under Reduce Motion.
    if (!still.matches && 'IntersectionObserver' in window) {
      new IntersectionObserver(([e]) => (e.isIntersecting ? video.play().catch(() => {}) : video.pause()), { threshold: 0.4 }).observe(video);
    }
    label();
  }

  // ---- Motion: the page acts out the app --------------------------------------------------
  // The HTML is already in its final, still state. Motion is added only when the person hasn't
  // asked for reduced motion, every loop has a Pause button (WCAG 2.2.2), and loops only run
  // while on screen and while the tab is visible.
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  if (calm.matches) return;
  const root = document.documentElement;
  root.classList.add('motion');
  const store = { get: () => { try { return localStorage.getItem('lumiline.motion'); } catch { return null; } },
                  set: v => { try { localStorage.setItem('lumiline.motion', v); } catch {} } };
  let paused = store.get() === 'off';
  const loops = [];

  // A loop of timed steps that runs only while its element is visible and motion is on.
  function loop(el, steps) {
    const L = { el, i: 0, timer: 0, seen: false, running: false };
    L.tick = () => { const [fn, ms] = steps[L.i % steps.length]; fn(); L.i++; L.timer = setTimeout(L.tick, ms); };
    L.sync = () => {
      const go = L.seen && !paused && !document.hidden;
      if (go && !L.running) { L.running = true; L.tick(); }
      if (!go && L.running) { L.running = false; clearTimeout(L.timer); }
    };
    loops.push(L);
    return L;
  }
  const watch = new IntersectionObserver(es => es.forEach(e => {
    const L = loops.find(l => l.el === e.target); if (L) { L.seen = e.isIntersecting; L.sync(); }
  }), { threshold: 0.3 });
  const syncAll = () => loops.forEach(l => l.sync());
  document.addEventListener('visibilitychange', syncAll);

  // Split text into word spans once.
  const words = (el, text) => { el.textContent = ''; return text.split(' ').map((w, i) => {
    if (i) el.append(' '); const s = document.createElement('span'); s.className = 'w'; s.textContent = w; el.append(s); return s; }); };
  const status = (box, waiting) => {
    const st = box?.querySelector('[data-status]'), label = st?.querySelector('.st'); if (!st) return;
    st.classList.toggle('waiting', waiting);
    label.textContent = waiting ? 'You paused · it waits' : 'Following your voice';
  };
  const WORD = 340, PAUSE = 1400;

  // 1. Hero phone: three lines under the camera; the current word lights up, a pause makes it wait.
  const hug = document.querySelector('[data-hug]');
  if (hug) {
    const lines = ['Nobody feels ready.', 'Start anyway.', 'One step today.', 'Say it like you mean it.'];
    const phone = hug.closest('.screen');
    const [sEl, bEl, nEl] = [hug.querySelector('.s'), hug.querySelector('.b'), hug.querySelector('.n')];
    const steps = [];
    lines.forEach((line, li) => {
      const n = line.split(' ').length;
      steps.push([() => {
        hug.classList.add('shift');
        setTimeout(() => {
          sEl.textContent = lines[(li + lines.length - 1) % lines.length];
          hug._w = words(bEl, line); hug._w.forEach(w => w.classList.add('next'));
          nEl.textContent = lines[(li + 1) % lines.length];
          hug.classList.remove('shift'); status(phone, false);
        }, 250);
      }, 450]);
      for (let k = 0; k < n; k++) steps.push([() => hug._w.forEach((w, j) => { w.className = 'w ' + (j < k ? 'read' : j === k ? 'now' : 'next'); }), WORD]);
      steps.push([() => { hug._w.forEach(w => (w.className = 'w read')); status(phone, true); }, PAUSE]);
    });
    loop(hug, steps); watch.observe(hug);
  }

  // 2. Voice-follow card: the sentence reads itself, waits at the full stops, then starts over.
  const card = document.querySelector('[data-reader]');
  if (card) {
    const p = card.querySelector('p');
    const text = p.textContent.replace(/\s+/g, ' ').trim();
    const ws = words(p, text);
    const steps = [[() => { ws.forEach(w => (w.className = 'w')); status(card, false); }, 600]];
    ws.forEach((w, k) => {
      steps.push([() => { status(card, false); ws.forEach((x, j) => { x.className = 'w' + (j < k ? ' read' : j === k ? ' now' : j < k + 7 ? ' next' : ''); }); }, WORD]);
      if (/[.:]$/.test(w.textContent)) steps.push([() => status(card, true), PAUSE]);
    });
    steps.push([() => ws.forEach(w => (w.className = 'w read')), 1200]);
    loop(card, steps); watch.observe(card);
  }

  // 3. Score rings count up to 78 the first time they come into view; the tiles and fix pop in after.
  const counters = [...document.querySelectorAll('[data-count]')];
  const countUp = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    countUp.unobserve(e.target);
    const box = e.target, arc = box.querySelector('.arc'), num = box.querySelector('.ring text');
    const end = Number(arc.getAttribute('stroke-dashoffset')), full = Number(arc.getAttribute('stroke-dasharray'));
    const target = Number(num.textContent);
    arc.style.strokeDashoffset = full; num.textContent = '0'; box.classList.add('counting');
    requestAnimationFrame(() => requestAnimationFrame(() => {
      arc.style.strokeDashoffset = end;
      const t0 = performance.now(), dur = 1100;
      const step = now => { const k = Math.min(1, Math.max(0, (now - t0) / dur)), ease = 1 - Math.pow(1 - k, 3);
        num.textContent = String(Math.round(target * ease)); if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
      [...box.querySelectorAll('.facts div, .fix')].forEach((el, i) => setTimeout(() => {
        el.style.opacity = '1'; el.style.scale = '1'; }, 900 + i * 180));
      setTimeout(() => box.classList.remove('counting'), 900 + 4 * 180 + 400);
    }));
  }), { threshold: 0.6 });
  counters.forEach(c => countUp.observe(c));

  // 4. Scroll modes: Voice, Auto and Manual take turns.
  const chips = document.querySelector('[data-cycle]');
  if (chips) {
    const cs = [...chips.children];
    chips.classList.add('cycling');
    loop(chips, cs.map((c, i) => [() => cs.forEach((x, j) => x.classList.toggle('on', j === i)), 1800]));
    watch.observe(chips);
  }

  // One Pause control for all the looping motion (the bars, the hero phone, the card, the chips).
  const motionBtn = document.querySelector('.motion-toggle');
  const apply = () => {
    root.classList.toggle('motion-off', paused);
    if (motionBtn) {
      motionBtn.querySelector('.ico').textContent = paused ? '▶' : '❚❚';
      motionBtn.querySelector('.lbl').textContent = paused ? 'Play animation' : 'Pause animation';
    }
    syncAll();
  };
  if (motionBtn) {
    motionBtn.hidden = false;
    motionBtn.addEventListener('click', () => { paused = !paused; store.set(paused ? 'off' : 'on'); apply(); });
  }
  apply();
})();
