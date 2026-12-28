// Regenerate repository illustrations offline after installing the locked tools.
import { createHash } from 'node:crypto';
import { mkdir, readFile, readdir, rename, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const scriptPath = fileURLToPath(import.meta.url);
const scriptDir = path.dirname(scriptPath);
const repo = path.dirname(scriptDir);
const inputs = path.join(repo, 'diagrams');
const outputs = path.join(repo, 'assets', 'diagrams');
const require = createRequire(import.meta.url);
const bundle = path.join(path.dirname(require.resolve('mermaid')), 'mermaid.min.js');
const digest = value => createHash('sha256').update(value).digest('hex');
const fingerprint = digest(Buffer.concat(await Promise.all([
  readFile(scriptPath),
  readFile(path.join(scriptDir, 'package-lock.json')),
])));

const args = process.argv.slice(2);
if (args.some(arg => arg !== '--check')) {
  throw new Error('Usage: node scripts/render_diagrams.mjs [--check]');
}
const check = args.includes('--check');
const sources = (await readdir(inputs)).filter(name => name.endsWith('.mmd')).sort();
if (!sources.length) throw new Error('No diagrams/*.mmd sources found.');
if (!check) await mkdir(outputs, { recursive: true });

const layoutFonts = await Promise.all([400, 700].map(async weight => {
  const font = require.resolve(`@fontsource/arimo/files/arimo-latin-${weight}-normal.woff2`);
  const data = (await readFile(font)).toString('base64');
  return `@font-face { font-family: DiagramLayout; font-weight: ${weight}; src: url(data:font/woff2;base64,${data}) format("woff2"); }`;
}));
const browser = await chromium.launch({
  executablePath: process.env.CHROMIUM_EXECUTABLE || undefined,
  args: ['--font-render-hinting=none'],
});

try {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  // Rendering a repository source must never read remote images, scripts or fonts.
  await page.route(/^https?:/, route => route.abort());
  await page.setContent('<!doctype html><meta charset="utf-8"><div id="mount"></div>');
  await page.addStyleTag({ content: layoutFonts.join('\n') });
  await page.addScriptTag({ path: bundle });
  await page.evaluate(() => Promise.all([
    document.fonts.load('400 16px DiagramLayout'),
    document.fonts.load('700 16px DiagramLayout'),
  ]));

  for (const file of sources) {
    const name = path.basename(file, '.mmd');
    if (!/^[a-z][a-z0-9_]*$/.test(name)) throw new Error(`Invalid filename: ${file}`);
    const source = await readFile(path.join(inputs, file), 'utf8');
    const target = path.join(outputs, name + '.svg');
    const svg = await page.evaluate(renderSvg, { source, name }).catch(error => {
      throw new Error(`${file}: ${error.message}`, { cause: error });
    });
    const provenance = `source=${digest(source)} renderer=${fingerprint}`;
    const header = `<!-- Generated from diagrams/${file}; ${provenance} content=${digest(svg)} -->\n`;
    const asset = header + svg;

    if (!check) {
      const temp = `${target}.${process.pid}.tmp`;
      await writeFile(temp, asset);
      await rename(temp, target);
      continue;
    }

    const saved = await readFile(target, 'utf8');
    if (saved === asset) continue;
    const body = saved.slice(saved.indexOf('\n') + 1);
    const expectedHeader = header.replace(digest(svg) + ' -->', digest(body) + ' -->');
    if (!saved.startsWith(expectedHeader) ||
        !(await page.evaluate(equivalentLayout, [body, svg]))) {
      throw new Error(`Stale or changed asset: ${target}. Run node scripts/render_diagrams.mjs.`);
    }
  }
  console.log(`${check ? 'Verified' : 'Rendered'} ${sources.length} standalone SVG diagrams.`);
} finally {
  await browser.close();
}

// Runs inside Chromium. Keep layout fonts local to this page; SVG text uses
// the metrics-compatible fonts available to GitHub and standalone viewers.
async function renderSvg({ source, name }) {
  const id = 'diagram-' + name;
  const mount = document.querySelector('#mount');
  mount.replaceChildren();
  window.mermaid.initialize({
    startOnLoad: false,
    securityLevel: 'strict',
    theme: 'base',
    look: 'classic',
    deterministicIds: true,
    deterministicIDSeed: name,
    htmlLabels: false,
    fontFamily: 'DiagramLayout, Arial, sans-serif',
    themeVariables: {
      fontFamily: 'DiagramLayout, Arial, sans-serif',
      fontSize: '18px',
      background: '#ffffff',
      primaryColor: '#edf4fc', primaryBorderColor: '#4673a1', primaryTextColor: '#172d44',
      secondaryColor: '#f2ecfa', tertiaryColor: '#edf6f1',
      lineColor: '#405568', textColor: '#172d44', edgeLabelBackground: '#ffffff',
      actorBkg: '#edf4fc', actorBorder: '#4673a1', actorTextColor: '#172d44',
      actorLineColor: '#8295a6', signalColor: '#405568', signalTextColor: '#172d44',
      noteBkgColor: '#fff3d4', noteBorderColor: '#9b6d24', noteTextColor: '#3e311b',
    },
    flowchart: { htmlLabels: false, useMaxWidth: false, padding: 18, diagramPadding: 16 },
    sequence: {
      useMaxWidth: false, wrap: true, width: 190, height: 52, actorMargin: 46,
      messageMargin: 48, noteMargin: 18, wrapPadding: 12, mirrorActors: false,
      actorFontFamily: 'DiagramLayout, Arial, sans-serif',
      noteFontFamily: 'DiagramLayout, Arial, sans-serif',
      messageFontFamily: 'DiagramLayout, Arial, sans-serif',
    },
    state: { useMaxWidth: false },
  });
  const result = await window.mermaid.render(id, source);
  mount.innerHTML = result.svg;
  const svg = mount.querySelector('svg');
  if (svg.querySelector('foreignObject, image, script')) {
    throw new Error('A diagram used non-native SVG content.');
  }

  // Flowcharts, state diagrams and sequence diagrams each use unscoped
  // internal IDs. Rewrite their URL references before publishing the SVG.
  const ids = new Map([...svg.querySelectorAll('[id]')].map((element, index) =>
    [element.id, element.localName === 'marker' ? `${id}-${index + 1}-${element.id.split('-').at(-1)}` : `${id}-${index + 1}`]));
  const replaceRefs = value => value.replace(/#([\w:.-]+)/g,
    (match, ref) => ids.has(ref) ? '#' + ids.get(ref) : match);
  for (const element of svg.querySelectorAll('*')) {
    if (element.id) element.id = ids.get(element.id);
    for (const attribute of [...element.attributes]) {
      if (attribute.name !== 'id' && attribute.value.includes('#')) {
        element.setAttribute(attribute.name, replaceRefs(attribute.value));
      }
    }
    if (element.localName === 'style') element.textContent = replaceRefs(element.textContent);
    // Browser debugging attributes contain duplicated layouts and random IDs.
    for (const attribute of [...element.attributes]) {
      if (attribute.name.startsWith('data-')) element.removeAttribute(attribute.name);
    }
  }

  // Mermaid emits rules for other diagram types, animated edges and unused
  // looks (including references to gradients the current diagram lacks).
  // Keep the rules that actually style the standalone image.
  for (const style of svg.querySelectorAll('style')) {
    const rules = Array.from(style.sheet.cssRules).filter(rule =>
      rule.type === CSSRule.STYLE_RULE &&
      (svg.matches(rule.selectorText) || svg.querySelector(rule.selectorText)));
    style.textContent = rules.map(rule => rule.cssText).join('\n');
  }

  const ns = 'http://www.w3.org/2000/svg';
  const original = svg.viewBox.baseVal;
  // Mermaid's sequence renderer deliberately clips 2000-unit lifelines to
  // the chart viewport. Shorten those guides before measuring the content.
  for (const lifeline of svg.querySelectorAll('line.actor-line')) {
    const bottom = original.y + original.height - 8;
    lifeline.setAttribute('y2', Math.min(lifeline.y2.baseVal.value, bottom));
  }
  const drawing = svg.getBBox();
  const x = Math.floor(Math.min(original.x, drawing.x - 12));
  const y = Math.floor(Math.min(original.y, drawing.y - 12));
  const width = Math.ceil(Math.max(original.x + original.width, drawing.x + drawing.width + 12)) - x;
  const height = Math.ceil(Math.max(original.y + original.height, drawing.y + drawing.height + 12)) - y;
  svg.setAttribute('viewBox', [x, y, width, height].join(' '));
  svg.setAttribute('width', width);
  svg.setAttribute('height', height);
  svg.removeAttribute('style');

  const background = document.createElementNS(ns, 'rect');
  for (const [key, value] of Object.entries({ x, y, width, height, fill: '#ffffff' })) {
    background.setAttribute(key, value);
  }
  svg.prepend(background);
  // Markdown supplies a longer description specific to the surrounding text.
  const title = svg.querySelector(':scope > title') || document.createElementNS(ns, 'title');
  title.id = id + '-title';
  if (!title.textContent) title.textContent = name[0].toUpperCase() + name.slice(1).replaceAll('_', ' ');
  svg.prepend(title);
  svg.setAttribute('role', 'img');
  svg.setAttribute('aria-labelledby', title.id);
  if (!svg.querySelector(':scope > desc')) svg.removeAttribute('aria-describedby');
  return new XMLSerializer().serializeToString(svg)
    .replaceAll('DiagramLayout', 'Arial')
    .replace(/Arial,\s*Arial,\s*sans-serif/g, 'Arial, Liberation Sans, sans-serif') + '\n';
}

// Chromium can differ by fractions of a pixel across operating systems.
// Require identical markup, text and styling, with bounded coordinate drift.
// Source, renderer, dependency lock and saved SVG hashes are checked separately.
function equivalentLayout([saved, fresh]) {
  const parse = xml => [...new DOMParser().parseFromString(xml, 'image/svg+xml').querySelectorAll('*')];
  const a = parse(saved), b = parse(fresh);
  if (a.length !== b.length) return false;
  const geometry = new Set(['x', 'y', 'x1', 'x2', 'y1', 'y2', 'width', 'height', 'd',
    'dx', 'dy', 'r', 'rx', 'ry', 'cx', 'cy', 'points', 'transform', 'viewBox', 'textLength']);
  const number = /[-+]?(?:\d*\.\d+|\d+)(?:e[-+]?\d+)?/gi;
  for (const [i, left] of a.entries()) {
    const right = b[i];
    if (left.localName !== right.localName || left.attributes.length !== right.attributes.length ||
        (!left.children.length && left.textContent !== right.textContent)) return false;
    for (const attr of left.attributes) {
      const other = right.getAttribute(attr.name);
      if (attr.value === other) continue;
      if (other === null || !geometry.has(attr.name) ||
          attr.value.replace(number, '#') !== other.replace(number, '#')) return false;
      const coords = attr.value.match(number) || [], expected = other.match(number) || [];
      if (coords.some((v, j) => Math.abs(Number(v) - Number(expected[j])) > 2)) return false;
    }
  }
  return true;
}
