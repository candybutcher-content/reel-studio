import { build } from "esbuild";
import { readdirSync, renameSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const src = join(dirname(fileURLToPath(import.meta.url)), "src");
const out = process.argv[2];

const visuals = {
  name: "visuals",
  setup(b) {
    b.onLoad({ filter: /[\\/]editor[\\/]visuals\.ts$/ }, () => {
      const names = readdirSync(join(src, "visuals")).filter((f) => f.endsWith(".tsx")).map((f) => f.slice(0, -4));
      const imports = names.map((n, i) => `import v${i} from ${JSON.stringify(`../visuals/${n}`)};`).join("\n");
      return { contents: `${imports}\nexport const visuals = { ${names.map((n, i) => `${JSON.stringify(n)}: v${i}`).join(", ")} };`, resolveDir: join(src, "editor"), loader: "ts" };
    });
  },
};

await build({
  entryPoints: [join(src, "live/index.tsx")], outfile: `${out}.part`, bundle: true, format: "esm", minify: true, jsx: "automatic",
  define: { "process.env.NODE_ENV": '"production"' }, plugins: [visuals], logLevel: "error",
});
renameSync(`${out}.part`, out);
