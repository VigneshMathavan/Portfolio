/* ─────────────────────────────────────────────
   hero3d.js — the "VM" monogram
   An extruded, glossy 3D monogram that the hero scroll story moves and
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

  /* ── Geometry: V and M drawn as outlines, then extruded ── */
  const shape = pts => {
    const s = new THREE.Shape();
    pts.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
    s.closePath();
    return s;
  };
  const V = shape([[0, 2], [0.56, 2], [1, 0.74], [1.44, 2], [2, 2], [1.3, 0], [0.7, 0]]);
  const M = shape([[0, 0], [0, 2], [0.5, 2], [1.1, 0.95], [1.7, 2], [2.2, 2], [2.2, 0],
                   [1.72, 0], [1.72, 1.2], [1.28, 0.42], [0.92, 0.42], [0.48, 1.2], [0.48, 0]]);

  const extrude = { depth: 0.44, bevelEnabled: true, bevelThickness: 0.07, bevelSize: 0.05, bevelSegments: 6, curveSegments: 2 };

  // faces catch the cyan; the sides are near-black chrome
  const faceMat = new THREE.MeshPhysicalMaterial({
    color: 0x2fb4f5, metalness: 0.85, roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.1, envMapIntensity: 1.5,
  });
  const sideMat = new THREE.MeshPhysicalMaterial({
    color: 0x05080d, metalness: 1, roughness: 0.14, clearcoat: 1, clearcoatRoughness: 0.08, envMapIntensity: 1.6,
  });

  const mono = new THREE.Group();
  const vMesh = new THREE.Mesh(new THREE.ExtrudeGeometry(V, extrude), [faceMat, sideMat]);
  const mMesh = new THREE.Mesh(new THREE.ExtrudeGeometry(M, extrude), [faceMat, sideMat]);
  mMesh.position.x = 2.26;
  mono.add(vMesh, mMesh);
  // centre the monogram on its own origin (total width 4.46, height 2, depth .62)
  mono.position.set(-2.23, -1, -0.22);

  const pivot = new THREE.Group();     // user drag rotation
  const rig   = new THREE.Group();     // scroll-driven pose
  pivot.add(mono);
  rig.add(pivot);
  rig.scale.setScalar(0.34);
  scene.add(rig);

  const key = new THREE.DirectionalLight(0x9be4ff, 2.2);
  key.position.set(-4, 5, 6);
  const rim = new THREE.DirectionalLight(0x17c1fe, 3.0);
  rim.position.set(5, -2, -4);
  scene.add(key, rim, new THREE.AmbientLight(0x0c477f, 0.6));

  /* ── Sizing ── */
  let W = 0, H = 0, baseScale = 0.34;
  function resize() {
    W = stage.clientWidth; H = stage.clientHeight;
    renderer.setSize(W, H, false);
    camera.aspect = W / H;
    camera.updateProjectionMatrix();
    baseScale = W < 800 ? 0.24 : 0.34;
  }
  resize();
  window.addEventListener('resize', resize, { passive: true });

  /* ── Drag to spin ── */
  const drag = { on: false, x: 0, y: 0, rx: 0, ry: 0, vx: 0, vy: 0 };
  canvas.addEventListener('pointerdown', e => {
    drag.on = true; drag.x = e.clientX; drag.y = e.clientY;
    canvas.setPointerCapture(e.pointerId);
  });
  canvas.addEventListener('pointermove', e => {
    if (!drag.on) return;
    drag.vy = (e.clientX - drag.x) * 0.008;
    drag.vx = (e.clientY - drag.y) * 0.006;
    drag.x = e.clientX; drag.y = e.clientY;
  });
  const endDrag = () => { drag.on = false; };
  canvas.addEventListener('pointerup', endDrag);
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

    rig.position.set(pose.x, pose.y, 0);
    rig.scale.setScalar(baseScale * pose.s);
    // a slow sway rather than a continuous spin, so it never rests back-to-front
    rig.rotation.set(0.16 + Math.sin(idle * 0.9) * 0.05, pose.r + Math.sin(idle) * 0.2, Math.sin(idle * 0.6) * 0.03);
    pivot.rotation.set(drag.rx, drag.ry, 0);

    renderer.render(scene, camera);
  }
  requestAnimationFrame(frame);
}

if (canvas && stage) init();
