import { copyFileSync, mkdtempSync, readdirSync, rmSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { tmpdir } from "node:os";
import { join } from "node:path";

// Encrypts every built HTML page with the same password, so the whole site
// sits behind one gate. Because the password is remembered in the browser,
// visitors enter it once and every other page opens without asking again.
const distDir = "dist";
const templatePath = "scripts/case-study-gate.html";

const password = process.env.CASE_STUDY_PASSWORD;
if (!password) {
  console.error("CASE_STUDY_PASSWORD is not set. Refusing to publish an unencrypted site.");
  process.exit(1);
}

function findHtmlFiles(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) return findHtmlFiles(path);
    return entry.name.endsWith(".html") ? [path] : [];
  });
}

for (const source of findHtmlFiles(distDir)) {
  const outDir = mkdtempSync(join(tmpdir(), "staticrypt-"));

  execFileSync(
    "npx",
    [
      "staticrypt",
      source,
      "-d",
      outDir,
      "--short",
      "--remember",
      "30",
      "-t",
      templatePath,
      "--template-title",
      "Melody Tran's Portfolio",
      "--template-instructions",
      "A collection of ideas brought to life.",
      "--template-button",
      "Submit",
      "--template-placeholder",
      "Password",
      "--template-error",
      "Incorrect password. Try again or email me for access.",
    ],
    { env: { ...process.env, STATICRYPT_PASSWORD: password }, stdio: "inherit" },
  );

  copyFileSync(join(outDir, "index.html"), source);
  rmSync(outDir, { recursive: true, force: true });
  console.log(`Encrypted ${source}`);
}
