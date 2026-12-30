// Hong Kong at night, drawn in code (no photo). It is only decoration, so screen readers skip it.
const WATER = 640; // height where the city meets the harbour

// Random-looking numbers that are the same on every load
function makeRandom(seed: number) {
  let state = seed;
  return () => {
    state = (state * 16807) % 2147483647;
    return state / 2147483647;
  };
}

type Building = { x: number; width: number; height: number; windows: number };

function makeRow(seed: number, minHeight: number, maxHeight: number, minWidth: number, maxWidth: number) {
  const random = makeRandom(seed);
  const row: Building[] = [];
  let x = -20;
  while (x < 1620) {
    const width = minWidth + random() * (maxWidth - minWidth);
    const height = minHeight + random() * (maxHeight - minHeight);
    row.push({ x, width, height, windows: Math.floor(random() * 3) });
    x += width + random() * 5;
  }
  return row;
}

// removeEvery = 4 switches off every 4th light, so 75% stay on
function makeWindows(seed: number, share: number, removeEvery: number) {
  const random = makeRandom(seed);
  const lights: { x: number; y: number; color: string; opacity: number }[] = [];
  for (let y = 2; y < 100; y += 5) {
    for (let x = 2; x < 56; x += 3.5) {
      if (random() < share) {
        const color = random() < 0.6 ? "#ffd79a" : "#bdeffa";
        lights.push({ x, y, color, opacity: 0.25 + random() * 0.75 });
      }
    }
  }
  return lights.filter((light, i) => (i + 1) % removeEvery !== 0);
}

const farRow = makeRow(11, 110, 215, 14, 34);
const middleRow = makeRow(77, 70, 165, 18, 42);
const nearRow = makeRow(42, 25, 100, 26, 62);
// Each layer has three window patterns, so the buildings don't all look the same
const windowSets = {
  front: [makeWindows(7, 0.34, 4), makeWindows(23, 0.5, 4), makeWindows(99, 0.22, 4)], // 75% of the lights
  middle: [makeWindows(7, 0.34, 10), makeWindows(23, 0.5, 10), makeWindows(99, 0.22, 10)], // 90% of the lights
};
const spokes = [0, 30, 60, 90, 120, 150];

// Without "windows" the buildings stay dark
function Row({ buildings, fill, windows, light = 1 }: { buildings: Building[]; fill: string; windows?: "front" | "middle"; light?: number }) {
  return buildings.map((b) => (
    <g key={b.x}>
      <rect x={b.x} y={WATER - b.height} width={b.width} height={b.height} fill={fill} />
      {windows && (
        <rect x={b.x} y={WATER - b.height} width={b.width} height={b.height} fill={`url(#${windows}${b.windows})`} opacity={light} />
      )}
    </g>
  ));
}

function Tower({ d, windows = 1 }: { d: string; windows?: number }) {
  return (
    <>
      <path d={d} fill="url(#tower)" stroke="#8fd8ea" strokeOpacity="0.35" />
      <path d={d} fill={`url(#front${windows})`} />
    </>
  );
}

// A thin needle that gets narrower towards the top
function Mast({ x, base, top, width, color = "#d9fbff" }: { x: number; base: number; top: number; width: number; color?: string }) {
  const middle = base - (base - top) * 0.4;
  return (
    <>
      <path d={`M${x - width / 2} ${base} L${x - width / 4} ${middle} H${x + width / 4} L${x + width / 2} ${base} Z`} fill={color} opacity="0.65" />
      <path d={`M${x - width / 4} ${middle} L${x - 0.3} ${top} H${x + 0.3} L${x + width / 4} ${middle} Z`} fill={color} opacity="0.95" />
    </>
  );
}

export default function Skyline() {
  return (
    <div aria-hidden="true" className="skyline">
      <svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMin slice" className="h-full w-full">
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#06132e" />
            <stop offset="0.45" stopColor="#0d2f5c" />
            <stop offset="0.72" stopColor="#1f6480" />
          </linearGradient>
          <radialGradient id="glow">
            <stop offset="0" stopColor="#7fe3dc" stopOpacity="0.55" />
            <stop offset="1" stopColor="#7fe3dc" stopOpacity="0" />
          </radialGradient>
          <radialGradient id="warm">
            <stop offset="0" stopColor="#ffbe7a" stopOpacity="0.4" />
            <stop offset="1" stopColor="#ffbe7a" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="far" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#1c4a72" />
            <stop offset="1" stopColor="#2b6c88" />
          </linearGradient>
          <linearGradient id="middle" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#123a62" />
            <stop offset="1" stopColor="#174a70" />
          </linearGradient>
          <linearGradient id="haze" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#5fc0c8" stopOpacity="0" />
            <stop offset="1" stopColor="#5fc0c8" stopOpacity="0.35" />
          </linearGradient>
          <linearGradient id="near" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#0e2b4f" />
            <stop offset="1" stopColor="#11365c" />
          </linearGradient>
          <linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#17426b" />
            <stop offset="0.5" stopColor="#0f3158" />
            <stop offset="1" stopColor="#0a2242" />
          </linearGradient>
          <linearGradient id="crown" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#d9fbff" stopOpacity="0.1" />
            <stop offset="1" stopColor="#d9fbff" stopOpacity="0.75" />
          </linearGradient>
          <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#c9f3ff" stopOpacity="0.55" />
            <stop offset="1" stopColor="#5fb4d6" stopOpacity="0.15" />
          </linearGradient>
          <linearGradient id="goldLight" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#a87c48" />
            <stop offset="1" stopColor="#c9a26a" />
          </linearGradient>
          <linearGradient id="goldDark" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#7d5830" />
            <stop offset="1" stopColor="#a07a48" />
          </linearGradient>
          <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#0e3a5c" stopOpacity="0.15" />
            <stop offset="1" stopColor="#050f24" />
          </linearGradient>
          <filter id="ripple" x="0" y="0" width="1" height="1">
            <feTurbulence type="fractalNoise" baseFrequency="0.006 0.12" numOctaves="2" seed="4" />
            <feDisplacementMap in="SourceGraphic" scale="22" xChannelSelector="R" yChannelSelector="G" />
            <feGaussianBlur stdDeviation="0.9 5" />
          </filter>
          {Object.entries(windowSets).map(([layer, sets]) =>
            sets.map((lights, i) => (
              <pattern key={`${layer}${i}`} id={`${layer}${i}`} width="56" height="100" patternUnits="userSpaceOnUse">
                {lights.map((light) => (
                  <rect key={`${light.x}-${light.y}`} x={light.x} y={light.y} width="1.6" height="2.3" fill={light.color} opacity={light.opacity} />
                ))}
              </pattern>
            )),
          )}
        </defs>

        <rect width="1600" height="900" fill="url(#sky)" />
        <ellipse cx="800" cy="560" rx="620" ry="330" fill="url(#glow)" />
        <ellipse cx="560" cy="640" rx="620" ry="130" fill="url(#warm)" />

        <g id="city">
          {/* The Peak behind the city */}
          <path
            d={`M0 ${WATER} V470 C120 420 190 440 280 400 S430 330 520 350 S660 300 760 330 S930 380 1020 350 S1200 400 1300 380 S1500 450 1600 430 V${WATER} Z`}
            fill="#0c2b50"
          />

          <Row buildings={farRow} fill="url(#far)" />
          <rect y="400" width="1600" height="240" fill="url(#haze)" />
          <Row buildings={middleRow} fill="url(#middle)" windows="middle" light={0.7} />

          <g transform="translate(142 217.6) scale(0.66)">

          {/* The Center: soft steps, neon bands and a needle */}
          <Tower
            d="M452 640 V400 Q453 392 460 386 V378 Q461 370 467 364 V358 Q469 351 475 346 H485 Q491 351 493 358 V364 Q499 370 500 378 V386 Q507 392 508 400 V640 Z"
            windows={2}
          />
          <path d="M460 386 H500 M467 364 H493 M475 346 H485" stroke="#7fe9ff" strokeWidth="1.2" strokeLinecap="round" opacity="0.7" />
          <Mast x={480} base={346} top={288} width={5} />
          {[410, 440, 470, 500, 530].map((y, i) => (
            <rect key={y} x="453" y={y} width="54" height="2" fill={i % 2 ? "#c79bff" : "#7fe9ff"} opacity="0.7" />
          ))}

          {/* Two IFC: curved shoulders and a crown of fins */}
          <Tower d="M700 640 V338 C700 310 705 304 705 280 C705 258 711 252 712 232 H758 C759 252 765 258 765 280 C765 304 770 310 770 338 V640 Z" />
          <path d="M711 234 L713 220 Q735 208 757 220 L759 234 Z" fill="url(#crown)" />
          {[-22, -16.5, -11, -5.5, 0, 5.5, 11, 16.5, 22].map((offset) => {
            const x = 735 + offset;
            const tipX = 735 + offset * 0.88;
            const tipY = 200 + (offset * offset) / 55;
            return (
              <path key={offset} d={`M${x - 1.1} 234 Q${x - 0.9} 216 ${tipX} ${tipY} Q${x + 0.9} 216 ${x + 1.1} 234 Z`} fill="#e9fdff" opacity="0.85" />
            );
          })}

          {/* HSBC: a frame with triangles */}
          <Tower d="M812 640 V478 H826 V462 H884 V478 H898 V640 Z" windows={0} />
          {[492, 532, 572].map((y) => (
            <path key={y} d={`M814 ${y + 16} L834 ${y} L855 ${y + 16} L876 ${y} L896 ${y + 16}`} fill="none" stroke="#ff8f8f" strokeWidth="2.4" opacity="0.85" />
          ))}

          {/* Bank of China Tower: glass roofs, thin triangles and two masts */}
          <Mast x={645} base={308} top={230} width={3.6} />
          <Mast x={654} base={298} top={222} width={3.6} />
          <Tower d="M586 640 V424 L622 388 V330 L658 290 V640 Z" windows={2} />
          <path d="M586 424 L622 388 V424 Z M622 330 L658 290 V330 Z" fill="url(#glass)" />
          <path
            d="M586 424 L658 496 L586 568 L658 640 M658 424 L586 496 L658 568 L586 640 M622 424 L658 377 L622 330 M658 424 L622 377 L658 330 M586 424 H658 M622 330 H658"
            fill="none"
            stroke="#d9f6ff"
            strokeWidth="1.1"
            strokeLinejoin="round"
            opacity="0.6"
          />
          <path d="M586 640 V424 L622 388 V330 L658 290 V640" fill="none" stroke="#e6fcff" strokeWidth="1.5" strokeLinejoin="round" opacity="0.9" />

          </g>

          {/* Central Plaza: a lit gold roof with two sides, and a mast */}
          <g transform="translate(-421 217.6) scale(0.66)">
          <Mast x={1093} base={300} top={228} width={4.4} color="#d9c3a0" />
          <Tower d="M1060 640 V366 Q1060 358 1067 356 V350 H1119 V356 Q1126 358 1126 366 V640 Z" />
          <path d="M1067 350 L1071 341 H1115 L1119 350 Z" fill="#cfae7c" opacity="0.85" />
          <path d="M1072 341 Q1087 318 1093 294 V341 Z" fill="url(#goldLight)" />
          <path d="M1093 294 Q1099 318 1114 341 H1093 Z" fill="url(#goldDark)" />
          <path d="M1078 331 H1108 M1084 320 H1102 M1088.5 309 H1097.5" stroke="#5a3d18" strokeWidth="0.8" opacity="0.45" />
          </g>

          <Row buildings={nearRow} fill="url(#near)" windows="front" light={0.8} />

          {/* Observation wheel on the waterfront */}
          <g stroke="#a5f0ec" fill="none" transform="translate(66 160) scale(0.75)">
            <circle cx="410" cy="588" r="44" strokeWidth="3" />
            <circle cx="410" cy="588" r="38" strokeWidth="1" opacity="0.6" />
            {spokes.map((angle) => (
              <path key={angle} d="M366 588 H454" strokeWidth="0.8" opacity="0.6" transform={`rotate(${angle} 410 588)`} />
            ))}
            <path d="M410 588 L390 640 M410 588 L430 640" strokeWidth="3" />
          </g>
          {/* The sand: a solid colour, so the windows behind it don't show through */}
          <rect x="0" y="636" width="1600" height="4" fill="#80786a" />
        </g>

        {/* The harbour: the same city upside down, blurred by waves */}
        <rect y={WATER} width="1600" height="260" fill="#0a2747" />
        <g filter="url(#ripple)" opacity="0.85">
          <use href="#city" transform={`translate(0 ${WATER * 2}) scale(1 -1)`} />
        </g>
        <rect y={WATER} width="1600" height="260" fill="url(#water)" />
      </svg>
    </div>
  );
}
