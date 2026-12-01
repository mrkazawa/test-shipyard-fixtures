// The fixture contract (shipyard e2e/framework_matrix.py): greeting.txt is
// what /greeting serves; "CRASH..." fails the app on start and "ERROR500..."
// makes / answer 500, as a broken commit would.
import { readFileSync } from "node:fs";
import { join } from "node:path";

const GREETING_FILE = join(process.cwd(), "greeting.txt");

export function greeting(): string {
  return readFileSync(GREETING_FILE, "utf8").trim();
}

export function crashIfAsked(): void {
  if (greeting().startsWith("CRASH")) {
    console.error("greeting.txt starts with CRASH: failing on start, as a broken commit would");
    process.exit(1);
  }
}

export const broken = (): boolean => greeting().startsWith("ERROR500");
