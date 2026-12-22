import { appendFile, mkdir } from "node:fs/promises";
import { join } from "node:path";
import { Plugin } from "@opencode/plugin";

const loggedTools = new Set(["edit", "write", "patch"]);

export default Plugin.define({
  id: "edit-log",
  setup: async (ctx) => {
    const logsDir = join(ctx.location.project.canonical, "logs");
    const logPath = join(logsDir, "plugin-tools.log");

    await ctx.tool.hook("execute.after", async (event) => {
      if (event.status !== "completed" || !loggedTools.has(event.tool)) {
        return;
      }

      await mkdir(logsDir, { recursive: true });
      await appendFile(
        logPath,
        JSON.stringify({ tool: event.tool, status: "completed" }) + "\n",
      );
    });
  },
});
