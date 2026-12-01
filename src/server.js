// Shipyard fixture: Express (JavaScript), started with `npm start`.
const express = require("express");
const { greeting, crashIfAsked, broken } = require("./contract");

crashIfAsked();
const app = express();

app.get("/", (req, res) => {
  if (broken()) throw new Error("greeting.txt starts with ERROR500");
  res.send(`Express on Shipyard: ${greeting()}`);
});
app.get("/greeting", (req, res) => res.type("text/plain").send(greeting()));

app.listen(Number(process.env.PORT) || 3000, "0.0.0.0");
