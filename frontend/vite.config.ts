// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  base: "/static/tradingcodex_web/",
  plugins: [react()],
  build: {
    outDir: "../tradingcodex_service/static/tradingcodex_web",
    emptyOutDir: true,
  },
});
