"use client";

import { useCallback, useEffect, useRef } from "react";
import type { PointerEvent as ReactPointerEvent } from "react";
import { lookAt, mulMat4, perspective } from "./webgl";

export type Vec3 = [number, number, number];

export const CAMERA_FOV = 0.72;
export const MAX_PITCH = Math.PI / 2 - 0.02;
const MOVE_SPEED_MM_S = 110;
const SCROLL_SPEED_MM_PX = 0.18;
const LOOK_SENSITIVITY = 0.0065;
const PAN_SPEED_MM_PX = 0.25;

export interface FreeCameraDefaults {
  pos: Vec3;
  yaw: number;
  pitch: number;
}

export interface FreeCameraState {
  pos: Vec3;
  yaw: number;
  pitch: number;
  mode: "none" | "look" | "pan";
  lastX: number;
  lastY: number;
  downX: number;
  downY: number;
  downButton: number;
  moved: boolean;
}

/** Convert an orbit-style framing (target + yaw + elevation pitch + distance) into a fly-camera pose. */
export function poseFromTarget(
  target: Vec3,
  yaw: number,
  elevationPitch: number,
  dist: number,
): FreeCameraDefaults {
  const cp = Math.cos(elevationPitch);
  const sp = Math.sin(elevationPitch);
  return {
    pos: [
      target[0] + dist * cp * Math.sin(yaw),
      target[1] - dist * cp * Math.cos(yaw),
      target[2] + dist * sp,
    ],
    yaw,
    pitch: -elevationPitch,
  };
}

export function createFreeCamera(defaults: FreeCameraDefaults): FreeCameraState {
  return {
    pos: [defaults.pos[0], defaults.pos[1], defaults.pos[2]],
    yaw: defaults.yaw,
    pitch: defaults.pitch,
    mode: "none",
    lastX: 0,
    lastY: 0,
    downX: 0,
    downY: 0,
    downButton: -1,
    moved: false,
  };
}

export function resetFreeCamera(cam: FreeCameraState, defaults: FreeCameraDefaults): void {
  cam.pos[0] = defaults.pos[0];
  cam.pos[1] = defaults.pos[1];
  cam.pos[2] = defaults.pos[2];
  cam.yaw = defaults.yaw;
  cam.pitch = defaults.pitch;
  cam.mode = "none";
}

export function getCameraBasis(cam: FreeCameraState): {
  fwd: Vec3;
  right: Vec3;
  up: Vec3;
} {
  const cp = Math.cos(cam.pitch);
  const sp = Math.sin(cam.pitch);
  const sy = Math.sin(cam.yaw);
  const cy = Math.cos(cam.yaw);

  // yaw = 0, pitch = 0 looks toward +Y (from front toward back); pitch > 0 looks up (+Z).
  const fwd: Vec3 = [-cp * sy, cp * cy, sp];
  const right: Vec3 = [cy, sy, 0];
  // cross(right, fwd) for world Z-up camera basis
  const up: Vec3 = [
    right[1] * fwd[2] - right[2] * fwd[1],
    right[2] * fwd[0] - right[0] * fwd[2],
    right[0] * fwd[1] - right[1] * fwd[0],
  ];
  return { fwd, right, up };
}

export function getCameraMVP(cam: FreeCameraState, width: number, height: number): Float32Array {
  const { fwd } = getCameraBasis(cam);
  const lookTarget: Vec3 = [
    cam.pos[0] + fwd[0] * 100,
    cam.pos[1] + fwd[1] * 100,
    cam.pos[2] + fwd[2] * 100,
  ];
  return mulMat4(
    perspective(CAMERA_FOV, width / Math.max(1, height), 0.5, 4000),
    lookAt(cam.pos, lookTarget, [0, 0, 1]),
  );
}

/** Rotate camera look direction in place (dragging right turns right, dragging up looks up). */
export function lookCamera(cam: FreeCameraState, dx: number, dy: number): void {
  cam.yaw -= dx * LOOK_SENSITIVITY;
  cam.pitch = Math.min(MAX_PITCH, Math.max(-MAX_PITCH, cam.pitch - dy * LOOK_SENSITIVITY));
}

/** Slide camera sideways/vertically parallel to the screen plane without rotating. */
export function panCamera(cam: FreeCameraState, dx: number, dy: number): void {
  const { right, up } = getCameraBasis(cam);
  cam.pos[0] += (-right[0] * dx + up[0] * dy) * PAN_SPEED_MM_PX;
  cam.pos[1] += (-right[1] * dx + up[1] * dy) * PAN_SPEED_MM_PX;
  cam.pos[2] += (-right[2] * dx + up[2] * dy) * PAN_SPEED_MM_PX;
}

/** Move forward/backward along the camera's look direction on wheel scroll. */
export function dollyCamera(cam: FreeCameraState, deltaY: number, isPinch: boolean): void {
  const { fwd } = getCameraBasis(cam);
  const amount = -deltaY * (isPinch ? SCROLL_SPEED_MM_PX * 3 : SCROLL_SPEED_MM_PX);
  cam.pos[0] += fwd[0] * amount;
  cam.pos[1] += fwd[1] * amount;
  cam.pos[2] += fwd[2] * amount;
}

/** Move relative to camera yaw parallel to the floor (W/S forward/back, A/D strafe, Space up, Shift down). */
export function stepCameraKeys(cam: FreeCameraState, keys: Set<string>, dt: number): void {
  if (keys.size === 0) return;
  let moveF = 0;
  let moveR = 0;
  let moveU = 0;
  if (keys.has("KeyW") || keys.has("ArrowUp")) moveF += 1;
  if (keys.has("KeyS") || keys.has("ArrowDown")) moveF -= 1;
  if (keys.has("KeyD") || keys.has("ArrowRight")) moveR += 1;
  if (keys.has("KeyA") || keys.has("ArrowLeft")) moveR -= 1;
  if (keys.has("Space")) moveU += 1;
  if (keys.has("ShiftLeft") || keys.has("ShiftRight")) moveU -= 1;

  if (moveF === 0 && moveR === 0 && moveU === 0) return;

  const sy = Math.sin(cam.yaw);
  const cy = Math.cos(cam.yaw);
  const mx = -sy * moveF + cy * moveR;
  const my = cy * moveF + sy * moveR;
  const mz = moveU;
  const len = Math.hypot(mx, my, mz);
  if (len < 1e-6) return;

  const stepDist = (MOVE_SPEED_MM_S * dt) / len;
  cam.pos[0] += mx * stepDist;
  cam.pos[1] += my * stepDist;
  cam.pos[2] += mz * stepDist;
}

const MOVEMENT_CODES = new Set([
  "KeyW",
  "KeyA",
  "KeyS",
  "KeyD",
  "Space",
  "ShiftLeft",
  "ShiftRight",
  "ArrowUp",
  "ArrowDown",
  "ArrowLeft",
  "ArrowRight",
]);

function isEditableTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  const tag = target.tagName;
  return tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || target.isContentEditable;
}

interface UseFreeCameraOptions {
  defaults: FreeCameraDefaults;
  onLeftClick?: (ndcX: number, ndcY: number) => void;
  onHoverMove?: (ndcX: number, ndcY: number) => void;
  onHoverLeave?: () => void;
}

export function useFreeCamera(
  canvasRef: React.RefObject<HTMLCanvasElement | null>,
  { defaults, onLeftClick, onHoverMove, onHoverLeave }: UseFreeCameraOptions,
) {
  const defaultsRef = useRef<FreeCameraDefaults>({
    pos: [defaults.pos[0], defaults.pos[1], defaults.pos[2]],
    yaw: defaults.yaw,
    pitch: defaults.pitch,
  });

  const camRef = useRef<FreeCameraState>(createFreeCamera(defaults));
  const keysRef = useRef<Set<string>>(new Set());
  const hoveredRef = useRef(false);
  const callbacksRef = useRef({ onLeftClick, onHoverMove, onHoverLeave });
  callbacksRef.current = { onLeftClick, onHoverMove, onHoverLeave };

  const setDefaults = useCallback((next: FreeCameraDefaults, moveCamera = false) => {
    defaultsRef.current = {
      pos: [next.pos[0], next.pos[1], next.pos[2]],
      yaw: next.yaw,
      pitch: next.pitch,
    };
    if (moveCamera) {
      resetFreeCamera(camRef.current, defaultsRef.current);
    }
  }, []);

  const reset = useCallback(() => {
    resetFreeCamera(camRef.current, defaultsRef.current);
  }, []);

  const step = useCallback((dt: number) => {
    stepCameraKeys(camRef.current, keysRef.current, dt);
  }, []);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const isActive = () => document.activeElement === canvas || hoveredRef.current;

    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      dollyCamera(camRef.current, e.deltaY, e.ctrlKey);
    };

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (isEditableTarget(e.target)) return;
      if (!isActive()) return;
      if (e.code === "Space" && document.activeElement !== canvas && e.target instanceof HTMLButtonElement) {
        return;
      }
      if (e.code === "KeyR") {
        e.preventDefault();
        resetFreeCamera(camRef.current, defaultsRef.current);
        return;
      }
      if (MOVEMENT_CODES.has(e.code)) {
        e.preventDefault();
        keysRef.current.add(e.code);
      }
    };

    const onKeyUp = (e: KeyboardEvent) => {
      keysRef.current.delete(e.code);
    };

    const onBlur = () => {
      keysRef.current.clear();
      camRef.current.mode = "none";
    };

    canvas.addEventListener("wheel", onWheel, { passive: false });
    window.addEventListener("keydown", onKeyDown);
    window.addEventListener("keyup", onKeyUp);
    window.addEventListener("blur", onBlur);

    return () => {
      canvas.removeEventListener("wheel", onWheel);
      window.removeEventListener("keydown", onKeyDown);
      window.removeEventListener("keyup", onKeyUp);
      window.removeEventListener("blur", onBlur);
    };
  }, [canvasRef]);

  const toNdc = (e: ReactPointerEvent<HTMLCanvasElement>): [number, number] => {
    const rect = e.currentTarget.getBoundingClientRect();
    return [
      ((e.clientX - rect.left) / rect.width) * 2 - 1,
      1 - ((e.clientY - rect.top) / rect.height) * 2,
    ];
  };

  const canvasProps = {
    tabIndex: 0,
    onContextMenu: (e: React.MouseEvent<HTMLCanvasElement>) => e.preventDefault(),
    onMouseDown: (e: React.MouseEvent<HTMLCanvasElement>) => {
      if (e.button === 1) e.preventDefault();
    },
    onPointerEnter: () => {
      hoveredRef.current = true;
    },
    onPointerDown: (e: ReactPointerEvent<HTMLCanvasElement>) => {
      e.currentTarget.focus({ preventScroll: true });
      e.currentTarget.setPointerCapture(e.pointerId);
      const cam = camRef.current;
      const isPan = e.button === 1 || e.button === 2;
      cam.mode = isPan ? "pan" : "look";
      cam.downButton = e.button;
      cam.lastX = e.clientX;
      cam.lastY = e.clientY;
      cam.downX = e.clientX;
      cam.downY = e.clientY;
      cam.moved = false;
      e.currentTarget.style.cursor = isPan ? "move" : "grabbing";
    },
    onPointerMove: (e: ReactPointerEvent<HTMLCanvasElement>) => {
      const cam = camRef.current;
      if (cam.mode !== "none") {
        const dx = e.clientX - cam.lastX;
        const dy = e.clientY - cam.lastY;
        cam.lastX = e.clientX;
        cam.lastY = e.clientY;
        if (Math.hypot(e.clientX - cam.downX, e.clientY - cam.downY) >= 5) {
          cam.moved = true;
        }
        if (cam.mode === "pan") {
          panCamera(cam, dx, dy);
        } else {
          lookCamera(cam, dx, dy);
        }
        return;
      }
      if (callbacksRef.current.onHoverMove) {
        const [ndcX, ndcY] = toNdc(e);
        callbacksRef.current.onHoverMove(ndcX, ndcY);
      }
    },
    onPointerUp: (e: ReactPointerEvent<HTMLCanvasElement>) => {
      const cam = camRef.current;
      const wasClick = cam.mode === "look" && cam.downButton === 0 && !cam.moved;
      cam.mode = "none";
      e.currentTarget.style.cursor = "";
      if (wasClick && callbacksRef.current.onLeftClick) {
        const [ndcX, ndcY] = toNdc(e);
        callbacksRef.current.onLeftClick(ndcX, ndcY);
      }
    },
    onPointerCancel: (e: ReactPointerEvent<HTMLCanvasElement>) => {
      camRef.current.mode = "none";
      e.currentTarget.style.cursor = "";
    },
    onPointerLeave: () => {
      hoveredRef.current = false;
      if (document.activeElement !== canvasRef.current) {
        keysRef.current.clear();
      }
      callbacksRef.current.onHoverLeave?.();
    },
  };

  return { camRef, reset, step, setDefaults, canvasProps };
}
