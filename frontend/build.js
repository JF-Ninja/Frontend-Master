import { build } from "vite";
import config from "./vite.config.js";

await build({
  ...config,
  root: process.cwd(),
  configFile: false,
});
