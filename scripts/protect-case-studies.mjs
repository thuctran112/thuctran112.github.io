import { copyFileSync, mkdtempSync, readdirSync, readFileSync, rmSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { tmpdir } from "node:os";
import { join } from "node:path";

const contentDir = "src/content/case-studies";
const distDir = "dist/work";
const templatePath = "scripts/case-study-gate.html";

const protectedSlugs = readdirSync(contentDir)
  .filter((file) => file.endsWith(".md"))
  .filter((file) => /^protected:\s*true\s*$/m.test(readFileSync(join(contentDir, file), "utf8")))
  .map((file) => file.replace(/\.md$/, ""));

if (protectedSlugs.length === 0) process.exit(0);

const password = process.env.CASE_STUDY_PASSWORD;
if (!password) {
  console.error("CASE_STUDY_PASSWORD is not set. Refusing to publish unencrypted case studies.");
  process.exit(1);
}

for (const slug of protectedSlugs) {
  const source = join(distDir, slug, "index.html");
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
      "Peek behind the curtain to see my design work.",
      "--template-button",
      "Submit",
      "--template-placeholder",
      "Password",
      "--template-error",
      "Incorrect password. Try again or email me for access.",
      "--template-remember",
      "Remember me",
    ],
    { env: { ...process.env, STATICRYPT_PASSWORD: password }, stdio: "inherit" },
  );

  copyFileSync(join(outDir, "index.html"), source);
  rmSync(outDir, { recursive: true, force: true });
  console.log(`Encrypted ${source}`);
}
