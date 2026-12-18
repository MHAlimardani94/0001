const THREE = await loadThree();
const { GLTFLoader } = await import('https://esm.sh/three@0.170.0/examples/jsm/loaders/GLTFLoader.js');

async function loadThree() {
  const sources = [
    'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js',
    'https://unpkg.com/three@0.170.0/build/three.module.js',
    'https://esm.sh/three@0.170.0'
  ];
  const errors = [];
  for (const url of sources) {
    try { return await import(url); }
    catch (error) { errors.push(url + ': ' + (error?.message || String(error))); }
  }
  throw new Error('Three.js could not be loaded. ' + errors.join(' | '));
}

const ASSETS = {
  drone: 'https://mint.gg/free-3d-models/download/military-surveillance-drone.glb',
  oasis: 'https://www.innerscene.com/api/library/desert-oasis-with-pond-palms-and-grass-dd35a1cf/download',
  mesa: 'https://www.innerscene.com/api/library/desert-mesa-with-strata-and-talus-ca730567/download',
  camp: 'https://cdn.3dassets.dev/assets/23739/v1/model.glb',
  radar: 'https://cdn.3dassets.dev/assets/23685/v1/model.glb',
  guardTower: 'https://cdn.3dassets.dev/assets/23692/v1/model.glb',
  commandVehicle: 'https://cdn.3dassets.dev/assets/23681/v1/model.glb',
  supplyTruck: 'https://cdn.3dassets.dev/assets/23674/v1/model.glb',
  fuelTanker: 'https://cdn.3dassets.dev/assets/23675/v1/model.glb',
  controlTower: 'https://tevy.dev/models/control-tower/v2/lod2.glb',
  cliff: 'https://tevy.dev/models/cliff-face/v1/lod2.glb',
  sandstone: 'https://tevy.dev/models/red-sandstone-mesa/v1/lod2.glb'
};

let scene, camera, renderer, aircraft, clock, loader;
let gates = [], targets = [], effects = [];
let speed = 138, heading = 0, pitch = 0, bank = 0;
let passedGates = 0, scannedTargets = 0, active = false;
let boostHeld = false, joystick = { x: 0, y: 0 }, keys = Object.create(null);
let frameCounter = 0, fpsTimer = 0, lastFps = 0, toastTimer = 0;
const mobile = matchMedia('(max-width: 700px)').matches || /iPhone|iPad|Android/i.test(navigator.userAgent);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const damp = (a, b, lambda, dt) => THREE.MathUtils.lerp(a, b, 1 - Math.exp(-lambda * dt));
const _forward = new THREE.Vector3(), _offset = new THREE.Vector3();

function showToast(message) {
  const el = document.getElementById('toast');
  if (!el) return;
  el.textContent = message;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 1800);
}

function loadGLB(url) {
  return new Promise((resolve, reject) => {
    loader.load(url, gltf => {
      gltf.scene.traverse(node => {
        if (node.isMesh) {
          node.castShadow = true;
          node.receiveShadow = true;
          if (node.material) {
            node.material.envMapIntensity = 1.0;
          }
        }
      });
      resolve(gltf);
    }, undefined, reject);
  });
}

function fitAndPlace(object, position, maxDimension, rotationY = 0) {
  const box = new THREE.Box3().setFromObject(object);
  const size = box.getSize(new THREE.Vector3());
  const max = Math.max(size.x, size.y, size.z);
  const scale = maxDimension / Math.max(max, 0.001);
  object.scale.multiplyScalar(scale);
  object.rotation.y = rotationY;
  object.position.set(position.x, position.y, position.z);
  const scaledBox = new THREE.Box3().setFromObject(object);
  object.position.y -= scaledBox.min.y;
  scene.add(object);
  return object;
}

async function addEnvironment() {
  const jobs = [
    loadGLB(ASSETS.oasis).then(g => {
      const model = g.scene;
      fitAndPlace(model, { x: 0, y: 0, z: -900 }, 1050);
    }),
    loadGLB(ASSETS.mesa).then(g => {
      const model = g.scene;
      fitAndPlace(model, { x: -610, y: -3, z: -1200 }, 250);
      const second = model.clone(true);
      second.position.set(630, -5, -2050);
      second.rotation.y = 1.1;
      scene.add(second);
    }),
    loadGLB(ASSETS.camp).then(g => {
      const model = g.scene;
      fitAndPlace(model, { x: -115, y: 0, z: -510 }, 210);
    }),
    loadGLB(ASSETS.radar).then(g => fitAndPlace(g.scene, { x: 165, y: 0, z: -670 }, 26)),
    loadGLB(ASSETS.guardTower).then(g => fitAndPlace(g.scene, { x: -205, y: 0, z: -610 }, 24)),
    loadGLB(ASSETS.commandVehicle).then(g => fitAndPlace(g.scene, { x: 120, y: 0, z: -560 }, 16)),
    loadGLB(ASSETS.supplyTruck).then(g => fitAndPlace(g.scene, { x: 145, y: 0, z: -590 }, 14)),
    loadGLB(ASSETS.fuelTanker).then(g => fitAndPlace(g.scene, { x: 185, y: 0, z: -575 }, 16)),
    loadGLB(ASSETS.controlTower).then(g => fitAndPlace(g.scene, { x: 250, y: 0, z: -680 }, 45)),
    loadGLB(ASSETS.cliff).then(g => {
      const model = g.scene;
      fitAndPlace(model, { x: -1120, y: 0, z: -2300 }, 580);
      const second = model.clone(true);
      second.position.set(1050, 0, -2750);
      second.rotation.y = Math.PI;
      scene.add(second);
    }),
    loadGLB(ASSETS.sandstone).then(g => {
      const model = g.scene;
      fitAndPlace(model, { x: 690, y: 0, z: -870 }, 175);
      const second = model.clone(true);
      second.position.set(-720, 0, -1880);
      second.rotation.y = .8;
      scene.add(second);
    })
  ];
  const results = await Promise.allSettled(jobs);
  const failed = results.filter(r => r.status === 'rejected');
  if (failed.length) console.warn('Some optional GLB assets did not load:', failed.map(r => r.reason));
  if (results.every(r => r.status === 'rejected')) throw new Error('None of the environment GLB assets loaded. Check network access to the asset hosts.');
}

async function makeDrone() {
  const gltf = await loadGLB(ASSETS.drone);
  const root = new THREE.Group();
  const model = gltf.scene;
  const box = new THREE.Box3().setFromObject(model);
  const size = box.getSize(new THREE.Vector3());
  const scale = 34 / Math.max(size.x, size.y, size.z);
  model.scale.setScalar(scale);
  model.rotation.y = Math.PI / 2;
  const scaledBox = new THREE.Box3().setFromObject(model);
  model.position.y -= scaledBox.min.y;
  root.add(model);
  root.position.set(0, 120, 45);
  scene.add(root);
  return root;
}

function installCheckpoints() {
  gates = [
    new THREE.Vector3(0, 120, -330),
    new THREE.Vector3(110, 150, -770),
    new THREE.Vector3(-95, 175, -1240),
    new THREE.Vector3(140, 145, -1730),
    new THREE.Vector3(-80, 190, -2220),
    new THREE.Vector3(20, 155, -2740)
  ].map(position => ({ position, done: false }));
  targets = [
    new THREE.Vector3(165, 12, -670),
    new THREE.Vector3(-205, 12, -610),
    new THREE.Vector3(120, 12, -560),
    new THREE.Vector3(185, 12, -575)
  ].map(position => ({ position, scanned: false }));
}

function installInput() {
  window.addEventListener('keydown', e => {
    keys[e.key.toLowerCase()] = true;
    if (e.code === 'Space') { e.preventDefault(); scanTarget(); }
  });
  window.addEventListener('keyup', e => { keys[e.key.toLowerCase()] = false; });
  window.addEventListener('blur', () => { keys = Object.create(null); boostHeld = false; joystick.x = joystick.y = 0; });
  const stick = document.getElementById('stick'), knob = document.getElementById('stick-knob');
  let pointerId = null, center = { x: 0, y: 0 };
  const resetStick = () => { pointerId = null; joystick.x = joystick.y = 0; knob.style.left = '50%'; knob.style.top = '50%'; };
  const moveStick = e => {
    if (pointerId !== e.pointerId) return;
    const r = stick.getBoundingClientRect(), max = r.width * .34;
    const dx = clamp(e.clientX - center.x, -max, max), dy = clamp(e.clientY - center.y, -max, max);
    joystick.x = dx / max; joystick.y = -dy / max;
    knob.style.left = 'calc(50% + ' + dx + 'px)'; knob.style.top = 'calc(50% + ' + dy + 'px)';
  };
  stick.addEventListener('pointerdown', e => {
    e.preventDefault(); pointerId = e.pointerId; stick.setPointerCapture(pointerId);
    const r = stick.getBoundingClientRect(); center = { x: r.left + r.width / 2, y: r.top + r.height / 2 }; moveStick(e);
  });
  stick.addEventListener('pointermove', moveStick);
  stick.addEventListener('pointerup', resetStick);
  stick.addEventListener('pointercancel', resetStick);
  const boost = document.getElementById('boost-btn');
  boost.addEventListener('pointerdown', e => { e.preventDefault(); boostHeld = true; boost.setPointerCapture(e.pointerId); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => boost.addEventListener(ev, () => { boostHeld = false; }));
  document.getElementById('tag-btn').addEventListener('pointerdown', e => { e.preventDefault(); scanTarget(); });
}

function readControls() {
  const steer = (keys.a || keys.arrowleft ? -1 : 0) + (keys.d || keys.arrowright ? 1 : 0);
  const climb = (keys.w || keys.arrowup ? 1 : 0) + (keys.s || keys.arrowdown ? -1 : 0);
  return { x: clamp(steer + joystick.x, -1, 1), y: clamp(climb + joystick.y, -1, 1), boost: boostHeld || keys.shift };
}

function scanTarget() {
  if (!active || !aircraft) return;
  let best = -1, distance = Infinity;
  targets.forEach((target, i) => {
    if (target.scanned) return;
    const d = aircraft.position.distanceTo(target.position);
    if (d < distance && d < 145) { best = i; distance = d; }
  });
  if (best >= 0) {
    targets[best].scanned = true;
    scannedTargets++;
    showToast('VISUAL RECON SCAN COMPLETE  ' + scannedTargets + ' / ' + targets.length);
    updateObjective();
  } else showToast('MOVE CLOSER TO A MARKED RECON POINT');
}

function updateObjective() {
  const total = gates.length + targets.length, done = passedGates + scannedTargets;
  document.getElementById('progress-fill').style.width = (done / total * 100) + '%';
  document.getElementById('objective-line').textContent = done === total
    ? 'FLIGHT TEST COMPLETE — ALL WAYPOINTS CLEARED'
    : 'WAYPOINTS ' + passedGates + '/' + gates.length + ' • RECON POINTS ' + scannedTargets + '/' + targets.length;
}

function updateRadar() {
  const canvas = document.getElementById('radar'), ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, 160, 160);
  ctx.strokeStyle = 'rgba(122,244,236,.2)'; ctx.lineWidth = 1;
  for (let r = 24; r <= 72; r += 24) { ctx.beginPath(); ctx.arc(80, 80, r, 0, Math.PI * 2); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(80, 5); ctx.lineTo(80, 155); ctx.moveTo(5, 80); ctx.lineTo(155, 80); ctx.stroke();
  function plot(pos, color, size) {
    const dx = pos.x - aircraft.position.x, dz = pos.z - aircraft.position.z;
    const rx = dx * Math.cos(-heading) - dz * Math.sin(-heading), rz = dx * Math.sin(-heading) + dz * Math.cos(-heading);
    const x = 80 + rx * .09, y = 80 + rz * .09;
    if (x < 7 || x > 153 || y < 7 || y > 153) return;
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, size, 0, Math.PI * 2); ctx.fill();
  }
  gates.forEach(g => { if (!g.done) plot(g.position, '#6df8e6', 3); });
  targets.forEach(t => { if (!t.scanned) plot(t.position, '#ffcf7e', 2.8); });
  ctx.save(); ctx.translate(80, 80); ctx.rotate(-heading);
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(0, -9); ctx.lineTo(6, 7); ctx.lineTo(0, 4); ctx.lineTo(-6, 7); ctx.closePath(); ctx.fill(); ctx.restore();
}

function updateReadout(dt) {
  document.getElementById('alt').textContent = Math.max(0, Math.round(aircraft.position.y * 3.2));
  document.getElementById('spd').textContent = Math.round(speed * 1.25);
  document.getElementById('fps').textContent = lastFps + ' FPS';
  updateRadar();
}

function tick() {
  if (!active) return;
  const dt = Math.min(clock.getDelta(), .045);
  frameCounter++; fpsTimer += dt;
  if (fpsTimer >= .5) { lastFps = Math.round(frameCounter / fpsTimer); frameCounter = 0; fpsTimer = 0; }
  const input = readControls();
  bank = damp(bank, input.x * .58, 3.0, dt);
  pitch = clamp(pitch + input.y * .55 * dt, -.58, .58);
  heading += Math.sin(bank) * .78 * dt;
  speed = damp(speed, input.boost ? 190 : 138, input.boost ? 1.8 : 1.0, dt);
  aircraft.rotation.order = 'YXZ';
  aircraft.rotation.set(-pitch, heading, -bank);
  aircraft.updateMatrixWorld();
  const forward = _forward.set(0, 0, -1).applyQuaternion(aircraft.quaternion).normalize();
  aircraft.position.addScaledVector(forward, speed * dt);
  aircraft.position.y = clamp(aircraft.position.y, 30, 510);
  const camOffset = _offset.set(0, 13 + Math.abs(bank) * 5, 47).applyQuaternion(aircraft.quaternion);
  camera.position.lerp(aircraft.position.clone().add(camOffset), 1 - Math.exp(-3.8 * dt));
  camera.lookAt(aircraft.position.clone().addScaledVector(forward, 72));
  camera.fov = damp(camera.fov, input.boost ? 74 : 66, 2.2, dt); camera.updateProjectionMatrix();

  gates.forEach(g => {
    if (!g.done && aircraft.position.distanceTo(g.position) < 52) {
      g.done = true; passedGates++;
      showToast('NAVIGATION WAYPOINT CLEARED  ' + passedGates + ' / ' + gates.length);
      updateObjective();
    }
  });
  updateReadout(dt);
  renderer.render(scene, camera);
}

export async function startGame() {
  if (active) return;
  renderer = new THREE.WebGLRenderer({ antialias: !mobile, alpha: false, powerPreference: 'high-performance' });
  renderer.domElement.id = 'game-canvas';
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, mobile ? 1.2 : 1.6));
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.18;
  renderer.shadowMap.enabled = !mobile;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.insertBefore(renderer.domElement, document.body.firstChild);

  scene = new THREE.Scene();
  scene.background = new THREE.Color(0xc78b65);
  scene.fog = new THREE.FogExp2(0xc78b65, .00022);
  camera = new THREE.PerspectiveCamera(66, window.innerWidth / window.innerHeight, .1, 8500);
  scene.add(new THREE.HemisphereLight(0xffe8d0, 0x59402f, 1.8));
  const sun = new THREE.DirectionalLight(0xffd5a5, 2.8);
  sun.position.set(-800, 1200, 650); sun.castShadow = !mobile;
  sun.shadow.mapSize.set(mobile ? 512 : 1024, mobile ? 512 : 1024);
  sun.shadow.camera.left = -650; sun.shadow.camera.right = 650; sun.shadow.camera.top = 650; sun.shadow.camera.bottom = -650;
  sun.shadow.camera.near = 10; sun.shadow.camera.far = 2800; sun.shadow.bias = -.00025; scene.add(sun);

  loader = new GLTFLoader();
  const dronePromise = makeDrone();
  await addEnvironment();
  aircraft = await dronePromise;
  installCheckpoints();
  camera.position.set(0, 142, 185); camera.lookAt(0, 120, 45);
  clock = new THREE.Clock();
  installInput();
  active = true;
  document.body.classList.add('playing');
  updateObjective();
  showToast('GLB ASSET PIPELINE ONLINE');
  renderer.setAnimationLoop(tick);
  window.addEventListener('resize', onResize);
  renderer.domElement.addEventListener('webglcontextlost', e => { e.preventDefault(); active = false; showToast('GRAPHICS CONTEXT LOST — RELOAD TO RESUME'); });
}

function onResize() {
  if (!renderer || !camera) return;
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, mobile ? 1.2 : 1.6));
  renderer.setSize(window.innerWidth, window.innerHeight);
}
