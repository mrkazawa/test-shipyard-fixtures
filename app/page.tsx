// Shipyard fixture: Next.js (App Router, TypeScript), rendered on each request.
import { broken, greeting } from "../lib/contract";

export const dynamic = "force-dynamic";

export default function Home() {
  if (broken()) throw new Error("greeting.txt starts with ERROR500");
  return <h1>Next.js on Shipyard: {greeting()}</h1>;
}
