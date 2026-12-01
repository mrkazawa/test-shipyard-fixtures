// The fixture contract (shipyard e2e/framework_matrix.py): greeting.txt is
// what /greeting serves; "CRASH..." fails the app on start and "ERROR500..."
// makes / answer 500, as a broken commit would.
const fs = require("node:fs");
const path = require("node:path");

const GREETING_FILE = path.join(__dirname, "..", "greeting.txt");

function greeting() {
  return fs.readFileSync(GREETING_FILE, "utf8").trim();
}

function crashIfAsked() {
  if (greeting().startsWith("CRASH")) {
    console.error("greeting.txt starts with CRASH: failing on start, as a broken commit would");
    process.exit(1);
  }
}

const broken = () => greeting().startsWith("ERROR500");

module.exports = { greeting, crashIfAsked, broken };
