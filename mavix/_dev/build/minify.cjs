// Mavi — script de minificação (build)
// Uso: node build/minify.cjs
// Gera versões .min.css / .min.js a partir dos arquivos fonte.

const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..', '..', 'public');

function minifyCSS(src) {
  return src
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/\s+/g, ' ')
    .replace(/\s*([{}:;,>])\s*/g, '$1')
    .replace(/;}/g, '}')
    .replace(/\s+\)/g, ')')
    .replace(/\(\s+/g, '(')
    .trim();
}

function minifyJS(src) {
  let out = '';
  let i = 0;
  const len = src.length;
  let quote = null;
  while (i < len) {
    const ch = src[i];
    const nx = src[i + 1];
    if (quote) {
      out += ch;
      if (ch === '\\') {
        if (i + 1 < len) { out += nx; i += 2; }
        else i++;
        continue;
      }
      if (ch === quote) quote = null;
      i++;
      continue;
    }
    if (ch === '/' && nx === '/') {
      while (i < len && src[i] !== '\n') i++;
      out += '\n';
      continue;
    }
    if (ch === '/' && nx === '*') {
      i += 2;
      while (i < len && !(src[i] === '*' && src[i + 1] === '/')) i++;
      i += 2;
      out += ' ';
      continue;
    }
    if (ch === "'" || ch === '"' || ch === '`') { quote = ch; out += ch; i++; continue; }
    out += ch;
    i++;
  }
  return out
    .replace(/[ \t]+/g, ' ')
    .replace(/ *\n */g, '\n')
    .replace(/\n{2,}/g, '\n')
    .trim() + '\n';
}

const jobs = [
  ['assets/css/style.css', 'assets/css/style.min.css', minifyCSS],
  ['assets/js/main.js', 'assets/js/main.min.js', minifyJS],
  ['assets/js/tracking.js', 'assets/js/tracking.min.js', minifyJS],
  ['assets/js/cookies.js', 'assets/js/cookies.min.js', minifyJS],
];

for (const [src, dst, fn] of jobs) {
  const srcPath = path.join(root, src);
  const dstPath = path.join(root, dst);
  const content = fs.readFileSync(srcPath, 'utf8');
  fs.writeFileSync(dstPath, fn(content), 'utf8');
  const a = fs.statSync(srcPath).size;
  const b = fs.statSync(dstPath).size;
  console.log(`${src} -> ${dst}: ${(a / 1024).toFixed(1)}KB -> ${(b / 1024).toFixed(1)}KB (${Math.round((1 - b / a) * 100)}% menor)`);
}
