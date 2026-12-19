/* ─────────────────────────────────────────────
   hero3d.js — the 3D "M"
   An extruded, glossy italic M that the hero scroll story moves and
   turns. site.js writes the target pose to window.__heroObj; this module
   eases toward it every frame. Drag to spin it by hand.
───────────────────────────────────────────── */
import * as THREE from 'three';

const canvas = document.getElementById('heroCanvas');
const stage  = canvas && canvas.closest('.hero-stage');
const target = window.__heroObj || (window.__heroObj = { x: 0, y: 0, s: 1, o: 1, r: 0 });
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function init() {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
  } catch (e) {
    canvas.parentElement.style.display = 'none';   // no WebGL: the story still works without the object
    return;
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.15;

  const scene  = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 50);
  camera.position.set(0, 0, 9);

  /* ── Environment: a small studio of coloured light cards, baked to a
        cube map so the chrome has something to reflect. ── */
  const pmrem  = new THREE.PMREMGenerator(renderer);
  const studio = new THREE.Scene();
  studio.background = new THREE.Color(0x010204);
  const card = (color, intensity, w, h, pos) => {
    const m = new THREE.Mesh(
      new THREE.PlaneGeometry(w, h),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(intensity), side: THREE.DoubleSide })
    );
    m.position.set(...pos);
    m.lookAt(0, 0, 0);
    studio.add(m);
  };
  card(0x17c1fe, 6.0, 7, 3,   [-6, 4, 3]);     // cyan key, upper left
  card(0x0c477f, 9.0, 8, 8,   [7, -1, 2]);     // deep blue fill, right
  card(0xffffff, 5.0, 2.2, 6, [0, 6, -4]);     // white strip, top back
  card(0x17c1fe, 2.5, 10, 2,  [0, -6, 2]);     // cyan bounce, below
  card(0xffffff, 3.0, 1.2, 5, [-3, 0, 7]);     // narrow front highlight
  scene.environment = pmrem.fromScene(studio, 0.03).texture;

  /* ── Geometry: a single italic "M" ──
        The outline is the capital M of Rush Driver Italic, the face used for
        the Apex logo, traced from the font and normalised to a height of 1
        around its own centre. Only this one outline is embedded; the font
        file is not shipped. */
  const shape = pts => {
    const s = new THREE.Shape();
    pts.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
    s.closePath();
    return s;
  };
  const M = shape([
    [-0.7983, -0.5000], [-0.3839, -0.5000], [-0.4590, -0.3136], [-0.3853, -0.3860], [-0.2545, -0.0243],
    [-0.2378, -0.5000], [-0.1252, -0.5000], [ 0.2309, -0.0382], [ 0.0626, -0.5000], [ 0.4771, -0.5000],
    [ 0.4019, -0.3136], [ 0.4757, -0.3860], [ 0.7983,  0.5000], [ 0.3866,  0.5000], [-0.0542, -0.0396],
    [ 0.0584,  0.1370], [-0.0209,  0.5000], [-0.4771,  0.5000], [-0.4019,  0.3136], [-0.4757,  0.3860],
  ]);

  const DEPTH = 0.3;
  const extrude = { depth: DEPTH, bevelEnabled: true, bevelThickness: 0.028, bevelSize: 0.02, bevelSegments: 6, curveSegments: 2 };

  // faces catch the cyan; the sides are near-black chrome
  const faceMat = new THREE.MeshPhysicalMaterial({
    color: 0x2fb4f5, metalness: 0.85, roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.1, envMapIntensity: 1.5,
  });
  const sideMat = new THREE.MeshPhysicalMaterial({
    color: 0x05080d, metalness: 1, roughness: 0.14, clearcoat: 1, clearcoatRoughness: 0.08, envMapIntensity: 1.6,
  });

  const mono = new THREE.Mesh(new THREE.ExtrudeGeometry(M, extrude), [faceMat, sideMat]);
  mono.position.z = -DEPTH / 2;          // centre the extrusion on the pivot

  const pivot = new THREE.Group();     // user drag rotation
  const rig   = new THREE.Group();     // scroll-driven pose
  pivot.add(mono);
  rig.add(pivot);
  rig.scale.setScalar(0.82);
  scene.add(rig);

  const key = new THREE.DirectionalLight(0x9be4ff, 2.2);
  key.position.set(-4, 5, 6);
  const rim = new THREE.DirectionalLight(0x17c1fe, 3.0);
  rim.position.set(5, -2, -4);
  scene.add(key, rim, new THREE.AmbientLight(0x0c477f, 0.6));

  /* ── Sizing ── */
  const VIEW_H = 2 * Math.tan(THREE.MathUtils.degToRad(15)) * 9;   // world units visible top to bottom
  const light  = stage.querySelector('.story-light');
  const screen = window.__heroScreen = { x: -9999, y: -9999, r: 0 };
  let W = 0, H = 0, baseScale = 0.82, halfW = 1;
  function resize() {
    W = stage.clientWidth; H = stage.clientHeight;
    renderer.setSize(W, H, false);
    camera.aspect = W / H;
    camera.updateProjectionMatrix();
    halfW = (VIEW_H / 2) * camera.aspect;
    // ~19% of the viewport height, as on the reference (4.82 world units are visible)
    baseScale = W < 800 ? 0.56 : 0.82;   // this M is 1.6x as wide as it is tall
  }
  resize();
  window.addEventListener('resize', resize, { passive: true });

  /* ── Drag to spin ── */
  const REST = { x: 0, y: 0 }, ptr = { x: 0, y: 0 };
  const drag = { on: false, x: 0, y: 0, rx: 0, ry: 0, vx: 0, vy: 0 };
  canvas.addEventListener('pointerdown', e => {
    const b = canvas.getBoundingClientRect();
    if (Math.hypot(e.clientX - b.left - screen.x, e.clientY - b.top - screen.y) > screen.r) return;   // only the letter is draggable
    drag.on = true; drag.x = drag.sx = e.clientX; drag.y = drag.sy = e.clientY;
    canvas.setPointerCapture(e.pointerId);
  });
  canvas.addEventListener('pointermove', e => {
    if (!drag.on) return;
    drag.vy = (e.clientX - drag.x) * 0.008;
    drag.vx = (e.clientY - drag.y) * 0.006;
    drag.x = e.clientX; drag.y = e.clientY;
  });
  const endDrag = () => { drag.on = false; };
  canvas.addEventListener('pointerup', e => {
    // a click (no real drag) flicks it into a spin
    if (drag.on && Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) < 6) drag.vy += 0.42;
    endDrag();
  });
  canvas.addEventListener('pointercancel', endDrag);
  canvas.addEventListener('dblclick', () => { drag.rx = drag.ry = drag.vx = drag.vy = 0; });

  /* ── Render loop: ease toward the scroll pose ── */
  const pose = { x: target.x, y: target.y, s: target.s, r: target.r };
  let visible = true, last = performance.now(), idle = 0;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }, { threshold: 0 }).observe(stage);

  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (!visible || target.o <= 0.001) return;

    const k = 1 - Math.pow(0.0015, dt);          // frame-rate independent easing
    pose.x += (target.x - pose.x) * k;
    pose.y += (target.y - pose.y) * k;
    pose.s += (target.s - pose.s) * k;
    pose.r += (target.r - pose.r) * k;
    if (!reduceMotion) idle += dt * 0.35;

    // inertia on the hand-spin, then drift back to rest
    drag.ry += drag.vy; drag.rx += drag.vx;
    drag.vy *= 0.92;    drag.vx *= 0.92;
    if (!drag.on) { drag.rx *= 0.97; }
    drag.rx = Math.max(-1.1, Math.min(1.1, drag.rx));

    // pose.x is a fraction of the visible half-width; pose.y is world units
    const wx = pose.x * halfW;
    rig.position.set(wx, pose.y, 0);

    // where the letter is on screen: the light sits behind it, and the cursor
    // uses this to know when it is actually over the letter
    const sx = (0.5 + wx / (2 * halfW)) * W;
    const sy = (0.5 - pose.y / VIEW_H) * H;
    if (light) light.style.transform = `translate3d(${sx.toFixed(1)}px, ${sy.toFixed(1)}px, 0)`;
    screen.x = sx; screen.y = sy; screen.r = (H / VIEW_H) * baseScale * pose.s * 1.05;
    rig.scale.setScalar(baseScale * pose.s);
    // a slow sway rather than a continuous spin, so it never rests back-to-front
    // lean toward the cursor, and slide the key light with it so a highlight
    // travels across the faces as the pointer moves
    const tp = window.__heroPtr || REST;
    ptr.x += (tp.x - ptr.x) * k * 0.6;
    ptr.y += (tp.y - ptr.y) * k * 0.6;
    key.position.set(-4 + ptr.x * 7, 5 - ptr.y * 5, 6);

    rig.rotation.set(
      0.16 + Math.sin(idle * 0.9) * 0.05 + ptr.y * 0.34,
      pose.r + Math.sin(idle) * 0.2 + ptr.x * 0.6,
      Math.sin(idle * 0.6) * 0.03);
    pivot.rotation.set(drag.rx, drag.ry, 0);

    renderer.render(scene, camera);
  }
  // hooks for interactive.js
  const baseFace = faceMat.color.getHex();
  window.__hero = {
    spin: v => { drag.vy += v; },
    tint: hex => faceMat.color.set(hex == null ? baseFace : hex),
  };

  requestAnimationFrame(frame);
}

if (canvas && stage) init();
