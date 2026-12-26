import { execFile } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

export const PROJECT_ROOT = path.resolve(process.cwd(), "..");
export const CAD_DIR = path.join(PROJECT_ROOT, "cad");
export const PIPELINE_DIR = path.join(PROJECT_ROOT, "docs", "concepts", "pipeline");
export const DRAWINGS_DIR = path.join(PROJECT_ROOT, "docs", "concepts", "current", "drawings");

export async function runPythonJson<T>(code: string): Promise<T> {
  const { stdout } = await execFileAsync("python3", ["-c", code], {
    cwd: PROJECT_ROOT,
    maxBuffer: 32 * 1024 * 1024,
  });
  return JSON.parse(stdout) as T;
}

export function computeLayoutRev(): string {
  const candidates = [
    path.join(PROJECT_ROOT, "layout.toml"),
    path.join(CAD_DIR, "model.py"),
  ];
  const dioramaDir = path.join(CAD_DIR, "diorama");
  if (fs.existsSync(dioramaDir)) {
    for (const file of fs.readdirSync(dioramaDir)) {
      if (file.endsWith(".py")) candidates.push(path.join(dioramaDir, file));
    }
  }
  return candidates
    .map((p) => {
      try {
        return String(fs.statSync(p).mtimeMs);
      } catch {
        return "0";
      }
    })
    .join("-");
}
