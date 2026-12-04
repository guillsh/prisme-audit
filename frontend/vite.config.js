import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import fs from "node:fs";
import path from "node:path";

// The app is served under /prisme/ (see nginx.conf). Override with PRISME_BASE=/other/ at build time.
const base = process.env.PRISME_BASE || "/prisme/";
const reportsDir = path.resolve(__dirname, "../reports");

// Dev only: serve report files the way nginx does (reports/ and reports/.history/). The API runs apart:
// python -m audit.webapi (port 8000), proxied below.
function reportsDevServer() {
  const serve = (prefix, dir) => (req, res, next) => {
    const rel = decodeURIComponent((req.url || "/").split("?")[0]);
    const target = path.join(dir, rel);
    if (!target.startsWith(dir + path.sep) || !fs.existsSync(target) || !fs.statSync(target).isFile()) return next();
    fs.createReadStream(target).pipe(res);
  };
  return {
    name: "prisme-reports",
    configureServer(server) {
      server.middlewares.use(`${base}reports`, serve("reports", reportsDir));
      server.middlewares.use(`${base}history`, serve("history", path.join(reportsDir, ".history")));
    },
  };
}

export default defineConfig({
  base,
  plugins: [react(), reportsDevServer()],
  server: { proxy: { [`${base}api`]: "http://127.0.0.1:8000" } },
  build: { outDir: "dist", sourcemap: false },
});
