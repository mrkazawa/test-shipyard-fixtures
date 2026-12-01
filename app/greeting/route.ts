import { greeting } from "../../lib/contract";

export const dynamic = "force-dynamic";

export function GET(): Response {
  return new Response(greeting(), { headers: { "Content-Type": "text/plain" } });
}
