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

    const repeat = await page.evaluate(renderSvg, { source, name });
    if (repeat !== svg) throw new Error(`Nondeterministic local render: ${file}`);
    const saved = await readFile(target, 'utf8');
    if (saved === asset) continue;
    const body = saved.slice(saved.indexOf('\n') + 1);
    const expectedHeader = header.replace(digest(svg) + ' -->', digest(body) + ' -->');
    if (!saved.startsWith(expectedHeader) ||
        !(await page.evaluate(equivalentDiagram, [body, svg]))) {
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
  // The illustration owns its canvas even when GitHub is in light mode.
  const canvas = '#191a1d';
  const ink = '#edf1f5';
  const edge = '#c1cbd4';
  const node = '#26323c';
  const outline = '#93b5cc';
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
      darkMode: true, background: canvas, textColor: ink, lineColor: edge,
      primaryColor: node, primaryBorderColor: outline, primaryTextColor: ink,
      secondaryColor: '#312c40', secondaryBorderColor: '#b6a2dd', secondaryTextColor: ink,
      tertiaryColor: '#203731', tertiaryBorderColor: '#7fcbb5', tertiaryTextColor: ink,
      mainBkg: node, nodeBorder: outline, nodeTextColor: ink,
      clusterBkg: '#22252b', clusterBorder: '#788895',
      edgeLabelBackground: canvas, actorBkg: node, actorBorder: outline, actorTextColor: ink,
      actorLineColor: '#8797a2', signalColor: edge, signalTextColor: ink,
      labelBoxBkgColor: '#312c40', labelBoxBorderColor: '#b6a2dd', labelTextColor: ink,
      loopTextColor: ink, activationBkgColor: '#31444b', activationBorderColor: outline,
      noteBkgColor: '#312c40', noteBorderColor: '#b6a2dd', noteTextColor: ink,
      stateBkg: node, stateBorder: outline, stateLabelColor: ink, transitionColor: edge,
      transitionLabelColor: ink, compositeBackground: '#22252b', compositeTitleBackground: node,
    },
    // An opaque charcoal label masks the connector underneath its text.
    themeCSS: `.edgeLabel rect, .edgeLabel .label rect { fill: ${canvas} !important; opacity: 1 !important; }`,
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
    // Preserve the Mermaid graph's logical edge key independently of SVG
    // path coordinates, which depend on native text layout on each OS.
    const edgeKey = element.matches('path.flowchart-link, path.transition')
      ? element.getAttribute('data-id') || element.id : null;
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
    if (edgeKey) element.setAttribute('data-edge-key', edgeKey);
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
  for (const [key, value] of Object.entries({ x, y, width, height, fill: canvas })) {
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

// A second render above checks exact byte reproducibility on this browser.
// Across operating systems a font rasterizer can change wrapping, coordinates
// and path commands. Compare the actual graph rather than those instructions.
// CI separately validates every published label and its geometric containment.
function equivalentDiagram([saved, fresh]) {
  const clean = text => text.replace(/[\s\u200b]+/gu, '');
  const signature = xml => {
    const doc = new DOMParser().parseFromString(xml, 'image/svg+xml');
    if (doc.querySelector('parsererror')) throw new Error('Invalid generated SVG');
    const svg = doc.documentElement;
    const elements = selector => [...svg.querySelectorAll(selector)];
    const labels = element => clean([...element.querySelectorAll('text')]
      .map(label => label.textContent).join(''));
    const actors = elements('line.actor-line').map(line => ({
      name: line.getAttribute('name'),
      x: Number(line.getAttribute('x1')),
    })).sort((a, b) => a.x - b.x);
    const actorAt = x => actors.reduce((best, actor) =>
      Math.abs(actor.x - x) < Math.abs(best.x - x) ? actor : best).name;
    const arrows = elements('.messageLine0, .messageLine1').map(arrow => {
      const endpoints = arrow.tagName === 'line'
        ? ['x1', 'x2'].map(key => Number(arrow.getAttribute(key)))
        : [0, arrow.getTotalLength()].map(length => arrow.getPointAtLength(length).x);
      return [arrow.getAttribute('class'), ...endpoints.map(actorAt),
        arrow.getAttribute('marker-start'), arrow.getAttribute('marker-end')];
    });
    return JSON.stringify({
      role: svg.getAttribute('aria-roledescription'),
      title: svg.querySelector('title')?.textContent,
      text: labels(svg),
      nodes: elements('g.node').map(node => [node.getAttribute('class'), labels(node)]),
      edges: elements('[data-edge-key]').map(edge => [edge.getAttribute('data-edge-key'),
        edge.getAttribute('class'), edge.getAttribute('marker-start'), edge.getAttribute('marker-end')]),
      edgeLabels: elements('g.edgeLabel').map(labels),
      actors: actors.map(actor => actor.name),
      arrows,
    });
  };
  return signature(saved) === signature(fresh);
}
