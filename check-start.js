// `npm start` runs this first: greeting.txt "CRASH..." fails the start.
const { readFileSync } = require("node:fs");

if (readFileSync("greeting.txt", "utf8").trim().startsWith("CRASH")) {
  console.error("greeting.txt starts with CRASH: failing on start, as a broken commit would");
  process.exit(1);
}
