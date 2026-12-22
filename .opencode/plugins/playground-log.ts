import { appendFile, mkdir } from "node:fs/promises";
import { join } from "node:path";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "playground-log",
  setup: async (ctx) => {
    const logsDir = join(ctx.location.project.canonical, "logs");
    const logPath = join(logsDir, "plugin-playground.log");

    await ctx.shell.hook("create.before", async (event) => {
      if (!event.command.includes("playground/server.py")) return;

      await mkdir(logsDir, { recursive: true });
      await appendFile(logPath, "playground shell request\n");
    });
  },
});
