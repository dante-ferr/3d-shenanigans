import type { OverlayGroup, OverlayLedStrip } from "./electronicsOverlay";
import { DEFAULT_LED_PALETTE, type LedPaletteRoles } from "./ledPalettes";
import { lookAt, mulMat4, perspective, type GLContext } from "./webgl";

// Up to 22 direct LEDs + 22 window-cavity bounce VPLs = 44 shadowed omnidirectional lights
export const MAX_SHADER_LIGHTS = 44;

/**
 * Chain indices for workspace stops 1..10, matching firmware/diorama/diorama.ino
 * (Stop 2 shares the B1W2 tray at index 3).
 */
export const STOP_LED_IDX: readonly number[] = [2, 3, 4, 6, 7, 9, 12, 13, 19, 17];

/** Height from LED PCB bottom to just above the 5050 emitter dome (0.60 PCB + 1.60 pkg + 0.35 clearance). */
const LED_EMITTER_Z_OFFSET = 2.55;

// 44 lights x 6 cube faces = 264 tiles packed in a 17 x 16 atlas (144x144 px per face -> 2448x2304)
const SHADOW_TILE = 144;
const SHADOW_COLS = 17;
const SHADOW_ROWS = 16;
const SHADOW_ATLAS_W = SHADOW_TILE * SHADOW_COLS; // 2448
const SHADOW_ATLAS_H = SHADOW_TILE * SHADOW_ROWS; // 2304
const SHADOW_NEAR = 0.4;
const SHADOW_FAR = 125.0;

const CUBE_FACES: ReadonlyArray<{ dir: [number, number, number]; up: [number, number, number] }> = [
  { dir: [1, 0, 0], up: [0, 0, 1] },   // 0: +X
  { dir: [-1, 0, 0], up: [0, 0, 1] },  // 1: -X
  { dir: [0, 1, 0], up: [0, 0, 1] },   // 2: +Y
  { dir: [0, -1, 0], up: [0, 0, 1] },  // 3: -Y
  { dir: [0, 0, 1], up: [0, 1, 0] },   // 4: +Z
  { dir: [0, 0, -1], up: [0, 1, 0] },  // 5: -Z
];

export function ledGroupZOffset(group: OverlayGroup, exploded: boolean): number {
  if (!exploded) return 0;
  switch (group) {
    case "plinth":
      return 0;
    case "harness":
      return 12;
    case "deck":
      return 28;
    case "buildings":
    case "car":
      return 56;
  }
}

export interface LedLightUniformData {
  /** Number of physical WS2812B LEDs (for UI display) */
  ledCount: number;
  /** Total active shader lights (direct LEDs + window-cavity bounce VPLs) */
  count: number;
  /** Interleaved vec4 [x, y, z, isBounce (0 or 1)] */
  positions: Float32Array;
  /** Interleaved vec3 linear RGB colors */
  colors: Float32Array;
  posKey: string;
}

/**
 * Compute the window-level hollow cavity Z height inside the building above each LED.
 * Placing a 1-bounce VPL here turns every lit building cavity into a real shadowed
 * lantern whose light pours out through windows onto sidewalks, roads, arches & facades.
 */
function cavityBounceZ(led: OverlayLedStrip, exploded: boolean): number {
  const bldgDz = ledGroupZOffset("buildings", exploded);
  if (led.bid === "MON") return 45.5 + bldgDz;
  if (led.bid === "LW") return 56.5 + bldgDz;
  if (led.zone === "apron") return 21.5 + bldgDz;
  if (led.zone === "terrace") return 50.8 + bldgDz;
  return 44.5 + bldgDz;
}

/**
 * Build uniform arrays for physical WS2812B LEDs plus their 1-bounce building-cavity VPLs.
 */
export function buildLedLightUniforms(
  leds: OverlayLedStrip[],
  options: { exploded: boolean; boxOnly?: boolean; activeStop: number; palette?: LedPaletteRoles | null },
): LedLightUniformData {
  const { exploded, boxOnly = false, activeStop, palette } = options;
  const roles = palette ?? DEFAULT_LED_PALETTE.roles;
  const positions = new Float32Array(MAX_SHADER_LIGHTS * 4);
  const colors = new Float32Array(MAX_SHADER_LIGHTS * 3);
  const ledCount = Math.min(leds.length, 22);

  const activeIdx = activeStop >= 1 && activeStop <= 10 ? STOP_LED_IDX[activeStop - 1] : -1;
  const stopIdxSet = new Set(STOP_LED_IDX);

  let outIdx = 0;

  for (let i = 0; i < ledCount; i++) {
    const led = leds[i];
    const dz = ledGroupZOffset(led.group, exploded);

    let rgb: readonly [number, number, number];

    if (led.idx === activeIdx) {
      rgb = roles.activeStop;
    } else if (led.bid === "MON") {
      rgb = roles.monument;
    } else if (led.bid === "LW" || led.bid === "LE") {
      rgb = roles.loadPair;
    } else if (led.bid === "T") {
      rgb = roles.tower;
    } else if (stopIdxSet.has(led.idx)) {
      rgb = activeStop === 0 ? roles.stopAll : roles.stopInactive;
    } else if (led.zone === "apron") {
      rgb = roles.apron;
    } else {
      rgb = roles.filler;
    }

    const [r, g, b] = rgb;

    // 1) Physical LED emitter (under deck cutout / on harness)
    positions[outIdx * 4] = led.x;
    positions[outIdx * 4 + 1] = led.y;
    positions[outIdx * 4 + 2] = led.z + dz + LED_EMITTER_Z_OFFSET;
    positions[outIdx * 4 + 3] = 0.0; // direct LED
    colors[outIdx * 3] = r;
    colors[outIdx * 3 + 1] = g;
    colors[outIdx * 3 + 2] = b;
    outIdx++;

    // 2) Window-level 1-bounce cavity VPL (shines out through windows onto streets & facades)
    if (!boxOnly && outIdx < MAX_SHADER_LIGHTS) {
      positions[outIdx * 4] = led.x;
      positions[outIdx * 4 + 1] = led.y;
      positions[outIdx * 4 + 2] = cavityBounceZ(led, exploded);
      positions[outIdx * 4 + 3] = 1.0; // 1-bounce cavity VPL
      colors[outIdx * 3] = r * roles.bounceTint[0];
      colors[outIdx * 3 + 1] = g * roles.bounceTint[1];
      colors[outIdx * 3 + 2] = b * roles.bounceTint[2];
      outIdx++;
    }
  }

  return {
    ledCount,
    count: outIdx,
    positions,
    colors,
    posKey: `${outIdx}:${exploded ? 1 : 0}:${boxOnly ? 1 : 0}`,
  };
}

// ============================================================================
// WebGL2 GLSL ES 3.00 — Deferred 42-Light Shadow Atlas + SSAO + HDR Bloom
// ============================================================================

const CLASSIC_VERTEX_SRC = `#version 300 es
in vec3 aPos;
in vec3 aNormal;
in vec3 aColor;
uniform mat4 uMVP;
out vec3 vNormal;
out vec3 vColor;
void main() {
  gl_Position = uMVP * vec4(aPos, 1.0);
  vNormal = aNormal;
  vColor = aColor;
}
`;

const CLASSIC_FRAGMENT_SRC = `#version 300 es
precision highp float;
in vec3 vNormal;
in vec3 vColor;
out vec4 fragColor;
void main() {
  vec3 n = normalize(vNormal);
  float d1 = max(0.0, dot(n, normalize(vec3(0.45, -0.55, 0.70))));
  float d2 = max(0.0, dot(n, normalize(vec3(-0.60, 0.40, 0.45))));
  float k = min(1.18, 0.34 + 0.62 * d1 + 0.24 * d2);
  fragColor = vec4(vColor * k, 1.0);
}
`;

const SHADOW_VERTEX_SRC = `#version 300 es
in vec3 aPos;
uniform mat4 uLightMVP;
void main() {
  gl_Position = uLightMVP * vec4(aPos, 1.0);
}
`;

const SHADOW_FRAGMENT_SRC = `#version 300 es
precision highp float;
void main() {}
`;

const GBUF_VERTEX_SRC = `#version 300 es
in vec3 aPos;
in vec3 aNormal;
in vec3 aColor;
uniform mat4 uMVP;
out vec3 vWorldPos;
out vec3 vNormal;
out vec3 vColor;
void main() {
  gl_Position = uMVP * vec4(aPos, 1.0);
  vWorldPos = aPos;
  vNormal = aNormal;
  vColor = aColor;
}
`;

const GBUF_FRAGMENT_SRC = `#version 300 es
precision highp float;
in vec3 vWorldPos;
in vec3 vNormal;
in vec3 vColor;
layout(location = 0) out vec4 outPos;
layout(location = 1) out vec4 outNorm;
layout(location = 2) out vec4 outAlbedo;
void main() {
  outPos = vec4(vWorldPos, 1.0);
  outNorm = vec4(normalize(vNormal), 1.0);
  outAlbedo = vec4(vColor, 1.0);
}
`;

const FS_QUAD_VERTEX_SRC = `#version 300 es
out vec2 vUv;
void main() {
  vec2 pos = vec2((gl_VertexID == 1) ? 3.0 : -1.0, (gl_VertexID == 2) ? 3.0 : -1.0);
  vUv = pos * 0.5 + 0.5;
  gl_Position = vec4(pos, 0.0, 1.0);
}
`;

const LIGHTING_FRAGMENT_SRC = `#version 300 es
precision highp float;
precision highp int;

const int MAX_LIGHTS = ${MAX_SHADER_LIGHTS};
const float TILE_SIZE = ${SHADOW_TILE}.0;
const float ATLAS_COLS = ${SHADOW_COLS}.0;
const float ATLAS_ROWS = ${SHADOW_ROWS}.0;
const float SHADOW_NEAR = ${SHADOW_NEAR.toFixed(2)};
const float SHADOW_FAR = ${SHADOW_FAR.toFixed(2)};

uniform mat4 uMVP;
uniform vec3 uCameraPos;
uniform vec3 uBgColor;
uniform float uAmbient;
uniform float uLedIntensity;
uniform int uLightCount;
uniform int uHasShadows;
uniform vec4 uLightPos[MAX_LIGHTS];
uniform vec3 uLightColor[MAX_LIGHTS];

uniform sampler2D uGPosTex;
uniform sampler2D uGNormTex;
uniform sampler2D uGAlbedoTex;
uniform sampler2D uShadowAtlas;

in vec2 vUv;
out vec4 fragColor;

// 4-tap PCF omnidirectional shadow lookup in the 16x16 cubemap atlas
float sampleLightShadow(int lightIdx, vec3 worldPos, vec3 normal) {
  vec3 biasedPos = worldPos + normal * 0.24;
  vec3 v = biasedPos - uLightPos[lightIdx].xyz;
  vec3 av = abs(v);

  int face = 0;
  float major = av.x;
  vec2 ndc = vec2(0.0);

  if (av.x >= av.y && av.x >= av.z) {
    major = av.x;
    if (v.x >= 0.0) {
      face = 0;
      ndc = vec2(-v.y, v.z) / major;
    } else {
      face = 1;
      ndc = vec2(v.y, v.z) / major;
    }
  } else if (av.y >= av.x && av.y >= av.z) {
    major = av.y;
    if (v.y >= 0.0) {
      face = 2;
      ndc = vec2(v.x, v.z) / major;
    } else {
      face = 3;
      ndc = vec2(-v.x, v.z) / major;
    }
  } else {
    major = av.z;
    if (v.z >= 0.0) {
      face = 4;
      ndc = vec2(-v.x, v.y) / major;
    } else {
      face = 5;
      ndc = vec2(v.x, v.y) / major;
    }
  }

  if (major <= SHADOW_NEAR || major >= SHADOW_FAR) return 1.0;

  float ndcZ = (SHADOW_FAR + SHADOW_NEAR) / (SHADOW_FAR - SHADOW_NEAR)
             - (2.0 * SHADOW_FAR * SHADOW_NEAR) / ((SHADOW_FAR - SHADOW_NEAR) * major);
  float refDepth = ndcZ * 0.5 + 0.5 - 0.0014;

  int tileIdx = lightIdx * 6 + face;
  float col = float(tileIdx % int(ATLAS_COLS));
  float row = float(tileIdx / int(ATLAS_COLS));

  vec2 localUv = clamp(ndc * 0.5 + 0.5, vec2(1.5 / TILE_SIZE), vec2(1.0 - 1.5 / TILE_SIZE));
  vec2 baseUv = (vec2(col, row) + localUv) / vec2(ATLAS_COLS, ATLAS_ROWS);
  vec2 texel = vec2(0.9 / (TILE_SIZE * ATLAS_COLS), 0.9 / (TILE_SIZE * ATLAS_ROWS));

  float lit = 0.0;
  lit += step(refDepth, texture(uShadowAtlas, baseUv + vec2(-texel.x, -texel.y)).r);
  lit += step(refDepth, texture(uShadowAtlas, baseUv + vec2( texel.x, -texel.y)).r);
  lit += step(refDepth, texture(uShadowAtlas, baseUv + vec2(-texel.x,  texel.y)).r);
  lit += step(refDepth, texture(uShadowAtlas, baseUv + vec2( texel.x,  texel.y)).r);
  return lit * 0.25;
}

float computeSsao(vec3 worldPos, vec3 n, ivec2 pix) {
  vec3 up = abs(n.z) < 0.95 ? vec3(0.0, 0.0, 1.0) : vec3(1.0, 0.0, 0.0);
  vec3 t = normalize(cross(up, n));
  vec3 b = cross(n, t);

  float ang = fract(52.9829189 * fract(0.06711056 * float(pix.x) + 0.00583715 * float(pix.y))) * 6.2831853;
  float ca = cos(ang);
  float sa = sin(ang);

  float occ = 0.0;
  const float radius = 6.5;
  for (int i = 0; i < 12; i++) {
    float fi = float(i) + 0.5;
    float r = sqrt(fi / 12.0);
    float theta = fi * 2.3999632 + ang;
    float sx = r * cos(theta);
    float sy = r * sin(theta);
    float sz = sqrt(max(0.05, 1.0 - r * r * 0.85));

    vec3 sampleDir = normalize(t * (sx * ca - sy * sa) + b * (sx * sa + sy * ca) + n * sz);
    float scale = 0.25 + 0.75 * (fi / 12.0) * (fi / 12.0);
    vec3 samplePos = worldPos + sampleDir * (radius * scale);

    vec4 clip = uMVP * vec4(samplePos, 1.0);
    if (clip.w <= 0.0) continue;
    vec2 suv = (clip.xy / clip.w) * 0.5 + 0.5;
    if (suv.x < 0.0 || suv.x > 1.0 || suv.y < 0.0 || suv.y > 1.0) continue;

    vec4 gSample = texture(uGPosTex, suv);
    if (gSample.w < 0.5) continue;

    vec3 diff = gSample.xyz - worldPos;
    float dist = length(diff);
    float rangeCheck = smoothstep(radius * 1.4, 0.0, dist);
    float facing = dot(n, diff / max(dist, 0.001));
    occ += smoothstep(0.18, 0.65, facing) * rangeCheck;
  }
  return clamp(1.0 - (occ / 12.0) * 1.35, 0.22, 1.0);
}

void main() {
  ivec2 pix = ivec2(gl_FragCoord.xy);
  vec4 posData = texelFetch(uGPosTex, pix, 0);
  if (posData.w < 0.5) {
    fragColor = vec4(uBgColor, 1.0);
    return;
  }

  vec3 worldPos = posData.xyz;
  vec3 n = normalize(texelFetch(uGNormTex, pix, 0).xyz);
  vec3 rawCol = texelFetch(uGAlbedoTex, pix, 0).rgb;

  vec3 viewDir = normalize(uCameraPos - worldPos);
  if (dot(n, viewDir) < 0.0) {
    n = -n;
  }

  vec3 albedo = pow(max(rawCol, vec3(0.0)), vec3(2.2));
  float ao = computeSsao(worldPos, n, pix);

  // 1) Hemisphere ambient light modulated by real-time SSAO + soft room fill
  float hemi = 0.5 + 0.5 * n.z;
  vec3 skyAmb = vec3(0.62, 0.74, 0.96);
  vec3 groundAmb = vec3(0.20, 0.16, 0.14);
  vec3 fillDir = normalize(vec3(0.38, -0.55, 0.74));
  float fillDiff = max(0.0, dot(n, fillDir));
  vec3 color = albedo * uAmbient * ao * (mix(groundAmb, skyAmb, hemi) + 0.32 * fillDiff);

  // 2) Direct LEDs + 1-bounce window-cavity VPLs (all 360-degree shadowed, ZERO wall bleed!)
  if (uLedIntensity > 0.001) {
    vec3 ledAccum = vec3(0.0);
    vec3 emissiveGlow = vec3(0.0);

    for (int i = 0; i < MAX_LIGHTS; i++) {
      if (i >= uLightCount) break;

      vec3 lightPos = uLightPos[i].xyz;
      bool isBounce = uLightPos[i].w > 0.5;

      vec3 toLight = lightPos - worldPos;
      float dist2 = dot(toLight, toLight);

      // Emissive core glow right on the physical 5050 emitter die
      if (!isBounce && dist2 < 2.2 * 2.2) {
        float core = 1.0 - smoothstep(0.6, 2.2, sqrt(dist2));
        emissiveGlow += uLightColor[i] * core * 1.8;
      }

      if (dist2 > SHADOW_FAR * SHADOW_FAR) continue;
      float dist = sqrt(dist2);
      vec3 L = toLight / max(dist, 0.001);

      float ndotl = dot(n, L);
      if (ndotl <= 0.0) continue;

      float vis = uHasShadows == 1 ? sampleLightShadow(i, worldPos, n) : 1.0;
      if (vis <= 0.001) continue;

      // Generous inverse-square falloff so window pools spread richly across roads & neighboring walls
      float atten = isBounce
        ? 1.0 / (1.0 + 0.014 * dist + 0.0016 * dist2)
        : 1.0 / (1.0 + 0.022 * dist + 0.0028 * dist2);

      // Direct 5050 LEDs beam upward; cavity bounce VPLs radiate omnidirectionally out through windows
      float cone = isBounce ? 1.0 : mix(0.20, 1.0, smoothstep(-0.20, 0.30, -L.z));

      vec3 H = normalize(L + viewDir);
      float spec = pow(max(dot(n, H), 0.0), 28.0) * (isBounce ? 0.14 : 0.24);

      ledAccum += uLightColor[i] * (vis * atten * cone) * (albedo * ndotl + vec3(spec));
    }

    color += (ledAccum * 2.4 + emissiveGlow) * uLedIntensity;
  }

  fragColor = vec4(max(color, vec3(0.0)), 1.0);
}
`;

// Bloom Pass 1: Extract bright HDR highlights (glowing windows, interior walls, emitters)
const BLOOM_EXTRACT_FRAGMENT_SRC = `#version 300 es
precision highp float;
uniform sampler2D uHdrTex;
in vec2 vUv;
out vec4 fragColor;
void main() {
  vec3 c = texture(uHdrTex, vUv).rgb;
  float lum = dot(c, vec3(0.2126, 0.7152, 0.0722));
  float soft = smoothstep(0.55, 1.6, lum);
  fragColor = vec4(c * soft, 1.0);
}
`;

// Bloom Pass 2 & 3: Separable 9-tap Gaussian blur
const BLOOM_BLUR_FRAGMENT_SRC = `#version 300 es
precision highp float;
uniform sampler2D uSrcTex;
uniform vec2 uStep;
in vec2 vUv;
out vec4 fragColor;
void main() {
  const float w0 = 0.22702703;
  const float w1 = 0.19459459;
  const float w2 = 0.12162162;
  const float w3 = 0.05405405;
  const float w4 = 0.01621622;
  vec3 sum = texture(uSrcTex, vUv).rgb * w0;
  sum += (texture(uSrcTex, vUv + uStep * 1.0).rgb + texture(uSrcTex, vUv - uStep * 1.0).rgb) * w1;
  sum += (texture(uSrcTex, vUv + uStep * 2.0).rgb + texture(uSrcTex, vUv - uStep * 2.0).rgb) * w2;
  sum += (texture(uSrcTex, vUv + uStep * 3.0).rgb + texture(uSrcTex, vUv - uStep * 3.0).rgb) * w3;
  sum += (texture(uSrcTex, vUv + uStep * 4.0).rgb + texture(uSrcTex, vUv - uStep * 4.0).rgb) * w4;
  fragColor = vec4(sum, 1.0);
}
`;

// Final Composite: HDR + soft optical bloom -> ACES Filmic tone mapping + sRGB gamma
const COMPOSITE_FRAGMENT_SRC = `#version 300 es
precision highp float;
uniform sampler2D uHdrTex;
uniform sampler2D uBloomTex;
in vec2 vUv;
out vec4 fragColor;

vec3 acesToneMap(vec3 x) {
  return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0);
}

void main() {
  vec3 hdr = texture(uHdrTex, vUv).rgb;
  vec3 bloom = texture(uBloomTex, vUv).rgb;
  vec3 color = acesToneMap(max(hdr + bloom * 0.48, vec3(0.0)));
  fragColor = vec4(pow(color, vec3(1.0 / 2.2)), 1.0);
}
`;

// ============================================================================
// WebGL1 GLSL ES 1.00 Fallback (only if browser lacks WebGL2)
// ============================================================================

const FALLBACK_VERTEX_SRC = `
attribute vec3 aPos;
attribute vec3 aNormal;
attribute vec3 aColor;
uniform mat4 uMVP;
varying vec3 vNormal;
varying vec3 vColor;
void main() {
  gl_Position = uMVP * vec4(aPos, 1.0);
  vNormal = aNormal;
  vColor = aColor;
}
`;

const FALLBACK_FRAGMENT_SRC = `
precision mediump float;
varying vec3 vNormal;
varying vec3 vColor;
void main() {
  vec3 n = normalize(vNormal);
  float d1 = max(0.0, dot(n, normalize(vec3(0.45, -0.55, 0.70))));
  float d2 = max(0.0, dot(n, normalize(vec3(-0.60, 0.40, 0.45))));
  float k = min(1.18, 0.34 + 0.62 * d1 + 0.24 * d2);
  gl_FragColor = vec4(vColor * k, 1.0);
}
`;

function compileShader(gl: GLContext, type: number, source: string): WebGLShader {
  const sh = gl.createShader(type);
  if (!sh) throw new Error("Failed to allocate WebGL shader");
  gl.shaderSource(sh, source);
  gl.compileShader(sh);
  if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
    const log = gl.getShaderInfoLog(sh) || "Unknown shader compile error";
    gl.deleteShader(sh);
    throw new Error(log);
  }
  return sh;
}

function linkProgram(gl: GLContext, vsSrc: string, fsSrc: string): WebGLProgram {
  const vs = compileShader(gl, gl.VERTEX_SHADER, vsSrc);
  const fs = compileShader(gl, gl.FRAGMENT_SHADER, fsSrc);
  const program = gl.createProgram();
  if (!program) throw new Error("Failed to allocate WebGL program");
  gl.attachShader(program, vs);
  gl.attachShader(program, fs);
  gl.linkProgram(program);
  gl.deleteShader(vs);
  gl.deleteShader(fs);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
    const log = gl.getProgramInfoLog(program) || "Unknown shader link error";
    gl.deleteProgram(program);
    throw new Error(log);
  }
  return program;
}

export interface PrintableRenderPipeline {
  isWebGL2: boolean;
  supportsDeferredShader: boolean;
  uploadMesh(stlData: Float32Array, overlayData: Float32Array | null): void;
  resize(width: number, height: number): void;
  render(params: {
    width: number;
    height: number;
    mvp: Float32Array;
    cameraPos: [number, number, number];
    shaderMode: boolean;
    ambientIntensity: number;
    ledIntensity: number;
    leds: LedLightUniformData;
  }): void;
  dispose(): void;
}

function createTex2D(
  gl: WebGL2RenderingContext,
  width: number,
  height: number,
  internalFormat: number,
  format: number,
  type: number,
  linear: boolean,
): WebGLTexture {
  const tex = gl.createTexture()!;
  gl.bindTexture(gl.TEXTURE_2D, tex);
  const filter = linear ? gl.LINEAR : gl.NEAREST;
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, filter);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, filter);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(gl.TEXTURE_2D, 0, internalFormat, width, height, 0, format, type, null);
  return tex;
}

export function createPrintableRenderPipeline(gl: GLContext, isWebGL2: boolean): PrintableRenderPipeline {
  const vbo = gl.createBuffer()!;
  let stlVertexCount = 0;
  let totalVertexCount = 0;

  if (!isWebGL2) {
    const prog = linkProgram(gl, FALLBACK_VERTEX_SRC, FALLBACK_FRAGMENT_SRC);
    const aPos = gl.getAttribLocation(prog, "aPos");
    const aNormal = gl.getAttribLocation(prog, "aNormal");
    const aColor = gl.getAttribLocation(prog, "aColor");
    const uMVP = gl.getUniformLocation(prog, "uMVP");

    return {
      isWebGL2: false,
      supportsDeferredShader: false,
      uploadMesh(stlData, overlayData) {
        const len = stlData.length + (overlayData ? overlayData.length : 0);
        const merged = new Float32Array(len);
        merged.set(stlData, 0);
        if (overlayData) merged.set(overlayData, stlData.length);
        gl.bindBuffer(gl.ARRAY_BUFFER, vbo);
        gl.bufferData(gl.ARRAY_BUFFER, merged, gl.STATIC_DRAW);
        stlVertexCount = Math.floor(stlData.length / 9);
        totalVertexCount = Math.floor(len / 9);
      },
      resize() {},
      render({ width, height, mvp }) {
        gl.viewport(0, 0, width, height);
        gl.clearColor(0.067, 0.082, 0.106, 1);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        if (totalVertexCount === 0) return;
        gl.enable(gl.DEPTH_TEST);
        gl.useProgram(prog);
        gl.uniformMatrix4fv(uMVP, false, mvp);
        gl.bindBuffer(gl.ARRAY_BUFFER, vbo);
        gl.enableVertexAttribArray(aPos);
        gl.enableVertexAttribArray(aNormal);
        gl.enableVertexAttribArray(aColor);
        gl.vertexAttribPointer(aPos, 3, gl.FLOAT, false, 36, 0);
        gl.vertexAttribPointer(aNormal, 3, gl.FLOAT, false, 36, 12);
        gl.vertexAttribPointer(aColor, 3, gl.FLOAT, false, 36, 24);
        gl.drawArrays(gl.TRIANGLES, 0, totalVertexCount);
      },
      dispose() {
        gl.deleteBuffer(vbo);
        gl.deleteProgram(prog);
      },
    };
  }

  const gl2 = gl as WebGL2RenderingContext;
  const supportsDeferredShader = Boolean(gl2.getExtension("EXT_color_buffer_float"));

  const classicProg = linkProgram(gl2, CLASSIC_VERTEX_SRC, CLASSIC_FRAGMENT_SRC);
  const shadowProg = linkProgram(gl2, SHADOW_VERTEX_SRC, SHADOW_FRAGMENT_SRC);
  const gbufProg = linkProgram(gl2, GBUF_VERTEX_SRC, GBUF_FRAGMENT_SRC);
  const lightProg = linkProgram(gl2, FS_QUAD_VERTEX_SRC, LIGHTING_FRAGMENT_SRC);
  const bloomExtractProg = linkProgram(gl2, FS_QUAD_VERTEX_SRC, BLOOM_EXTRACT_FRAGMENT_SRC);
  const bloomBlurProg = linkProgram(gl2, FS_QUAD_VERTEX_SRC, BLOOM_BLUR_FRAGMENT_SRC);
  const compositeProg = linkProgram(gl2, FS_QUAD_VERTEX_SRC, COMPOSITE_FRAGMENT_SRC);

  const classicMvp = gl2.getUniformLocation(classicProg, "uMVP");
  const shadowLightMvp = gl2.getUniformLocation(shadowProg, "uLightMVP");
  const gbufMvp = gl2.getUniformLocation(gbufProg, "uMVP");

  const uLightMVP = gl2.getUniformLocation(lightProg, "uMVP");
  const uCameraPos = gl2.getUniformLocation(lightProg, "uCameraPos");
  const uBgColor = gl2.getUniformLocation(lightProg, "uBgColor");
  const uAmbient = gl2.getUniformLocation(lightProg, "uAmbient");
  const uLedIntensity = gl2.getUniformLocation(lightProg, "uLedIntensity");
  const uLightCount = gl2.getUniformLocation(lightProg, "uLightCount");
  const uHasShadows = gl2.getUniformLocation(lightProg, "uHasShadows");
  const uLightPos = gl2.getUniformLocation(lightProg, "uLightPos");
  const uLightColor = gl2.getUniformLocation(lightProg, "uLightColor");
  const uGPosTex = gl2.getUniformLocation(lightProg, "uGPosTex");
  const uGNormTex = gl2.getUniformLocation(lightProg, "uGNormTex");
  const uGAlbedoTex = gl2.getUniformLocation(lightProg, "uGAlbedoTex");
  const uShadowAtlas = gl2.getUniformLocation(lightProg, "uShadowAtlas");

  const uExtractHdrTex = gl2.getUniformLocation(bloomExtractProg, "uHdrTex");
  const uBlurSrcTex = gl2.getUniformLocation(bloomBlurProg, "uSrcTex");
  const uBlurStep = gl2.getUniformLocation(bloomBlurProg, "uStep");
  const uCompHdrTex = gl2.getUniformLocation(compositeProg, "uHdrTex");
  const uCompBloomTex = gl2.getUniformLocation(compositeProg, "uBloomTex");

  const setupVao = (prog: WebGLProgram) => {
    const vao = gl2.createVertexArray()!;
    gl2.bindVertexArray(vao);
    gl2.bindBuffer(gl2.ARRAY_BUFFER, vbo);
    const pLoc = gl2.getAttribLocation(prog, "aPos");
    const nLoc = gl2.getAttribLocation(prog, "aNormal");
    const cLoc = gl2.getAttribLocation(prog, "aColor");
    if (pLoc >= 0) {
      gl2.enableVertexAttribArray(pLoc);
      gl2.vertexAttribPointer(pLoc, 3, gl2.FLOAT, false, 36, 0);
    }
    if (nLoc >= 0) {
      gl2.enableVertexAttribArray(nLoc);
      gl2.vertexAttribPointer(nLoc, 3, gl2.FLOAT, false, 36, 12);
    }
    if (cLoc >= 0) {
      gl2.enableVertexAttribArray(cLoc);
      gl2.vertexAttribPointer(cLoc, 3, gl2.FLOAT, false, 36, 24);
    }
    gl2.bindVertexArray(null);
    return vao;
  };

  const classicVao = setupVao(classicProg);
  const shadowVao = setupVao(shadowProg);
  const gbufVao = setupVao(gbufProg);
  const emptyVao = gl2.createVertexArray()!;

  // 2304 x 2304 DEPTH_COMPONENT24 omnidirectional shadow atlas for up to 42x6 lights
  const shadowAtlasTex = createTex2D(
    gl2,
    SHADOW_ATLAS_W,
    SHADOW_ATLAS_H,
    gl2.DEPTH_COMPONENT24,
    gl2.DEPTH_COMPONENT,
    gl2.UNSIGNED_INT,
    false,
  );
  const shadowFbo = gl2.createFramebuffer()!;
  gl2.bindFramebuffer(gl2.FRAMEBUFFER, shadowFbo);
  gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.DEPTH_ATTACHMENT, gl2.TEXTURE_2D, shadowAtlasTex, 0);
  gl2.drawBuffers([gl2.NONE]);
  gl2.readBuffer(gl2.NONE);
  gl2.bindFramebuffer(gl2.FRAMEBUFFER, null);

  const shadowProj = perspective(Math.PI / 2, 1.0, SHADOW_NEAR, SHADOW_FAR);
  let shadowDirty = true;
  let lastShadowPosKey = "";
  let hasShadows = false;

  // Screen-resolution G-Buffer + HDR + Quarter-res Bloom Ping-Pong
  let gbW = 0;
  let gbH = 0;
  let bloomW = 0;
  let bloomH = 0;
  let gFbo: WebGLFramebuffer | null = null;
  let gPos: WebGLTexture | null = null;
  let gNorm: WebGLTexture | null = null;
  let gAlbedo: WebGLTexture | null = null;
  let depthRb: WebGLRenderbuffer | null = null;
  let hdrFbo: WebGLFramebuffer | null = null;
  let hdrTex: WebGLTexture | null = null;
  let bloomFboA: WebGLFramebuffer | null = null;
  let bloomTexA: WebGLTexture | null = null;
  let bloomFboB: WebGLFramebuffer | null = null;
  let bloomTexB: WebGLTexture | null = null;

  const destroyTargets = () => {
    if (gFbo) gl2.deleteFramebuffer(gFbo);
    if (gPos) gl2.deleteTexture(gPos);
    if (gNorm) gl2.deleteTexture(gNorm);
    if (gAlbedo) gl2.deleteTexture(gAlbedo);
    if (depthRb) gl2.deleteRenderbuffer(depthRb);
    if (hdrFbo) gl2.deleteFramebuffer(hdrFbo);
    if (hdrTex) gl2.deleteTexture(hdrTex);
    if (bloomFboA) gl2.deleteFramebuffer(bloomFboA);
    if (bloomTexA) gl2.deleteTexture(bloomTexA);
    if (bloomFboB) gl2.deleteFramebuffer(bloomFboB);
    if (bloomTexB) gl2.deleteTexture(bloomTexB);
    gFbo = null; gPos = null; gNorm = null; gAlbedo = null; depthRb = null;
    hdrFbo = null; hdrTex = null;
    bloomFboA = null; bloomTexA = null; bloomFboB = null; bloomTexB = null;
  };

  const ensureTargets = (w: number, h: number) => {
    if (!supportsDeferredShader || (gbW === w && gbH === h && gFbo)) return;
    destroyTargets();
    gbW = Math.max(1, w);
    gbH = Math.max(1, h);
    bloomW = Math.max(1, Math.round(gbW / 4));
    bloomH = Math.max(1, Math.round(gbH / 4));

    gPos = createTex2D(gl2, gbW, gbH, gl2.RGBA32F, gl2.RGBA, gl2.FLOAT, false);
    gNorm = createTex2D(gl2, gbW, gbH, gl2.RGBA16F, gl2.RGBA, gl2.HALF_FLOAT, false);
    gAlbedo = createTex2D(gl2, gbW, gbH, gl2.RGBA8, gl2.RGBA, gl2.UNSIGNED_BYTE, false);
    depthRb = gl2.createRenderbuffer()!;
    gl2.bindRenderbuffer(gl2.RENDERBUFFER, depthRb);
    gl2.renderbufferStorage(gl2.RENDERBUFFER, gl2.DEPTH_COMPONENT24, gbW, gbH);

    gFbo = gl2.createFramebuffer()!;
    gl2.bindFramebuffer(gl2.FRAMEBUFFER, gFbo);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT0, gl2.TEXTURE_2D, gPos, 0);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT1, gl2.TEXTURE_2D, gNorm, 0);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT2, gl2.TEXTURE_2D, gAlbedo, 0);
    gl2.framebufferRenderbuffer(gl2.FRAMEBUFFER, gl2.DEPTH_ATTACHMENT, gl2.RENDERBUFFER, depthRb);
    gl2.drawBuffers([gl2.COLOR_ATTACHMENT0, gl2.COLOR_ATTACHMENT1, gl2.COLOR_ATTACHMENT2]);

    hdrTex = createTex2D(gl2, gbW, gbH, gl2.RGBA16F, gl2.RGBA, gl2.HALF_FLOAT, true);
    hdrFbo = gl2.createFramebuffer()!;
    gl2.bindFramebuffer(gl2.FRAMEBUFFER, hdrFbo);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT0, gl2.TEXTURE_2D, hdrTex, 0);

    bloomTexA = createTex2D(gl2, bloomW, bloomH, gl2.RGBA16F, gl2.RGBA, gl2.HALF_FLOAT, true);
    bloomFboA = gl2.createFramebuffer()!;
    gl2.bindFramebuffer(gl2.FRAMEBUFFER, bloomFboA);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT0, gl2.TEXTURE_2D, bloomTexA, 0);

    bloomTexB = createTex2D(gl2, bloomW, bloomH, gl2.RGBA16F, gl2.RGBA, gl2.HALF_FLOAT, true);
    bloomFboB = gl2.createFramebuffer()!;
    gl2.bindFramebuffer(gl2.FRAMEBUFFER, bloomFboB);
    gl2.framebufferTexture2D(gl2.FRAMEBUFFER, gl2.COLOR_ATTACHMENT0, gl2.TEXTURE_2D, bloomTexB, 0);

    gl2.bindFramebuffer(gl2.FRAMEBUFFER, null);
  };

  const bakeShadowAtlas = (leds: LedLightUniformData) => {
    if (stlVertexCount === 0 || leds.count === 0) {
      hasShadows = false;
      shadowDirty = false;
      return;
    }

    gl2.bindFramebuffer(gl2.FRAMEBUFFER, shadowFbo);
    gl2.viewport(0, 0, SHADOW_ATLAS_W, SHADOW_ATLAS_H);
    gl2.disable(gl2.SCISSOR_TEST);
    gl2.enable(gl2.DEPTH_TEST);
    gl2.depthMask(true);
    gl2.clear(gl2.DEPTH_BUFFER_BIT);
    gl2.colorMask(false, false, false, false);

    gl2.useProgram(shadowProg);
    gl2.bindVertexArray(shadowVao);
    gl2.enable(gl2.SCISSOR_TEST);

    for (let i = 0; i < leds.count; i++) {
      const lx = leds.positions[i * 4];
      const ly = leds.positions[i * 4 + 1];
      const lz = leds.positions[i * 4 + 2];
      const eye: [number, number, number] = [lx, ly, lz];

      for (let f = 0; f < 6; f++) {
        const tileIdx = i * 6 + f;
        const col = tileIdx % SHADOW_COLS;
        const row = Math.floor(tileIdx / SHADOW_COLS);
        const vx = col * SHADOW_TILE;
        const vy = row * SHADOW_TILE;
        gl2.viewport(vx, vy, SHADOW_TILE, SHADOW_TILE);
        gl2.scissor(vx, vy, SHADOW_TILE, SHADOW_TILE);

        const face = CUBE_FACES[f];
        const target: [number, number, number] = [lx + face.dir[0], ly + face.dir[1], lz + face.dir[2]];
        const lightMvp = mulMat4(shadowProj, lookAt(eye, target, face.up));
        gl2.uniformMatrix4fv(shadowLightMvp, false, lightMvp);
        gl2.drawArrays(gl2.TRIANGLES, 0, stlVertexCount);
      }
    }

    gl2.disable(gl2.SCISSOR_TEST);
    gl2.colorMask(true, true, true, true);
    gl2.bindVertexArray(null);
    gl2.bindFramebuffer(gl2.FRAMEBUFFER, null);

    hasShadows = true;
    shadowDirty = false;
    lastShadowPosKey = leds.posKey;
  };

  return {
    isWebGL2: true,
    supportsDeferredShader,

    uploadMesh(stlData, overlayData) {
      const len = stlData.length + (overlayData ? overlayData.length : 0);
      const merged = new Float32Array(len);
      merged.set(stlData, 0);
      if (overlayData) merged.set(overlayData, stlData.length);
      gl2.bindBuffer(gl2.ARRAY_BUFFER, vbo);
      gl2.bufferData(gl2.ARRAY_BUFFER, merged, gl2.STATIC_DRAW);
      stlVertexCount = Math.floor(stlData.length / 9);
      totalVertexCount = Math.floor(len / 9);
      shadowDirty = true;
    },

    resize(width, height) {
      ensureTargets(width, height);
    },

    render({ width, height, mvp, cameraPos, shaderMode, ambientIntensity, ledIntensity, leds }) {
      if (!shaderMode || !supportsDeferredShader) {
        gl2.bindFramebuffer(gl2.FRAMEBUFFER, null);
        gl2.viewport(0, 0, width, height);
        gl2.clearColor(0.067, 0.082, 0.106, 1);
        gl2.clear(gl2.COLOR_BUFFER_BIT | gl2.DEPTH_BUFFER_BIT);
        if (totalVertexCount === 0) return;
        gl2.enable(gl2.DEPTH_TEST);
        gl2.useProgram(classicProg);
        gl2.uniformMatrix4fv(classicMvp, false, mvp);
        gl2.bindVertexArray(classicVao);
        gl2.drawArrays(gl2.TRIANGLES, 0, totalVertexCount);
        gl2.bindVertexArray(null);
        return;
      }

      ensureTargets(width, height);
      if (!gFbo || !gPos || !gNorm || !gAlbedo || !hdrFbo || !hdrTex || !bloomFboA || !bloomTexA || !bloomFboB || !bloomTexB) return;

      if (shadowDirty || leds.posKey !== lastShadowPosKey) {
        bakeShadowAtlas(leds);
      }

      // Pass 1: G-Buffer rasterization
      gl2.bindFramebuffer(gl2.FRAMEBUFFER, gFbo);
      gl2.viewport(0, 0, gbW, gbH);
      gl2.clearColor(0, 0, 0, 0);
      gl2.clear(gl2.COLOR_BUFFER_BIT | gl2.DEPTH_BUFFER_BIT);
      if (totalVertexCount > 0) {
        gl2.enable(gl2.DEPTH_TEST);
        gl2.useProgram(gbufProg);
        gl2.uniformMatrix4fv(gbufMvp, false, mvp);
        gl2.bindVertexArray(gbufVao);
        gl2.drawArrays(gl2.TRIANGLES, 0, totalVertexCount);
        gl2.bindVertexArray(null);
      }

      // Pass 2: Deferred HDR lighting (direct LEDs + window-cavity bounce VPLs + SSAO)
      gl2.bindFramebuffer(gl2.FRAMEBUFFER, hdrFbo);
      gl2.viewport(0, 0, gbW, gbH);
      gl2.disable(gl2.DEPTH_TEST);
      gl2.useProgram(lightProg);
      const bgLin = 0.002 + 0.012 * ambientIntensity;
      gl2.uniformMatrix4fv(uLightMVP, false, mvp);
      gl2.uniform3f(uCameraPos, cameraPos[0], cameraPos[1], cameraPos[2]);
      gl2.uniform3f(uBgColor, bgLin * 0.78, bgLin * 1.0, bgLin * 1.45);
      gl2.uniform1f(uAmbient, ambientIntensity);
      gl2.uniform1f(uLedIntensity, ledIntensity);
      gl2.uniform1i(uLightCount, leds.count);
      gl2.uniform1i(uHasShadows, hasShadows ? 1 : 0);
      gl2.uniform4fv(uLightPos, leds.positions);
      gl2.uniform3fv(uLightColor, leds.colors);

      gl2.activeTexture(gl2.TEXTURE0);
      gl2.bindTexture(gl2.TEXTURE_2D, gPos);
      gl2.uniform1i(uGPosTex, 0);
      gl2.activeTexture(gl2.TEXTURE1);
      gl2.bindTexture(gl2.TEXTURE_2D, gNorm);
      gl2.uniform1i(uGNormTex, 1);
      gl2.activeTexture(gl2.TEXTURE2);
      gl2.bindTexture(gl2.TEXTURE_2D, gAlbedo);
      gl2.uniform1i(uGAlbedoTex, 2);
      gl2.activeTexture(gl2.TEXTURE3);
      gl2.bindTexture(gl2.TEXTURE_2D, shadowAtlasTex);
      gl2.uniform1i(uShadowAtlas, 3);

      gl2.bindVertexArray(emptyVao);
      gl2.drawArrays(gl2.TRIANGLES, 0, 3);

      // Pass 3: Extract HDR bloom at quarter resolution
      gl2.bindFramebuffer(gl2.FRAMEBUFFER, bloomFboA);
      gl2.viewport(0, 0, bloomW, bloomH);
      gl2.useProgram(bloomExtractProg);
      gl2.activeTexture(gl2.TEXTURE0);
      gl2.bindTexture(gl2.TEXTURE_2D, hdrTex);
      gl2.uniform1i(uExtractHdrTex, 0);
      gl2.drawArrays(gl2.TRIANGLES, 0, 3);

      // Pass 4: 2-pass wide separable Gaussian blur (H + V, twice for smooth wide glow)
      gl2.useProgram(bloomBlurProg);
      for (let pass = 0; pass < 2; pass++) {
        const radius = pass === 0 ? 1.2 : 2.2;
        gl2.bindFramebuffer(gl2.FRAMEBUFFER, bloomFboB);
        gl2.activeTexture(gl2.TEXTURE0);
        gl2.bindTexture(gl2.TEXTURE_2D, bloomTexA);
        gl2.uniform1i(uBlurSrcTex, 0);
        gl2.uniform2f(uBlurStep, radius / bloomW, 0);
        gl2.drawArrays(gl2.TRIANGLES, 0, 3);

        gl2.bindFramebuffer(gl2.FRAMEBUFFER, bloomFboA);
        gl2.activeTexture(gl2.TEXTURE0);
        gl2.bindTexture(gl2.TEXTURE_2D, bloomTexB);
        gl2.uniform1i(uBlurSrcTex, 0);
        gl2.uniform2f(uBlurStep, 0, radius / bloomH);
        gl2.drawArrays(gl2.TRIANGLES, 0, 3);
      }

      // Pass 5: Composite HDR + Bloom -> ACES Filmic tone mapping + sRGB gamma
      gl2.bindFramebuffer(gl2.FRAMEBUFFER, null);
      gl2.viewport(0, 0, width, height);
      gl2.useProgram(compositeProg);
      gl2.activeTexture(gl2.TEXTURE0);
      gl2.bindTexture(gl2.TEXTURE_2D, hdrTex);
      gl2.uniform1i(uCompHdrTex, 0);
      gl2.activeTexture(gl2.TEXTURE1);
      gl2.bindTexture(gl2.TEXTURE_2D, bloomTexA);
      gl2.uniform1i(uCompBloomTex, 1);
      gl2.drawArrays(gl2.TRIANGLES, 0, 3);
      gl2.bindVertexArray(null);
    },

    dispose() {
      destroyTargets();
      gl2.deleteFramebuffer(shadowFbo);
      gl2.deleteTexture(shadowAtlasTex);
      gl2.deleteVertexArray(classicVao);
      gl2.deleteVertexArray(shadowVao);
      gl2.deleteVertexArray(gbufVao);
      gl2.deleteVertexArray(emptyVao);
      gl2.deleteBuffer(vbo);
      gl2.deleteProgram(classicProg);
      gl2.deleteProgram(shadowProg);
      gl2.deleteProgram(gbufProg);
      gl2.deleteProgram(lightProg);
      gl2.deleteProgram(bloomExtractProg);
      gl2.deleteProgram(bloomBlurProg);
      gl2.deleteProgram(compositeProg);
    },
  };
}
