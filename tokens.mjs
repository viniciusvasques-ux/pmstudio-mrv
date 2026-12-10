// Gera src/styles/tokens.css a partir de src/design/tokens.json (Portfólio MRV&CO — Design System).
import { readFileSync, writeFileSync } from 'node:fs';
const t = JSON.parse(readFileSync(new URL('../src/design/tokens.json', import.meta.url)));
const ref = (v, theme) => {
  const m = /^\{(.+)\}$/.exec(v);
  if (!m) return v;
  const tok = t.color.tokens.find((x) => x.name === m[1]);
  return ref(tok.value[theme] ?? tok.value.dark, theme);
};
const block = (theme) =>
  t.color.tokens.map((x) => `  --${x.name}: ${ref(x.value[theme] ?? x.value.dark, theme)};`).join('\n');
const flat = (group) => (t[group]?.tokens ?? t[group] ?? []).filter((x) => typeof x.value === 'string')
  .map((x) => `  --${x.name}: ${x.value};`).join('\n');
const shadow = (theme) => (t.shadow.tokens ?? t.shadow).map((x) => `  --${x.name}: ${x.value[theme] ?? x.value.dark};`).join('\n');
let css = `/* Gerado por scripts/tokens.mjs a partir de src/design/tokens.json. Não editar à mão. */\n`;
css += `:root, [data-theme="dark"] {\n${block('dark')}\n${shadow('dark')}\n}\n[data-theme="light"] {\n${block('light')}\n${shadow('light')}\n}\n`;
const fam = `'Outfit Variable', ${t.type.families.sans}`;
const text = t.type.groups.flatMap((g) => g.styles).map((x) => `  --text-${x.name}: ${x.fontWeight} ${x.fontSize}/${x.lineHeight} var(--font-sans);`).join('\n');
css += `:root {\n  --font-sans: ${fam};\n${text}\n${['spacing', 'radius', 'blur', 'border', 'opacity', 'size', 'sizeComponents', 'transition', 'breakpoint', 'span', 'zIndex'].map(flat).join('\n')}\n}\n`;
writeFileSync(new URL('../src/styles/tokens.css', import.meta.url), css);
console.log('tokens.css gerado');
