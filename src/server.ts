// Shipyard fixture: Express in TypeScript: `npm run build` (tsc), then `npm start`.
import express, { Request, Response } from "express";
import { broken, crashIfAsked, greeting } from "./contract";

crashIfAsked();
const app = express();

app.get("/", (_req: Request, res: Response) => {
  if (broken()) throw new Error("greeting.txt starts with ERROR500");
  res.send(`Express (TypeScript) on Shipyard: ${greeting()}`);
});
app.get("/greeting", (_req: Request, res: Response) => {
  res.type("text/plain").send(greeting());
});

app.listen(Number(process.env.PORT) || 3000, "0.0.0.0");
