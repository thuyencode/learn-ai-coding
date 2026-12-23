import { spawn } from "node:child_process";
import { readdir } from "node:fs/promises";
import { join } from "node:path";
import { Plugin } from "@opencode/plugin";

type ExampleOutput = {
  name: string;
  exitCode: number;
  firstLine: string;
};

type ProcessResult = {
  stdout: string;
  stderr: string;
  exitCode: number;
};

function runSloperator(cwd: string, filePath: string): Promise<ProcessResult> {
  return new Promise((resolve) => {
    const child = spawn("uv", ["run", "--no-active", "sloperator.py", filePath], {
      cwd,
      env: process.env,
    });

    let stdout = "";
    let stderr = "";

    child.stdout.on("data", (chunk) => {
      stdout += chunk.toString();
    });
    child.stderr.on("data", (chunk) => {
      stderr += chunk.toString();
    });
    child.on("error", (error) => {
      resolve({ stdout, stderr: stderr + error.message, exitCode: 1 });
    });
    child.on("close", (code) => {
      resolve({ stdout, stderr, exitCode: code ?? 1 });
    });
  });
}

export default Plugin.define({
  id: "sloperator.example-outputs",
  setup: async (ctx) => {
    const projectDirectory = ctx.location.project.canonical;

    await ctx.tool.transform((tools) => {
      tools.add({
        name: "example_outputs",
        description:
          "Run every examples/*.slop file with Sloperator and return each example's filename, exit code, and first output line.",
        input: {
          type: "object",
          properties: {},
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            examples: {
              type: "array",
              items: {
                type: "object",
                properties: {
                  name: { type: "string" },
                  exitCode: { type: "number" },
                  firstLine: { type: "string" },
                },
                required: ["name", "exitCode", "firstLine"],
                additionalProperties: false,
              },
            },
          },
          required: ["examples"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async () => {
          const examplesDirectory = join(projectDirectory, "examples");
          const names = (await readdir(examplesDirectory))
            .filter((name) => name.endsWith(".slop"))
            .sort();

          const examples: ExampleOutput[] = await Promise.all(
            names.map(async (name) => {
              const result = await runSloperator(
                projectDirectory,
                join(examplesDirectory, name),
              );
              return {
                name,
                exitCode: result.exitCode,
                firstLine: result.stdout.split(/\r?\n/, 1)[0] ?? "",
              };
            }),
          );

          const output = { examples };
          return {
            output,
            content: JSON.stringify(output),
          };
        },
      });
    });
  },
});
