import * as THREE from "./vendor/three.module.min.js";

const REPO_CHALLENGE_BASE =
  "https://github.com/Colorado-Startups/neural-halo/blob/main/02_challenges/";

const PALETTE = {
  floor: 0x001970,
  floorMid: 0x20398c,
  ground: 0xf6f7fb,
  shellGhost: 0xd9e4f5,
  deepTeal: 0x006b72,
  prism: 0x14dfe0,
  alpenglowDeep: 0xc43c1c,
  violetDeep: 0x5636d6,
  goldDeep: 0x8a6212,
  gridMajor: 0xb4c4e0,
  gridMinor: 0xd3dcef,
};

const FORM_META = {
  halo_band: {
    label: "Halo Band · < 60 g goal · Dry EEG + fNIRS + PPG",
    clock: "Clock 1 (2026 Operating)",
    camRadius: 4.8,
    camElev: 0.36,
    camAzim: 0.62,
  },
  halo_crown: {
    label: "Halo Crown · < 250 g goal · 5 Interlocked Pod Bays",
    clock: "Clock 2 to 3 (2026 to 2036)",
    camRadius: 5.4,
    camElev: 0.42,
    camAzim: 0.78,
  },
  halo_rig: {
    label: "Halo Rig · 0 g gimbal goal · OPM-MEG + HD-DOT",
    clock: "Clock 2 to 3 (2026 to 2046)",
    camRadius: 8.6,
    camElev: 0.30,
    camAzim: 0.72,
  },
};

const SUBSYSTEMS = [
  {
    id: "safety",
    name: "Safety Interlock Bay",
    tag: "CH-01",
    colorHex: "#8A6212",
    clock: "Clock 1 to 3 Safety Gate",
    body: "Hardware-keyed interlocks verify skin-contact optical shutoff (810 nm), IEC 60601-2-10 electrical guards, and ITRUSST tFUS caps. Halo Band uses sensory-only feedback capped below 85 dB SPL with a 40 Hz photosensitive epilepsy opt-out.",
    goal: "IEC + ITRUSST gates",
    file: "CH-01_hardware_safety_interlocks.md",
  },
  {
    id: "ergonomics",
    name: "S/M/L Frame & Dry Combs",
    tag: "CH-02 / CH-06",
    colorHex: "#006B72",
    clock: "Clock 1 to 2 Mechanics",
    body: "Parametric S/M/L cranial envelopes balance contact pressure with spring-loaded dry EEG combs and flexible hair-parting optical mounts across diverse head shapes and hair types.",
    goal: "< 60 g / < 250 g / 0 g",
    file: "CH-02_ergonomics_anthropometry.md",
  },
  {
    id: "optics",
    name: "Optical Lattice (fNIRS / tPBM)",
    tag: "CH-04",
    colorHex: "#C43C1C",
    clock: "Clock 1 to 3 Photonics",
    body: "Dual-wavelength fNIRS (690/830 nm) and recessed 810 nm tPBM paths use short and long channel separations to separate superficial blood flow from cortical activity, modeled with MCX and NIRFASTer.",
    goal: "8 / 30 mm channel pairs",
    file: "CH-04_skull_optical_scattering.md",
  },
  {
    id: "quantum",
    name: "OPM-MEG & Acoustic Array",
    tag: "CH-03 / CH-05",
    colorHex: "#5636D6",
    clock: "Clock 2 to 3 Physics",
    body: "Halo Rig combines room-temperature OPM-MEG barrels with active matrix-coil field nulling, while Halo Crown pod bays stage skull-corrected tFUS and tTIS modeled via BabelBrain, k-Wave, and SimNIBS.",
    goal: "MI <= 1.9, Delta T <= 2 C",
    file: "CH-05_acoustic_skull_aberration.md",
  },
  {
    id: "vault",
    name: "Distillation & Local Vault",
    tag: "CH-07 / CH-10",
    colorHex: "#001970",
    clock: "Clock 1 to 3 Sovereignty",
    body: "Zero outbound cloud neural telemetry by default. Local cryptographic storage holds consent and deletion receipts aligned technically with Colorado HB24-1058 as Rig models distill to Band.",
    goal: "Local-first, 0 cloud raw",
    file: "CH-10_cryptographic_neurorights.md",
  },
];

const canvas = document.getElementById("scene-canvas");
const viewportWrap = document.getElementById("viewport-wrap");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.ground);

const camera = new THREE.PerspectiveCamera(38, 16 / 9, 0.1, 100);

// Bright sunlit lighting without dark shadows.
scene.add(new THREE.HemisphereLight(0xffffff, 0xcad6f0, 1.4));
const keyLight = new THREE.DirectionalLight(0xffffff, 1.4);
keyLight.position.set(7, 11, 9);
scene.add(keyLight);
const fillLight = new THREE.DirectionalLight(0xc2d5ff, 0.9);
fillLight.position.set(-7, 5, -7);
scene.add(fillLight);

const grid = new THREE.GridHelper(14, 14, PALETTE.gridMajor, PALETTE.gridMinor);
grid.position.y = -2.1;
scene.add(grid);

const rootGroup = new THREE.Group();
scene.add(rootGroup);

const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();

let currentForm = "halo_band";
let selectedSubsystem = "safety";
let explodeFactor = 0.14;
let pulsesOn = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let animatedPulses = [];
let explodableParts = [];
let interactiveMeshes = [];

const orbit = {
  radius: FORM_META.halo_band.camRadius,
  azim: FORM_META.halo_band.camAzim,
  elev: FORM_META.halo_band.camElev,
  dragging: false,
  lastX: 0,
  lastY: 0,
  moved: false,
};

function updateCamera() {
  const x = orbit.radius * Math.cos(orbit.elev) * Math.sin(orbit.azim);
  const y = orbit.radius * Math.sin(orbit.elev);
  const z = orbit.radius * Math.cos(orbit.elev) * Math.cos(orbit.azim);
  camera.position.set(x, y, z);
  camera.lookAt(0, 0.05, 0);
}

function resizeRenderer() {
  const rect = viewportWrap.getBoundingClientRect();
  const w = Math.max(300, Math.floor(rect.width));
  const h = Math.max(380, Math.floor(rect.height));
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}

function disposeObjectTree(obj) {
  for (let i = obj.children.length - 1; i >= 0; i--) {
    disposeObjectTree(obj.children[i]);
    obj.remove(obj.children[i]);
  }
  if (obj.geometry) obj.geometry.dispose();
  if (obj.material) {
    if (Array.isArray(obj.material)) obj.material.forEach((m) => m.dispose());
    else obj.material.dispose();
  }
}

function clearGroup(group) {
  for (let i = group.children.length - 1; i >= 0; i--) {
    const child = group.children[i];
    disposeObjectTree(child);
    group.remove(child);
  }
  animatedPulses = [];
  explodableParts = [];
  interactiveMeshes = [];
}

function tagPart(mesh, subsystemId, explodeVec, highlightEmissive = null) {
  mesh.userData.subsystemId = subsystemId;
  mesh.userData.basePos = mesh.position.clone();
  mesh.userData.explodeVec = explodeVec.clone();
  if (mesh.material && "emissive" in mesh.material) {
    mesh.userData.baseEmissiveHex = mesh.material.emissive.getHex();
    mesh.userData.baseEmissiveIntensity = mesh.material.emissiveIntensity;
    mesh.userData.highlightEmissiveHex =
      highlightEmissive !== null
        ? highlightEmissive
        : mesh.material.emissive.getHex() || PALETTE.prism;
  }
  explodableParts.push(mesh);
  interactiveMeshes.push(mesh);
  return mesh;
}

function makeFloorMat(rough = 0.34) {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.floor,
    metalness: 0.55,
    roughness: rough,
  });
}

function makeTealMat(rough = 0.36) {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.deepTeal,
    metalness: 0.35,
    roughness: rough,
  });
}

function makeAccentMat(hexColor, emissiveStrength = 0.22) {
  return new THREE.MeshStandardMaterial({
    color: hexColor,
    emissive: hexColor,
    emissiveIntensity: emissiveStrength,
    metalness: 0.25,
    roughness: 0.32,
  });
}

function makePrismMat(strength = 0.65) {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.prism,
    emissive: PALETTE.prism,
    emissiveIntensity: strength,
    metalness: 0.1,
    roughness: 0.22,
  });
}

function addHeadGuide(scaleY = 1.15, opacity = 0.24) {
  const geo = new THREE.SphereGeometry(0.95, 28, 22);
  geo.scale(0.86, scaleY, 1.0);
  const mat = new THREE.MeshPhysicalMaterial({
    color: PALETTE.shellGhost,
    transparent: true,
    opacity,
    roughness: 0.55,
    metalness: 0.0,
    depthWrite: false,
  });
  const head = new THREE.Mesh(geo, mat);
  head.position.set(0, -0.1, 0);
  rootGroup.add(head);
}

function addPulse(start, end, colorHex, speed, phase) {
  const sphere = new THREE.Mesh(
    new THREE.SphereGeometry(0.052, 12, 12),
    new THREE.MeshBasicMaterial({ color: colorHex })
  );
  rootGroup.add(sphere);
  animatedPulses.push({ mesh: sphere, start, end, speed, phase });
}

function addArcTube(radiusX, radiusZ, y, arcStart, arcEnd, tubeR, mat, segs = 40) {
  const pts = [];
  for (let i = 0; i <= segs; i++) {
    const t = arcStart + (arcEnd - arcStart) * (i / segs);
    pts.push(new THREE.Vector3(Math.sin(t) * radiusX, y, Math.cos(t) * radiusZ));
  }
  const curve = new THREE.CatmullRomCurve3(pts);
  const geo = new THREE.TubeGeometry(curve, segs, tubeR, 14, false);
  return new THREE.Mesh(geo, mat);
}

function buildHaloBand() {
  addHeadGuide(1.12, 0.26);

  // Sleek curved forehead-to-temple headband arc.
  const mainArc = addArcTube(0.96, 1.10, 0.16, -Math.PI * 0.62, Math.PI * 0.62, 0.09, makeFloorMat());
  rootGroup.add(tagPart(mainArc, "ergonomics", new THREE.Vector3(0, 0.22, 0.42), PALETTE.prism));

  // Inner prism optical signal track along the forehead arc.
  const traceArc = addArcTube(0.98, 1.12, 0.24, -Math.PI * 0.56, Math.PI * 0.56, 0.022, makePrismMat(0.7));
  rootGroup.add(tagPart(traceArc, "optics", new THREE.Vector3(0, 0.42, 0.65), PALETTE.prism));

  // Dry EEG spring-loaded comb teeth along the brow and temples.
  const combAngles = [-1.45, -0.95, -0.42, 0.42, 0.95, 1.45];
  combAngles.forEach((ang, idx) => {
    const x = Math.sin(ang) * 0.91;
    const z = Math.cos(ang) * 1.04;
    const comb = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.04, 0.16, 12), makeTealMat());
    comb.position.set(x, 0.10, z);
    comb.rotation.set(Math.PI * 0.5, 0, -ang);
    rootGroup.add(tagPart(comb, "ergonomics", new THREE.Vector3(Math.sin(ang) * 0.45, -0.1, Math.cos(ang) * 0.45)));

    // Tiny pin tips representing hair-friendly contact fingers.
    const tip = new THREE.Mesh(
      new THREE.CylinderGeometry(0.015, 0.015, 0.1, 8),
      makeAccentMat(PALETTE.goldDeep, 0.25)
    );
    tip.position.set(x * 0.92, 0.10, z * 0.92);
    tip.rotation.set(Math.PI * 0.5, 0, -ang);
    rootGroup.add(tagPart(tip, "safety", new THREE.Vector3(Math.sin(ang) * 0.25, -0.15, Math.cos(ang) * 0.25)));

    if (idx === 0 || idx === combAngles.length - 1) {
      addPulse(
        new THREE.Vector3(x, 0.24, z),
        new THREE.Vector3(0, 0.24, 1.12),
        PALETTE.prism,
        0.52,
        idx * 0.15
      );
    }
  });

  // Dual forehead fNIRS optical pods with recessed skin-contact shutoff rim.
  for (const side of [-1, 1]) {
    const pod = new THREE.Mesh(
      new THREE.BoxGeometry(0.28, 0.18, 0.12),
      makeAccentMat(PALETTE.alpenglowDeep, 0.35)
    );
    pod.position.set(side * 0.34, 0.16, 1.07);
    pod.rotation.y = side * 0.28;
    rootGroup.add(tagPart(pod, "optics", new THREE.Vector3(side * 0.35, 0.15, 0.78)));

    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.012, 10, 20), makePrismMat(0.8));
    rim.position.set(side * 0.34, 0.16, 1.14);
    rim.rotation.y = side * 0.28;
    rootGroup.add(tagPart(rim, "safety", new THREE.Vector3(side * 0.35, 0.15, 0.96)));
  }

  // PPG ear clip + acoustic/sensory module (< 85 dB SPL capped).
  const ppgArm = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.62, 0.08), makeFloorMat());
  ppgArm.position.set(0.95, -0.15, -0.12);
  rootGroup.add(tagPart(ppgArm, "safety", new THREE.Vector3(0.75, -0.25, 0)));

  const ppgClip = new THREE.Mesh(
    new THREE.TorusGeometry(0.11, 0.032, 12, 24),
    makeAccentMat(PALETTE.goldDeep, 0.32)
  );
  ppgClip.position.set(0.92, -0.50, -0.12);
  ppgClip.rotation.y = Math.PI / 2;
  rootGroup.add(tagPart(ppgClip, "safety", new THREE.Vector3(0.92, -0.55, 0)));

  // Temple local cryptographic vault capsule (zero cloud telemetry default).
  const vault = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.20, 0.42), makeFloorMat(0.28));
  vault.position.set(-0.96, 0.16, -0.18);
  rootGroup.add(tagPart(vault, "vault", new THREE.Vector3(-0.9, 0.15, -0.22), PALETTE.prism));

  const vaultLed = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.08, 0.24), makePrismMat(0.9));
  vaultLed.position.set(-1.04, 0.16, -0.18);
  rootGroup.add(tagPart(vaultLed, "vault", new THREE.Vector3(-1.05, 0.15, -0.22), PALETTE.prism));

  addPulse(
    new THREE.Vector3(0.95, 0.16, -0.12),
    new THREE.Vector3(-0.96, 0.16, -0.18),
    PALETTE.prism,
    0.45,
    0.4
  );
}

function buildHaloCrown() {
  addHeadGuide(1.14, 0.22);

  // Equatorial cortical optical lattice ring.
  const baseRing = new THREE.Mesh(new THREE.TorusGeometry(1.06, 0.085, 18, 56), makeFloorMat());
  baseRing.rotation.x = Math.PI / 2;
  baseRing.position.set(0, 0.06, 0);
  baseRing.scale.set(0.92, 1.04, 1.0);
  rootGroup.add(tagPart(baseRing, "ergonomics", new THREE.Vector3(0, -0.22, 0)));

  // Glowing prism pathway around the crown rim.
  const prismRing = new THREE.Mesh(new THREE.TorusGeometry(1.08, 0.022, 12, 56), makePrismMat(0.75));
  prismRing.rotation.x = Math.PI / 2;
  prismRing.position.set(0, 0.15, 0);
  prismRing.scale.set(0.92, 1.04, 1.0);
  rootGroup.add(tagPart(prismRing, "optics", new THREE.Vector3(0, 0.35, 0), PALETTE.prism));

  // Sagittal and coronal open-frame arches.
  const sagArch = new THREE.Mesh(
    new THREE.TorusGeometry(1.08, 0.055, 14, 48, Math.PI),
    makeTealMat()
  );
  sagArch.rotation.y = Math.PI / 2;
  sagArch.position.set(0, 0.08, 0);
  sagArch.scale.set(1.03, 1.12, 1.0);
  rootGroup.add(tagPart(sagArch, "ergonomics", new THREE.Vector3(0, 0.85, 0)));

  const corArch = new THREE.Mesh(
    new THREE.TorusGeometry(0.98, 0.05, 14, 48, Math.PI),
    makeFloorMat()
  );
  corArch.position.set(0, 0.08, 0);
  corArch.scale.set(1.0, 1.22, 1.0);
  rootGroup.add(tagPart(corArch, "ergonomics", new THREE.Vector3(0, 0.72, 0)));

  // 5 mechanically keyed, hardware-interlocked modular pod bays.
  const podAngles = [0, 1.256, 2.513, 3.77, 5.026];
  podAngles.forEach((ang, idx) => {
    const rX = 0.99;
    const rZ = 1.10;
    const x = Math.sin(ang) * rX;
    const z = Math.cos(ang) * rZ;
    const y = 0.38 + (idx === 0 ? 0.04 : 0.14 * Math.abs(Math.sin(ang)));
    const explodeVec = new THREE.Vector3(Math.sin(ang) * 0.95, 0.42, Math.cos(ang) * 0.95);

    const isOptical = idx % 2 === 0;
    const bayMat = makeAccentMat(
      isOptical ? PALETTE.alpenglowDeep : PALETTE.violetDeep,
      0.3
    );
    const bay = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.24, 0.24), bayMat);
    bay.position.set(x, y, z);
    bay.lookAt(0, 0.28, 0);
    rootGroup.add(tagPart(bay, isOptical ? "optics" : "quantum", explodeVec));

    // Mechanical safety key bezel around each pod bay.
    const bezel = new THREE.Mesh(
      new THREE.TorusGeometry(0.11, 0.018, 10, 20),
      makeAccentMat(PALETTE.goldDeep, 0.3)
    );
    bezel.position.set(x * 1.11, y, z * 1.11);
    bezel.lookAt(0, 0.28, 0);
    rootGroup.add(tagPart(bezel, "safety", explodeVec.clone().multiplyScalar(1.22)));

    // Angled optode / tFUS transducer barrel aiming toward cortex.
    const barrel = new THREE.Mesh(
      new THREE.CylinderGeometry(0.055, 0.075, 0.22, 16),
      makeFloorMat()
    );
    barrel.position.set(x * 0.88, y - 0.02, z * 0.88);
    barrel.lookAt(0, 0.15, 0);
    barrel.rotateX(Math.PI / 2);
    rootGroup.add(tagPart(barrel, isOptical ? "optics" : "quantum", explodeVec.clone().multiplyScalar(0.7)));

    addPulse(
      new THREE.Vector3(x * 0.85, y, z * 0.85),
      new THREE.Vector3(0, 0.22, 0),
      isOptical ? PALETTE.prism : PALETTE.violetDeep,
      0.48 + idx * 0.04,
      idx * 0.18
    );
  });

  // Subtle cortical focus indicator (representing simulated target envelope).
  const focus = new THREE.Mesh(
    new THREE.SphereGeometry(0.12, 16, 16),
    new THREE.MeshBasicMaterial({ color: PALETTE.prism, transparent: true, opacity: 0.45 })
  );
  focus.position.set(0, 0.22, 0);
  rootGroup.add(tagPart(focus, "quantum", new THREE.Vector3(0, 0, 0)));

  // Rear occipital counterweight & local cryptographic vault.
  const rearVault = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.28, 0.26), makeFloorMat(0.26));
  rearVault.position.set(0, -0.02, -1.16);
  rootGroup.add(tagPart(rearVault, "vault", new THREE.Vector3(0, -0.1, -0.95), PALETTE.prism));

  const vaultBar = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.05, 0.04), makePrismMat(0.85));
  vaultBar.position.set(0, 0.02, -1.30);
  rootGroup.add(tagPart(vaultBar, "vault", new THREE.Vector3(0, -0.1, -1.12), PALETTE.prism));
}

function buildHaloRig() {
  addHeadGuide(1.06, 0.18);

  // Clinical floor base ring and twin support stanchions.
  const baseRing = new THREE.Mesh(new THREE.TorusGeometry(2.15, 0.10, 14, 60), makeFloorMat());
  baseRing.rotation.x = Math.PI / 2;
  baseRing.position.set(0, -1.92, 0);
  rootGroup.add(tagPart(baseRing, "ergonomics", new THREE.Vector3(0, -0.5, 0)));

  for (const side of [-1, 1]) {
    const stanchion = new THREE.Mesh(
      new THREE.CylinderGeometry(0.09, 0.12, 3.85, 16),
      makeFloorMat()
    );
    stanchion.position.set(side * 2.15, 0.02, 0);
    rootGroup.add(tagPart(stanchion, "ergonomics", new THREE.Vector3(side * 0.72, 0, 0)));
  }

  // Overhead gantry ring for zero-g counterbalanced suspension.
  const gantry = new THREE.Mesh(new THREE.TorusGeometry(2.18, 0.11, 16, 64), makeFloorMat());
  gantry.rotation.x = Math.PI / 2;
  gantry.position.set(0, 1.92, 0);
  rootGroup.add(tagPart(gantry, "ergonomics", new THREE.Vector3(0, 0.85, 0)));

  // Active matrix-coil field-nulling frame (CH-03).
  for (const zOff of [-1.42, 1.42]) {
    const coil = new THREE.Mesh(
      new THREE.TorusGeometry(1.56, 0.032, 10, 48),
      makeTealMat()
    );
    coil.position.set(0, 0.25, zOff);
    rootGroup.add(tagPart(coil, "quantum", new THREE.Vector3(0, 0, zOff * 0.45)));
  }

  // Counterbalanced gimbal yoke + rear counterweight arm.
  const yoke = new THREE.Mesh(
    new THREE.TorusGeometry(1.52, 0.065, 14, 52, Math.PI),
    makeAccentMat(PALETTE.goldDeep, 0.2)
  );
  yoke.position.set(0, 0.25, 0);
  rootGroup.add(tagPart(yoke, "safety", new THREE.Vector3(0, 0.55, 0)));

  const arm = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.12, 2.35), makeFloorMat());
  arm.position.set(0, 1.62, -0.45);
  rootGroup.add(tagPart(arm, "ergonomics", new THREE.Vector3(0, 1.05, -0.35)));

  const weight = new THREE.Mesh(
    new THREE.CylinderGeometry(0.28, 0.28, 0.44, 24),
    makeAccentMat(PALETTE.goldDeep, 0.22)
  );
  weight.rotation.x = Math.PI / 2;
  weight.position.set(0, 1.62, -1.62);
  rootGroup.add(tagPart(weight, "ergonomics", new THREE.Vector3(0, 1.05, -0.95)));

  // Suspended OPM-MEG / HD-DOT sensor helmet dome.
  const helmetGeo = new THREE.SphereGeometry(1.18, 28, 20, 0, Math.PI * 2, 0, Math.PI * 0.62);
  const helmet = new THREE.Mesh(
    helmetGeo,
    new THREE.MeshStandardMaterial({
      color: PALETTE.floorMid,
      metalness: 0.4,
      roughness: 0.38,
      transparent: true,
      opacity: 0.55,
      side: THREE.DoubleSide,
    })
  );
  helmet.position.set(0, 0.05, 0);
  rootGroup.add(tagPart(helmet, "quantum", new THREE.Vector3(0, 0.35, 0)));

  // Radial OPM-MEG sensor barrels and HD-DOT optode nodes.
  const rings = [
    { lat: 0.32, count: 8 },
    { lat: 0.72, count: 10 },
  ];
  rings.forEach(({ lat, count }, rIdx) => {
    for (let i = 0; i < count; i++) {
      const lon = (Math.PI * 2 * i) / count + rIdx * 0.28;
      const r = 1.24;
      const x = r * Math.sin(lat) * Math.cos(lon);
      const y = 0.05 + r * Math.cos(lat);
      const z = r * Math.sin(lat) * Math.sin(lon);
      const dir = new THREE.Vector3(x, y - 0.05, z).normalize();

      const isOptode = (i + rIdx) % 3 === 0;
      const barrel = new THREE.Mesh(
        new THREE.CylinderGeometry(0.068, 0.068, 0.32, 12),
        makeAccentMat(isOptode ? PALETTE.alpenglowDeep : PALETTE.violetDeep, 0.32)
      );
      barrel.position.set(x, y, z);
      barrel.lookAt(0, 0.05, 0);
      barrel.rotateX(Math.PI / 2);
      rootGroup.add(tagPart(barrel, isOptode ? "optics" : "quantum", dir.multiplyScalar(0.65)));
    }
  });

  // Glowing prism distillation ring connecting helmet to base local vault.
  const distillRing = new THREE.Mesh(
    new THREE.TorusGeometry(1.36, 0.025, 10, 56),
    makePrismMat(0.8)
  );
  distillRing.rotation.x = Math.PI / 2;
  distillRing.position.set(0, -0.02, 0);
  rootGroup.add(tagPart(distillRing, "vault", new THREE.Vector3(0, -0.32, 0), PALETTE.prism));

  const station = new THREE.Mesh(new THREE.BoxGeometry(0.85, 1.15, 0.56), makeFloorMat(0.28));
  station.position.set(2.15, -1.32, 0.95);
  rootGroup.add(tagPart(station, "vault", new THREE.Vector3(0.95, 0, 0.45), PALETTE.prism));

  const stationLed = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.72, 0.18), makePrismMat(0.9));
  stationLed.position.set(1.70, -1.28, 0.95);
  rootGroup.add(tagPart(stationLed, "vault", new THREE.Vector3(0.95, 0, 0.45), PALETTE.prism));

  addPulse(
    new THREE.Vector3(1.36, -0.02, 0),
    new THREE.Vector3(1.70, -1.28, 0.95),
    PALETTE.prism,
    0.55,
    0.0
  );
  addPulse(
    new THREE.Vector3(-1.36, -0.02, 0),
    new THREE.Vector3(1.36, -0.02, 0),
    PALETTE.violetDeep,
    0.42,
    0.5
  );
}

function applyExplode() {
  for (const part of explodableParts) {
    part.position.copy(part.userData.basePos).addScaledVector(part.userData.explodeVec, explodeFactor);
  }
}

function applyHighlight() {
  for (const mesh of interactiveMeshes) {
    const isHit = mesh.userData.subsystemId === selectedSubsystem;
    if (mesh.material && "emissive" in mesh.material && "baseEmissiveHex" in mesh.userData) {
      if (isHit) {
        mesh.material.emissive.setHex(mesh.userData.highlightEmissiveHex);
        mesh.material.emissiveIntensity = Math.max(mesh.userData.baseEmissiveIntensity + 0.36, 0.56);
      } else {
        mesh.material.emissive.setHex(mesh.userData.baseEmissiveHex);
        mesh.material.emissiveIntensity = mesh.userData.baseEmissiveIntensity;
      }
    }
  }
  document.querySelectorAll(".sub-btn").forEach((btn) => {
    const selected = btn.dataset.id === selectedSubsystem;
    btn.classList.toggle("selected", selected);
    btn.setAttribute("aria-pressed", String(selected));
  });
}

function showSubsystemDetail(id) {
  selectedSubsystem = id;
  const sub = SUBSYSTEMS.find((s) => s.id === id) || SUBSYSTEMS[0];
  document.getElementById("detail-clock").textContent = sub.clock;
  document.getElementById("detail-title").textContent = sub.name;
  document.getElementById("detail-body").textContent = sub.body;
  document.getElementById("detail-goal").textContent = sub.goal;
  document.getElementById("detail-challenge").textContent = sub.tag;
  document.getElementById("detail-link").href = `${REPO_CHALLENGE_BASE}${sub.file}`;
  applyHighlight();
}

function buildForm(formKey) {
  currentForm = formKey;
  clearGroup(rootGroup);
  if (formKey === "halo_band") buildHaloBand();
  else if (formKey === "halo_crown") buildHaloCrown();
  else buildHaloRig();

  const meta = FORM_META[formKey];
  document.getElementById("form-badge").textContent = meta.label;
  document.getElementById("clock-badge").textContent = meta.clock;
  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
  applyExplode();
  applyHighlight();

  document.querySelectorAll(".tab").forEach((tab) => {
    const active = tab.dataset.form === formKey;
    tab.classList.toggle("active", active);
    tab.setAttribute("aria-selected", String(active));
  });
}

function populateSidebar() {
  const list = document.getElementById("subsystem-list");
  list.replaceChildren();
  for (const sub of SUBSYSTEMS) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "sub-btn";
    btn.dataset.id = sub.id;
    btn.setAttribute("aria-pressed", String(sub.id === selectedSubsystem));

    const left = document.createElement("span");
    left.className = "sub-label";

    const dot = document.createElement("span");
    dot.className = "dot";
    dot.style.backgroundColor = sub.colorHex;
    left.appendChild(dot);
    left.appendChild(document.createTextNode(sub.name));

    const tag = document.createElement("span");
    tag.className = "tag";
    tag.textContent = sub.tag;

    btn.appendChild(left);
    btn.appendChild(tag);
    btn.addEventListener("click", () => showSubsystemDetail(sub.id));
    list.appendChild(btn);
  }
}

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => buildForm(tab.dataset.form));
});

const explodeRange = document.getElementById("explode-range");
const explodeValue = document.getElementById("explode-value");
explodeRange.addEventListener("input", () => {
  explodeFactor = Number(explodeRange.value) / 100;
  explodeValue.textContent = `${explodeRange.value}%`;
  applyExplode();
});

const togglePulsesBtn = document.getElementById("toggle-pulses");
function syncPulseBtn() {
  togglePulsesBtn.setAttribute("aria-pressed", String(pulsesOn));
  togglePulsesBtn.textContent = pulsesOn ? "Pulses: On" : "Pulses: Off";
}
togglePulsesBtn.addEventListener("click", () => {
  pulsesOn = !pulsesOn;
  syncPulseBtn();
});
syncPulseBtn();

const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
reducedMotionQuery.addEventListener("change", (ev) => {
  if (ev.matches) {
    pulsesOn = false;
    syncPulseBtn();
  }
});

document.getElementById("reset-camera").addEventListener("click", () => {
  const meta = FORM_META[currentForm];
  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
});

canvas.addEventListener("pointerdown", (e) => {
  orbit.dragging = true;
  orbit.moved = false;
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});

canvas.addEventListener("pointermove", (e) => {
  if (!orbit.dragging) return;
  const dx = e.clientX - orbit.lastX;
  const dy = e.clientY - orbit.lastY;
  if (Math.abs(dx) + Math.abs(dy) > 2) orbit.moved = true;
  orbit.azim -= dx * 0.008;
  orbit.elev = Math.max(-0.22, Math.min(1.25, orbit.elev + dy * 0.007));
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  updateCamera();
});

canvas.addEventListener("pointercancel", () => {
  orbit.dragging = false;
});

canvas.addEventListener("pointerup", (e) => {
  orbit.dragging = false;
  if (!orbit.moved) {
    const rect = canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(interactiveMeshes, false);
    if (hits.length > 0 && hits[0].object.userData.subsystemId) {
      showSubsystemDetail(hits[0].object.userData.subsystemId);
    }
  }
});

canvas.addEventListener(
  "wheel",
  (e) => {
    e.preventDefault();
    orbit.radius = Math.max(2.9, Math.min(14.5, orbit.radius + e.deltaY * 0.004));
    updateCamera();
  },
  { passive: false }
);

if (typeof ResizeObserver === "function") {
  new ResizeObserver(resizeRenderer).observe(viewportWrap);
}
window.addEventListener("resize", resizeRenderer);

populateSidebar();
resizeRenderer();
buildForm("halo_band");
showSubsystemDetail("safety");

let lastTime = performance.now();
function animate(now) {
  requestAnimationFrame(animate);
  const dt = Math.max(0, Math.min(0.05, (now - lastTime) / 1000));
  lastTime = now;

  if (pulsesOn) {
    const tSec = now * 0.001;
    for (const p of animatedPulses) {
      p.mesh.visible = true;
      const u = (tSec * p.speed + p.phase) % 1.0;
      p.mesh.position.lerpVectors(p.start, p.end, u);
    }
    rootGroup.rotation.y += dt * 0.08;
  } else {
    for (const p of animatedPulses) {
      p.mesh.visible = false;
    }
  }
  renderer.render(scene, camera);
}
requestAnimationFrame(animate);
