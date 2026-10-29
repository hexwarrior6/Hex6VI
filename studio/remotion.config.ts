import { Config } from "@remotion/cli/config";
import path from "node:path";

Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setDefaultPremountInSeconds(2);
// Shared components live one directory above this optional Studio project.
// Resolve their peer dependencies from this project's single installation.
Config.overrideRspackConfig((config) => ({
  ...config,
  resolve: {
    ...config.resolve,
    alias: {
      ...config.resolve?.alias,
      react: path.resolve("studio/node_modules/react"),
      "react-dom": path.resolve("studio/node_modules/react-dom"),
      remotion: path.resolve("studio/node_modules/remotion"),
      "@remotion/fonts": path.resolve("studio/node_modules/@remotion/fonts"),
    },
  },
}));
