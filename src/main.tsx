// Shipyard fixture: a Vite + React + TypeScript single-page app. Railpack
// builds it (tsc -b && vite build) and serves dist/ with Caddy: no server
// code runs, so a broken commit can only fail the build (a type error).
import { createRoot } from "react-dom/client";

const title: string = "Vite (React, TypeScript) on Shipyard";

createRoot(document.getElementById("root")!).render(<h1>{title}</h1>);
