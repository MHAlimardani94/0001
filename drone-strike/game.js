const THREE = await loadThree();

async function loadThree() {
  const sources = [
    'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js',
    'https://unpkg.com/three@0.170.0/build/three.module.js',
    'https://esm.sh/three@0.170.0'
  ];
  const errors = [];
  for (const url of sources) {
    try { return await import(url); }
    catch (error) { errors.push(url + ': ' + (error && error.message ? error.message : String(error))); }
  }
  throw new Error('Unable to load Three.js 0.170.0 from the available CDNs. ' + errors.join(' | '));
}

let scene, camera, renderer, aircraft, propeller, clock;
let gates = [], targets = [], clouds = [], effects = [];
let speed = 138, heading = 0, pitch = 0, bank = 0, altitude = 112;
let passedGates = 0, scannedTargets = 0, active = false;
let boostHeld = false, joystick = { x: 0, y: 0 }, keys = Object.create(null);
let frameCounter = 0, fpsTimer = 0, lastFps = 0, toastTimer = 0;
const mobile = matchMedia('(max-width: 700px)').matches || /iPhone|iPad|Android/i.test(navigator.userAgent);
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const damp = (a, b, lambda, dt) => THREE.MathUtils.lerp(a, b, 1 - Math.exp(-lambda * dt));
const random = (a, b) => a + Math.random() * (b - a);
const up = new THREE.Vector3(0, 1, 0);
const _v1 = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion();

function showToast(message) {
  const el = $('toast');
  el.textContent = message;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 1700);
}

function makeSandTexture() {
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = 512;
  const ctx = canvas.getContext('2d');
  const image = ctx.createImageData(512, 512);
  for (let y = 0; y < 512; y++) {
    for (let x = 0; x < 512; x++) {
      const i = (y * 512 + x) * 4;
      const grain = (Math.sin(x * 1.91 + Math.cos(y * .37) * 4) + Math.sin(y * 2.67 + x * .17) + Math.cos((x + y) * .71)) * 3.2;
      const dune = Math.sin(y * .045 + Math.sin(x * .018) * 2.4) * 7;
      const n = random(-5, 5) + grain + dune;
      image.data[i] = clamp(184 + n, 0, 255);
      image.data[i + 1] = clamp(143 + n * .78, 0, 255);
      image.data[i + 2] = clamp(94 + n * .5, 0, 255);
      image.data[i + 3] = 255;
    }
  }
  ctx.putImageData(image, 0, 0);
  ctx.globalAlpha = .15;
  for (let i = 0; i < 250; i++) {
    const y = random(0, 512), x = random(0, 512);
    ctx.strokeStyle = Math.random() > .5 ? '#f5d5a0' : '#6b4c2b';
    ctx.lineWidth = random(.4, 1.6);
    ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 24, y + random(-5, 5), x + 70, y + random(-2, 2)); ctx.stroke();
  }
  ctx.globalAlpha = 1;
  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(28, 28);
  tex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  return tex;
}

function makeAsphaltTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const x = c.getContext('2d');
  x.fillStyle = '#30383b'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 6000; i++) {
    const g = Math.floor(random(42, 84));
    x.fillStyle = 'rgba(' + g + ',' + g + ',' + g + ',' + random(.06, .25) + ')';
    x.fillRect(random(0, 512), random(0, 512), random(.5, 2.5), random(.5, 2.5));
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 8);
  return t;
}

function makeCloudTexture() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 128;
  const ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(128, 64, 5, 128, 64, 120);
  g.addColorStop(0, 'rgba(255,255,255,.82)');
  g.addColorStop(.28, 'rgba(255,255,255,.58)');
  g.addColorStop(.7, 'rgba(255,255,255,.12)');
  g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, 256, 128);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function addSky() {
  const geometry = new THREE.SphereGeometry(4200, 40, 24);
  const material = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    vertexShader: 'varying vec3 vDir; void main(){ vec4 p=modelMatrix*vec4(position,1.0); vDir=normalize(p.xyz-cameraPosition); gl_Position=projectionMatrix*viewMatrix*p; }',
    fragmentShader: 'varying vec3 vDir; void main(){ float h=clamp(normalize(vDir).y*.5+.5,0.0,1.0); vec3 horizon=vec3(.93,.61,.39); vec3 zenith=vec3(.045,.15,.28); vec3 col=mix(horizon,zenith,pow(h,.78)); float sun=pow(max(dot(normalize(vDir),normalize(vec3(-.84,.22,-.48))),0.0),180.0); float halo=pow(max(dot(normalize(vDir),normalize(vec3(-.84,.22,-.48))),0.0),12.0); col+=vec3(1.0,.62,.31)*sun*2.0+vec3(.95,.47,.23)*halo*.38; float haze=pow(1.0-abs(normalize(vDir).y),5.0); col=mix(col,vec3(.96,.62,.42),haze*.18); gl_FragColor=vec4(col,1.0); }'
  });
  const sky = new THREE.Mesh(geometry, material); sky.frustumCulled = false; scene.add(sky);
  const sunGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: makeCloudTexture(), color: 0xffc18a, transparent: true, opacity: .7, depthWrite: false, blending: THREE.AdditiveBlending }));
  sunGlow.position.set(-1800, 450, -3000); sunGlow.scale.set(950, 470, 1); scene.add(sunGlow);
}

function makeMesaGeometry(radius, height, seed) {
  const radial = 18, layers = 6, positions = [], colors = [], indices = [];
  const rings = [1.0, .98, .9, .8, .77, .72];
  for (let j = 0; j < layers; j++) {
    const f = j / (layers - 1);
    for (let i = 0; i < radial; i++) {
      const a = i / radial * Math.PI * 2;
      const wobble = Math.sin(a * 3 + seed) * .11 + Math.sin(a * 7 + seed * 1.7) * .045 + Math.cos(a * 5 - seed) * .04;
      const rr = radius * rings[j] * (1 + wobble);
      const y = height * (f + (j === layers - 1 ? Math.sin(a * 4 + seed) * .025 : 0));
      positions.push(Math.cos(a) * rr, y, Math.sin(a) * rr);
      const shade = .72 + .23 * f + .07 * Math.sin(a * 4 + seed);
      colors.push(.55 * shade, .30 * shade, .18 * shade);
    }
  }
  for (let j = 0; j < layers - 1; j++) for (let i = 0; i < radial; i++) {
    const a = j * radial + i, b = j * radial + (i + 1) % radial, c = (j + 1) * radial + i, d = (j + 1) * radial + (i + 1) % radial;
    indices.push(a, c, b, b, c, d);
  }
  const center = positions.length / 3; positions.push(0, height * .99, 0); colors.push(.78, .43, .25);
  for (let i = 0; i < radial; i++) indices.push((layers - 1) * radial + i, center, (layers - 1) * radial + (i + 1) % radial);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  g.setIndex(indices); g.computeVertexNormals();
  return g;
}

function addTerrain() {
  const groundGeo = new THREE.PlaneGeometry(5600, 5600, 144, 144);
  const p = groundGeo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = -p.getY(i);
    const dunes = Math.sin(x * .0035 + Math.sin(z * .0024) * 2.2) * 3.5 + Math.sin(z * .007 + x * .001) * 1.8;
    const ridges = Math.pow(Math.max(0, Math.sin(x * .0019 + z * .0022)), 3) * 4;
    p.setZ(i, -25 + dunes + ridges);
  }
  groundGeo.computeVertexNormals();
  const ground = new THREE.Mesh(groundGeo, new THREE.MeshStandardMaterial({ map: makeSandTexture(), roughness: 1, metalness: 0 }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

  const mesaMat = new THREE.MeshStandardMaterial({ color: 0xb36f48, vertexColors: true, roughness: 1, flatShading: true });
  for (let i = 0; i < 30; i++) {
    const side = i % 2 ? 1 : -1;
    const x = side * random(360, 1030);
    const z = -random(180, 3350);
    const r = random(95, 220), h = random(100, 310);
    const mesh = new THREE.Mesh(makeMesaGeometry(r, h, i * 1.37), mesaMat);
    mesh.position.set(x, -25, z); mesh.castShadow = true; mesh.receiveShadow = true; scene.add(mesh);
  }
  for (let i = 0; i < 22; i++) {
    const x = random(-1550, 1550), z = -random(250, 3600);
    if (Math.abs(x) < 280) continue;
    const mesh = new THREE.Mesh(new THREE.DodecahedronGeometry(random(18, 45), 1), new THREE.MeshStandardMaterial({ color: i % 2 ? 0x87644b : 0x6d5b50, roughness: 1, flatShading: true }));
    mesh.position.set(x, -5, z); mesh.scale.y = random(.7, 2.4); mesh.rotation.set(random(0, 1), random(0, 6), random(0, 1)); mesh.castShadow = true; scene.add(mesh);
  }

  const rockGeo = new THREE.IcosahedronGeometry(3.2, 0);
  const rockMat = new THREE.MeshStandardMaterial({ color: 0x77604e, roughness: 1, flatShading: true });
  const rocks = new THREE.InstancedMesh(rockGeo, rockMat, 240);
  const dummy = new THREE.Object3D();
  for (let i = 0; i < 240; i++) {
    const x = random(-1800, 1800), z = -random(100, 3900);
    const s = random(.6, 3.8);
    dummy.position.set(x, -22 + random(-1, 2), z); dummy.rotation.set(random(0, 4), random(0, 6), random(0, 4)); dummy.scale.set(s, s * random(.5, 1.3), s); dummy.updateMatrix(); rocks.setMatrixAt(i, dummy.matrix);
  }
  rocks.instanceMatrix.needsUpdate = true; scene.add(rocks);

  const shrubGeo = new THREE.ConeGeometry(1.5, 7, 5);
  const shrubMat = new THREE.MeshStandardMaterial({ color: 0x59604a, roughness: 1, flatShading: true });
  const shrubs = new THREE.InstancedMesh(shrubGeo, shrubMat, 180);
  for (let i = 0; i < 180; i++) {
    const x = random(-1600, 1600), z = -random(100, 3800), s = random(.6, 2.4);
    dummy.position.set(x, -20, z); dummy.rotation.y = random(0, 6); dummy.scale.set(s, s, s); dummy.updateMatrix(); shrubs.setMatrixAt(i, dummy.matrix);
  }
  shrubs.instanceMatrix.needsUpdate = true; scene.add(shrubs);
}

function addClouds() {
  const texture = makeCloudTexture();
  for (let i = 0; i < 28; i++) {
    const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: texture, color: i % 3 ? 0xffffff : 0xffe6d1, transparent: true, opacity: random(.24, .58), depthWrite: false }));
    sprite.position.set(random(-1800, 1800), random(280, 620), -random(150, 3600));
    const s = random(170, 390); sprite.scale.set(s, s * random(.3, .56), 1); sprite.userData.drift = random(1.2, 4.5); scene.add(sprite); clouds.push(sprite);
  }
}

function addBox(parent, w, h, d, material, x, y, z) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
  mesh.position.set(x, y, z); mesh.castShadow = true; mesh.receiveShadow = true; parent.add(mesh); return mesh;
}

function addBase() {
  const base = new THREE.Group(); scene.add(base);
  const concrete = new THREE.MeshStandardMaterial({ color: 0x8c8d82, roughness: .94 });
  const concreteDark = new THREE.MeshStandardMaterial({ color: 0x626968, roughness: .95 });
  const white = new THREE.MeshStandardMaterial({ color: 0xe9e3cd, roughness: .65, emissive: 0x25231c });
  const metal = new THREE.MeshStandardMaterial({ color: 0x444f50, metalness: .35, roughness: .7 });
  const asphalt = new THREE.Mesh(new THREE.PlaneGeometry(135, 760), new THREE.MeshStandardMaterial({ map: makeAsphaltTexture(), roughness: .98 }));
  asphalt.rotation.x = -Math.PI / 2; asphalt.position.set(0, -20.5, -660); asphalt.receiveShadow = true; base.add(asphalt);
  const sideA = new THREE.Mesh(new THREE.PlaneGeometry(28, 740), concreteDark); sideA.rotation.x = -Math.PI / 2; sideA.position.set(-82, -20.4, -660); base.add(sideA);
  const sideB = sideA.clone(); sideB.position.x = 82; base.add(sideB);
  for (let z = -1020; z < -285; z += 45) {
    const stripe = new THREE.Mesh(new THREE.PlaneGeometry(2.8, 20), white); stripe.rotation.x = -Math.PI / 2; stripe.position.set(0, -20.35, z); base.add(stripe);
  }
  for (const x of [-62, 62]) {
    const edge = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 720), white); edge.rotation.x = -Math.PI / 2; edge.position.set(x, -20.32, -660); base.add(edge);
  }
  for (let x of [-170, 170]) {
    addBox(base, 96, 27, 86, concrete, x, -6.5, -610);
    const roof = addBox(base, 104, 5, 94, concreteDark, x, 9.5, -610);
    addBox(base, 74, 16, 2, metal, x, -11, -565);
    for (let j = 0; j < 5; j++) addBox(base, 1.2, 13, 1, white, x - 30 + j * 15, -11, -563.5);
    addBox(base, 18, 4, 11, metal, x + 27, 14, -635);
    addBox(base, 9, 3, 5, metal, x - 27, 14, -584);
  }
  // Control tower and service buildings
  addBox(base, 58, 18, 48, concrete, 255, -11, -620);
  addBox(base, 15, 52, 15, concreteDark, 255, 24, -620);
  addBox(base, 26, 10, 26, metal, 255, 55, -620);
  addBox(base, 25, 2, 2, white, 255, 55, -606);
  addBox(base, 2, 2, 25, white, 243, 55, -620);
  const antenna = new THREE.Mesh(new THREE.CylinderGeometry(.7, 1, 24, 8), metal); antenna.position.set(255, 73, -620); base.add(antenna);
  for (let i = 0; i < 8; i++) {
    const lamp = new THREE.Mesh(new THREE.SphereGeometry(2, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffcf82 }));
    lamp.position.set(i % 2 ? 70 : -70, -15, -320 - i * 82); base.add(lamp);
  }
  for (let i = 0; i < 18; i++) {
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(.35, .55, 9, 6), metal);
    pole.position.set(-235 + i * 27, -16, -470); base.add(pole);
    const cap = new THREE.Mesh(new THREE.SphereGeometry(1.2, 6, 6), new THREE.MeshBasicMaterial({ color: 0x75dfd4 }));
    cap.position.set(-235 + i * 27, -10.8, -470); base.add(cap);
  }
}

function makeDrone() {
  const root = new THREE.Group(); scene.add(root);
  const airframe = new THREE.Group(); root.add(airframe);
  const bodyMat = new THREE.MeshStandardMaterial({ color: 0x59645b, roughness: .62, metalness: .24 });
  const edgeMat = new THREE.MeshStandardMaterial({ color: 0x303d3b, roughness: .58, metalness: .36 });
  const glassMat = new THREE.MeshPhysicalMaterial({ color: 0x183744, metalness: .45, roughness: .18, clearcoat: 1, clearcoatRoughness: .1 });
  const markingMat = new THREE.MeshStandardMaterial({ color: 0xd4c9a8, roughness: .7 });
  const fuselage = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.65, 24, 18, 2), bodyMat);
  fuselage.rotation.x = Math.PI / 2; airframe.add(fuselage);
  const nose = new THREE.Mesh(new THREE.ConeGeometry(1.12, 6.5, 16), bodyMat); nose.rotation.x = -Math.PI / 2; nose.position.z = -14.5; airframe.add(nose);
  const engine = new THREE.Mesh(new THREE.CylinderGeometry(1.35, 1.5, 4, 16), edgeMat); engine.rotation.x = Math.PI / 2; engine.position.z = 12.5; airframe.add(engine);
  const wingShape = new THREE.Shape();
  wingShape.moveTo(-2.1, -8.5); wingShape.lineTo(-2.6, -4.5); wingShape.lineTo(-16.8, -.9); wingShape.lineTo(-19, 2.4); wingShape.lineTo(-6.8, 4.6); wingShape.lineTo(-4.2, 7.5); wingShape.lineTo(4.2, 7.5); wingShape.lineTo(6.8, 4.6); wingShape.lineTo(19, 2.4); wingShape.lineTo(16.8, -.9); wingShape.lineTo(2.6, -4.5); wingShape.lineTo(2.1, -8.5); wingShape.closePath();
  const wingGeo = new THREE.ExtrudeGeometry(wingShape, { depth: .55, bevelEnabled: true, bevelSegments: 2, steps: 1, bevelSize: .14, bevelThickness: .14 });
  const wing = new THREE.Mesh(wingGeo, bodyMat); wing.rotation.x = Math.PI / 2; wing.position.y = .1; airframe.add(wing);
  const stripe = new THREE.Mesh(new THREE.BoxGeometry(28, .035, .24), markingMat); stripe.position.set(0, .48, .9); airframe.add(stripe);
  // Twin canted tail surfaces and small stabilizer
  for (const side of [-1, 1]) {
    const tail = new THREE.Mesh(new THREE.BoxGeometry(7.5, .42, 3.4), bodyMat);
    tail.position.set(side * 2.3, .65, 10.1); tail.rotation.z = side * .48; airframe.add(tail);
    const gear = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, 3.5, 8), edgeMat);
    gear.position.set(side * 5.2, -2.0, 1.4); gear.rotation.z = side * .12; airframe.add(gear);
    const wheel = new THREE.Mesh(new THREE.TorusGeometry(.65, .19, 6, 12), edgeMat);
    wheel.position.set(side * 5.2, -3.7, 1.4); wheel.rotation.y = Math.PI / 2; airframe.add(wheel);
  }
  const fin = new THREE.Mesh(new THREE.BoxGeometry(.4, 3.9, 3.2), bodyMat); fin.position.set(0, 2.2, 10.2); fin.rotation.x = -.12; airframe.add(fin);
  const sensor = new THREE.Mesh(new THREE.SphereGeometry(1.2, 16, 12), glassMat); sensor.position.set(0, -1.6, -13.1); airframe.add(sensor);
  const sensorRing = new THREE.Mesh(new THREE.TorusGeometry(1.18, .16, 8, 20), edgeMat); sensorRing.position.copy(sensor.position); sensorRing.rotation.x = Math.PI / 2; airframe.add(sensorRing);
  const propellerHub = new THREE.Mesh(new THREE.CylinderGeometry(.8, .8, 1.2, 12), edgeMat); propellerHub.rotation.x = Math.PI / 2; propellerHub.position.z = 15.1; airframe.add(propellerHub);
  propeller = new THREE.Group(); propeller.position.z = 15.8; airframe.add(propeller);
  for (let i = 0; i < 2; i++) {
    const blade = new THREE.Mesh(new THREE.BoxGeometry(.32, 12, .42), edgeMat); blade.rotation.z = i * Math.PI / 2; propeller.add(blade);
    const tip = new THREE.Mesh(new THREE.BoxGeometry(.38, 2.1, .45), markingMat); tip.position.y = i === 0 ? 5 : -5; tip.rotation.z = i * Math.PI / 2; propeller.add(tip);
  }
  const navRed = new THREE.Mesh(new THREE.SphereGeometry(.48, 8, 8), new THREE.MeshBasicMaterial({ color: 0xff554b }));
  navRed.position.set(-18, .2, 1.2); airframe.add(navRed);
  const navGreen = new THREE.Mesh(new THREE.SphereGeometry(.48, 8, 8), new THREE.MeshBasicMaterial({ color: 0x54f6b6 }));
  navGreen.position.set(18, .2, 1.2); airframe.add(navGreen);
  const strobe = new THREE.Mesh(new THREE.SphereGeometry(.35, 8, 8), new THREE.MeshBasicMaterial({ color: 0xf6f5d6 }));
  strobe.position.set(0, 2.6, 10); airframe.add(strobe);
  root.position.set(0, 112, 80);
  return root;
}

function createGate(index) {
  const group = new THREE.Group();
  group.position.set(Math.sin(index * 1.7) * 95, 115 + Math.sin(index * .9) * 26, -390 - index * 480);
  const ringMat = new THREE.MeshStandardMaterial({ color: 0x8affef, emissive: 0x36d6c6, emissiveIntensity: 2.2, metalness: .4, roughness: .28 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(45, 2.2, 10, 72), ringMat);
  group.add(ring);
  const ringInner = new THREE.Mesh(new THREE.TorusGeometry(38, .45, 6, 64), new THREE.MeshBasicMaterial({ color: 0xc3fff3, transparent: true, opacity: .68 }));
  group.add(ringInner);
  const poleMat = new THREE.MeshStandardMaterial({ color: 0x475e60, metalness: .5, roughness: .5 });
  for (const x of [-45, 45]) {
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.8, 40, 8), poleMat);
    pole.position.set(x, -22, 0); group.add(pole);
    const beacon = new THREE.Mesh(new THREE.SphereGeometry(2.4, 10, 8), new THREE.MeshBasicMaterial({ color: 0x73fff0 }));
    beacon.position.set(x, 0, 0); group.add(beacon);
  }
  group.userData.ring = ring; group.userData.done = false; scene.add(group); gates.push(group);
}

function createTrainingTarget(index) {
  const group = new THREE.Group();
  group.position.set(Math.sin(index * 2.1) * 170, 42 + (index % 2) * 34, -760 - index * 670);
  const coreMat = new THREE.MeshStandardMaterial({ color: 0x5ef7e0, emissive: 0x1de4d1, emissiveIntensity: 2.5, roughness: .25, metalness: .25, transparent: true, opacity: .88 });
  const orb = new THREE.Mesh(new THREE.OctahedronGeometry(8, 1), coreMat); group.add(orb);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(16, 1, 8, 40), new THREE.MeshBasicMaterial({ color: 0x82fff0, transparent: true, opacity: .85 }));
  ring.rotation.x = Math.PI / 2; group.add(ring);
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(.28, .28, 50, 8), new THREE.MeshBasicMaterial({ color: 0x55efdf, transparent: true, opacity: .42 }));
  beam.position.y = -31; group.add(beam);
  group.userData.orb = orb; group.userData.ring = ring; group.userData.scanned = false; scene.add(group); targets.push(group);
}

function addWorld() {
  addSky(); addTerrain(); addClouds(); addBase();
  for (let i = 0; i < 8; i++) createGate(i);
  for (let i = 0; i < 6; i++) createTrainingTarget(i);
}

function installInput() {
  window.addEventListener('keydown', e => {
    keys[e.key.toLowerCase()] = true;
    if (e.code === 'Space') { e.preventDefault(); scanTarget(); }
  });
  window.addEventListener('keyup', e => { keys[e.key.toLowerCase()] = false; });
  window.addEventListener('blur', () => { keys = Object.create(null); boostHeld = false; joystick.x = joystick.y = 0; });
  const stick = $('stick'), knob = $('stick-knob');
  let pointerId = null, center = { x: 0, y: 0 };
  const resetStick = () => { pointerId = null; joystick.x = joystick.y = 0; knob.style.left = '50%'; knob.style.top = '50%'; };
  stick.addEventListener('pointerdown', e => {
    e.preventDefault(); pointerId = e.pointerId; stick.setPointerCapture(pointerId);
    const r = stick.getBoundingClientRect(); center = { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    moveStick(e);
  });
  const moveStick = e => {
    if (pointerId !== e.pointerId) return;
    const r = stick.getBoundingClientRect(), max = r.width * .34;
    const dx = clamp(e.clientX - center.x, -max, max), dy = clamp(e.clientY - center.y, -max, max);
    joystick.x = dx / max; joystick.y = -dy / max;
    knob.style.left = 'calc(50% + ' + dx + 'px)'; knob.style.top = 'calc(50% + ' + dy + 'px)';
  };
  stick.addEventListener('pointermove', moveStick);
  stick.addEventListener('pointerup', resetStick);
  stick.addEventListener('pointercancel', resetStick);
  const boost = $('boost-btn');
  boost.addEventListener('pointerdown', e => { e.preventDefault(); boostHeld = true; boost.setPointerCapture(e.pointerId); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => boost.addEventListener(ev, () => { boostHeld = false; }));
  $('tag-btn').addEventListener('pointerdown', e => { e.preventDefault(); scanTarget(); });
}

function controls() {
  const steer = (keys.a || keys.arrowleft ? -1 : 0) + (keys.d || keys.arrowright ? 1 : 0);
  const climb = (keys.w || keys.arrowup ? 1 : 0) + (keys.s || keys.arrowdown ? -1 : 0);
  return {
    x: clamp(steer + joystick.x, -1, 1),
    y: clamp(climb + joystick.y, -1, 1),
    boost: boostHeld || keys.shift
  };
}

function scanTarget() {
  if (!active || !camera) return;
  let best = null, bestScore = Infinity;
  for (const target of targets) {
    if (target.userData.scanned) continue;
    const dist = aircraft.position.distanceTo(target.position);
    if (dist > 620) continue;
    const screen = target.position.clone().project(camera);
    if (screen.z < -1 || screen.z > 1) continue;
    const score = Math.hypot(screen.x, screen.y) + dist / 2400;
    if (score < bestScore) { bestScore = score; best = target; }
  }
  if (best && bestScore < .48) {
    best.userData.scanned = true;
    best.visible = false;
    scannedTargets++;
    spawnScanPulse(best.position);
    showToast('TRAINING MARKER SCANNED  ' + scannedTargets + ' / ' + targets.length);
    updateObjective();
  } else showToast('CENTER A HOLOGRAPHIC MARKER TO SCAN');
}

function spawnScanPulse(position) {
  const ring = new THREE.Mesh(new THREE.TorusGeometry(5, .7, 8, 40), new THREE.MeshBasicMaterial({ color: 0xa2fff1, transparent: true, opacity: 1 }));
  ring.position.copy(position); ring.rotation.x = Math.PI / 2; scene.add(ring);
  effects.push({ mesh: ring, life: 1.0, max: 1.0 });
}

function updateObjective() {
  const total = gates.length + targets.length, done = passedGates + scannedTargets;
  $('progress-fill').style.width = (done / total * 100) + '%';
  $('objective-line').textContent = done === total ? 'FLIGHT TEST COMPLETE — ALL CHECKPOINTS CLEARED' : 'NAVIGATION GATES ' + passedGates + '/' + gates.length + '  •  TRAINING SCANS ' + scannedTargets + '/' + targets.length;
}

function updateRadar() {
  const canvas = $('radar'), ctx = canvas.getContext('2d'), w = canvas.width, h = canvas.height;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = 'rgba(122,244,236,.18)'; ctx.lineWidth = 1;
  for (let r = 24; r <= 72; r += 24) { ctx.beginPath(); ctx.arc(80, 80, r, 0, Math.PI * 2); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(80, 5); ctx.lineTo(80, 155); ctx.moveTo(5, 80); ctx.lineTo(155, 80); ctx.stroke();
  const rot = -heading;
  function plot(pos, color, size) {
    const dx = pos.x - aircraft.position.x, dz = pos.z - aircraft.position.z;
    const rx = dx * Math.cos(rot) - dz * Math.sin(rot), rz = dx * Math.sin(rot) + dz * Math.cos(rot);
    const x = 80 + rx * .075, y = 80 + rz * .075;
    if (x < 7 || x > 153 || y < 7 || y > 153) return;
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, size, 0, Math.PI * 2); ctx.fill();
  }
  gates.forEach(g => { if (!g.userData.done) plot(g.position, '#6df8e6', 3.2); });
  targets.forEach(t => { if (!t.userData.scanned) plot(t.position, '#ffcf7e', 2.5); });
  ctx.save(); ctx.translate(80, 80); ctx.rotate(-heading);
  ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.moveTo(0, -9); ctx.lineTo(6, 7); ctx.lineTo(0, 4); ctx.lineTo(-6, 7); ctx.closePath(); ctx.fill(); ctx.restore();
}

function updateReadout(dt) {
  $('alt').textContent = Math.max(0, Math.round(aircraft.position.y * 3.2));
  $('spd').textContent = Math.round(speed * 1.25);
  $('fps').textContent = lastFps + ' FPS';
  updateRadar();
}

function updateEffects(dt) {
  for (let i = effects.length - 1; i >= 0; i--) {
    const e = effects[i]; e.life -= dt;
    const t = 1 - e.life / e.max;
    e.mesh.scale.setScalar(1 + t * 9); e.mesh.material.opacity = 1 - t;
    if (e.life <= 0) { scene.remove(e.mesh); e.mesh.geometry.dispose(); e.mesh.material.dispose(); effects.splice(i, 1); }
  }
}

function tick(now) {
  if (!active) return;
  const dt = Math.min(clock.getDelta(), .045);
  frameCounter++; fpsTimer += dt;
  if (fpsTimer >= .5) { lastFps = Math.round(frameCounter / fpsTimer); frameCounter = 0; fpsTimer = 0; }
  const input = controls();
  const targetBank = input.x * .64;
  bank = damp(bank, targetBank, 3.5, dt);
  pitch = clamp(pitch + input.y * .72 * dt, -.62, .62);
  heading += Math.sin(bank) * .92 * dt;
  const targetSpeed = input.boost ? 190 : 138;
  speed = damp(speed, targetSpeed, input.boost ? 1.8 : 1.1, dt);

  aircraft.rotation.order = 'YXZ';
  aircraft.rotation.set(-pitch, heading, -bank);
  aircraft.updateMatrixWorld();
  const forward = _v1.set(0, 0, -1).applyQuaternion(aircraft.quaternion).normalize();
  aircraft.position.addScaledVector(forward, speed * dt);
  aircraft.position.y = clamp(aircraft.position.y, 30, 520);
  altitude = aircraft.position.y;
  propeller.rotation.z += dt * (input.boost ? 68 : 48);

  const camOffset = _v2.set(0, 12 + Math.abs(bank) * 5, 39).applyQuaternion(aircraft.quaternion);
  const desiredCam = aircraft.position.clone().add(camOffset);
  camera.position.lerp(desiredCam, 1 - Math.exp(-4.2 * dt));
  const look = aircraft.position.clone().add(forward.clone().multiplyScalar(68));
  camera.lookAt(look);
  camera.fov = damp(camera.fov, input.boost ? 73 : 66, 2.4, dt); camera.updateProjectionMatrix();

  for (const gate of gates) {
    if (!gate.userData.done) {
      gate.userData.ring.rotation.z += dt * .16;
      const pulse = 1 + Math.sin(now * .002 + gate.position.z) * .025;
      gate.userData.ring.scale.setScalar(pulse);
      if (aircraft.position.distanceTo(gate.position) < 48) {
        gate.userData.done = true; gate.visible = false; passedGates++;
        showToast('CHECKPOINT CLEARED  ' + passedGates + ' / ' + gates.length);
        updateObjective();
      }
    }
  }
  for (const target of targets) if (!target.userData.scanned) {
    target.userData.orb.rotation.y += dt * .8;
    target.userData.ring.rotation.z += dt * .5;
    target.userData.orb.position.y = Math.sin(now * .0018 + target.position.z) * 3;
  }
  for (const cloud of clouds) cloud.position.x += cloud.userData.drift * dt;
  updateEffects(dt);
  updateReadout(dt);
  renderer.render(scene, camera);
}

export async function startGame() {
  if (active) return;
  const canvas = document.createElement('canvas');
  const gl = canvas.getContext('webgl2', { antialias: !mobile, alpha: false, powerPreference: 'high-performance' });
  if (!gl) throw new Error('This browser did not provide WebGL 2. Try Safari/Chrome with graphics acceleration enabled.');
  const rendererCanvas = document.createElement('canvas');
  renderer = new THREE.WebGLRenderer({ canvas: rendererCanvas, context: gl, antialias: !mobile, powerPreference: 'high-performance' });
  renderer.domElement.id = 'game-canvas';
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, mobile ? 1.25 : 1.65));
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.24;
  renderer.shadowMap.enabled = !mobile;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.insertBefore(renderer.domElement, document.body.firstChild);

  scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x9b7058, .00042);
  camera = new THREE.PerspectiveCamera(66, window.innerWidth / window.innerHeight, .1, 6500);
  const hemi = new THREE.HemisphereLight(0xffe4c4, 0x63442f, 2.05); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xffd5a1, 3.0);
  sun.position.set(-850, 1050, 650); sun.castShadow = !mobile;
  sun.shadow.mapSize.set(mobile ? 512 : 1024, mobile ? 512 : 1024);
  sun.shadow.camera.left = -500; sun.shadow.camera.right = 500; sun.shadow.camera.top = 500; sun.shadow.camera.bottom = -500;
  sun.shadow.camera.near = 10; sun.shadow.camera.far = 2300; sun.shadow.bias = -.00025; scene.add(sun);
  addWorld();
  aircraft = makeDrone();
  camera.position.set(0, 128, 145); camera.lookAt(0, 115, 10);
  clock = new THREE.Clock();
  installInput();
  active = true;
  document.body.classList.add('playing');
  updateObjective();
  showToast('FLIGHT SYSTEMS ONLINE');
  renderer.setAnimationLoop(tick);
  window.addEventListener('resize', onResize);
  renderer.domElement.addEventListener('webglcontextlost', e => { e.preventDefault(); active = false; showToast('GRAPHICS CONTEXT LOST — RELOAD TO RESUME'); });
}

function onResize() {
  if (!renderer || !camera) return;
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, mobile ? 1.25 : 1.65));
  renderer.setSize(window.innerWidth, window.innerHeight);
}
