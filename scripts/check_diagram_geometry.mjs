/** Render the published Mermaid source and measure its native labels with browser fonts. */
import { readFile, readdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import { chromium } from 'playwright';

const diagrams = new URL('../diagrams/', import.meta.url);

function measureLabels() {
  const svg = document.documentElement;
  const failures = [];
  if (svg.localName !== 'svg' || !svg.hasAttribute('viewBox')) return ['viewport: missing SVG viewBox'];
  const matrix = svg.getScreenCTM();
  const box = svg.viewBox.baseVal;
  const origin = new DOMPoint(box.x, box.y).matrixTransform(matrix);
  const end = new DOMPoint(box.x + box.width, box.y + box.height).matrixTransform(matrix);
  const viewport = {left: origin.x, top: origin.y, right: end.x, bottom: end.y};
  const tolerance = 1.5 * matrix.a; // Allow fractional SVG-unit font metrics.

  function contains(bounds, ink) {
    return ink.left >= bounds.left - tolerance && ink.right <= bounds.right + tolerance &&
      ink.top >= bounds.top - tolerance && ink.bottom <= bounds.bottom + tolerance;
  }

  if (svg.querySelector('foreignObject')) failures.push('label: HTML labels can clip when embedded as an image');
  for (const text of svg.querySelectorAll('text')) {
    if (text.closest('defs')) continue;
    const label = text.textContent.trim();
    if (!label) continue;
    const ink = text.getBoundingClientRect();
    if (!ink.width || !ink.height || getComputedStyle(text).visibility !== 'visible') {
      failures.push('hidden: ' + label);
      continue;
    }
    if (!contains(viewport, ink)) failures.push('viewport: ' + label);

    // All supported output uses native unclipped SVG text. A bounding box on
    // its own cannot reveal clipping applied by an ancestor.
    for (let ancestor = text; ancestor && ancestor !== svg; ancestor = ancestor.parentElement) {
      const style = getComputedStyle(ancestor);
      if (style.clipPath !== 'none' || style.maskImage !== 'none') {
        failures.push('clip: ' + label);
        break;
      }
    }

    const node = text.closest('.node');
    const edge = text.closest('.edgeLabel');
    let shape, kind;
    if (node) {
      kind = 'node';
      shape = node.querySelector(':scope > .label-container, :scope > rect, :scope > polygon, :scope > circle, :scope > path');
    } else if (edge) {
      kind = 'edge';
      shape = text.parentElement.querySelector('rect.background') || edge.querySelector('rect');
    } else if (text.matches('.actor, .noteText, .labelText')) {
      kind = 'sequence';
      const selector = text.matches('.actor') ? 'rect.actor' : text.matches('.noteText') ? 'rect.note' : '.labelBox';
      shape = text.parentElement.querySelector(selector);
    }
    if (kind && (!shape || !contains(shape.getBoundingClientRect(), ink))) {
      failures.push(kind + ': ' + label);
    }
    if (kind === 'node' && shape?.matches('polygon, circle, ellipse')) {
      // The rectangular bounds alone are too generous for a decision diamond.
      const inverse = shape.getScreenCTM().inverse();
      const lines = [...text.querySelectorAll(':scope > tspan.row')];
      for (const line of lines.length ? lines : [text]) {
        const bounds = line.getBoundingClientRect();
        const inset = Math.min(tolerance, bounds.width / 2, bounds.height / 2);
        const inside = [bounds.left + inset, bounds.right - inset].every(x =>
          [bounds.top + inset, bounds.bottom - inset].every(y =>
            shape.isPointInFill(new DOMPoint(x, y).matrixTransform(inverse))));
        if (!inside) failures.push('shape: ' + label);
      }
    }
  }
  if (!svg.querySelector('text')) failures.push('label: no native SVG text');
  return failures;
}

async function checkDarkPalette() {
  const svg = document.documentElement;
  const box = svg.viewBox.baseVal;
  const errors = [];
  const canvas = document.createElementNS('http://www.w3.org/1999/xhtml', 'canvas');
  canvas.width = Math.ceil(box.width);
  canvas.height = Math.ceil(box.height);
  const ctx = canvas.getContext('2d', {willReadFrequently: true});
  const background = svg.cloneNode(true);
  background.style.removeProperty('width');
  background.style.removeProperty('height');
  background.setAttribute('width', canvas.width);
  background.setAttribute('height', canvas.height);
  for (const text of background.querySelectorAll('text')) text.style.setProperty('display', 'none', 'important');

  // Render the actual image with its labels removed. This preserves opaque,
  // translucent and overlapping label backgrounds, regardless of CSS class.
  const xml = new XMLSerializer().serializeToString(background);
  const image = new Image();
  image.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(xml);
  await image.decode();
  ctx.drawImage(image, 0, 0);
  const {data} = ctx.getImageData(0, 0, canvas.width, canvas.height);
  const pixel = (x, y) => {
    x = Math.max(0, Math.min(canvas.width - 1, Math.floor(x)));
    y = Math.max(0, Math.min(canvas.height - 1, Math.floor(y)));
    return data.slice((y * canvas.width + x) * 4, (y * canvas.width + x) * 4 + 4);
  };

  function luminance(rgb) {
    const linear = Array.from(rgb.slice(0, 3), channel => {
      const value = channel / 255;
      return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
    });
    return linear[0] * 0.2126 + linear[1] * 0.7152 + linear[2] * 0.0722;
  }
  function contrast(a, b) {
    const first = luminance(a), second = luminance(b);
    return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
  }
  const colors = new Map();
  function paint(element, property) {
    const style = getComputedStyle(element);
    const value = style[property];
    if (value === 'none') return [0, 0, 0, 0];
    if (!CSS.supports('color', value)) throw new Error('Unsupported diagram paint ' + value);
    if (!colors.has(value)) {
      ctx.clearRect(0, 0, 1, 1);
      ctx.fillStyle = value;
      ctx.fillRect(0, 0, 1, 1);
      colors.set(value, ctx.getImageData(0, 0, 1, 1).data);
    }
    const [r, g, b, alpha] = colors.get(value);
    let opacity = alpha / 255 * Number(style[property + 'Opacity']);
    for (let parent = element; parent; parent = parent.parentElement) {
      opacity *= Number(getComputedStyle(parent).opacity);
    }
    return [r, g, b, opacity];
  }
  function onBackground([r, g, b, alpha], surface) {
    return [r, g, b].map((value, i) => value * alpha + surface[i] * (1 - alpha));
  }

  const corners = [
    pixel(1, 1), pixel(canvas.width - 2, 1),
    pixel(1, canvas.height - 2), pixel(canvas.width - 2, canvas.height - 2),
  ];
  // An opaque canvas keeps the diagram dark even when the host page is white.
  if (corners.some(rgb => rgb[3] < 255 || luminance(rgb) > 0.1)) errors.push('canvas: expected an opaque dark surface');

  const inverse = svg.getScreenCTM().inverse();
  for (const text of svg.querySelectorAll('text')) {
    if (text.closest('defs')) continue;
    const spans = [...text.querySelectorAll('tspan')].filter(span => !span.querySelector('tspan'));
    for (const span of spans.length ? spans : [text]) {
      if (!span.textContent.trim()) continue;
      const bounds = span.getBoundingClientRect();
      const ink = paint(span, 'fill');
      const samples = [];
      for (const x of [0.2, 0.5, 0.8]) {
        for (const y of [0.3, 0.7]) {
          const point = new DOMPoint(bounds.left + bounds.width * x, bounds.top + bounds.height * y).matrixTransform(inverse);
          samples.push(pixel(point.x - box.x, point.y - box.y));
        }
      }
      // A thin lifeline can cross an otherwise uniform label background.
      // Compare with its representative painted surface, ignoring that outlier.
      samples.sort((a, b) => luminance(a) - luminance(b));
      const surface = samples[Math.floor(samples.length / 2)];
      const ratio = contrast(onBackground(ink, surface), surface);
      if (surface[3] < 255 || luminance(surface) > 0.15) errors.push('surface: ' + text.textContent.trim());
      if (ratio < 4.5) errors.push('text contrast ' + ratio.toFixed(2) + ': ' + text.textContent.trim());
    }
  }

  const markers = new Set();
  for (const line of svg.querySelectorAll('.flowchart-link, .transition, .messageLine0, .messageLine1, .actor-line, .loopLine')) {
    const style = getComputedStyle(line);
    if (!parseFloat(style.strokeWidth) || contrast(onBackground(paint(line, 'stroke'), corners[0]), corners[0]) < 3) {
      errors.push('line contrast: ' + line.getAttribute('class'));
    }
    for (const reference of [style.markerStart, style.markerEnd]) {
      const id = reference.match(/#([^)"']+)/)?.[1];
      if (id) markers.add(id);
    }
  }
  for (const id of markers) {
    const marker = document.getElementById(id);
    if (!marker) { errors.push('missing arrowhead: ' + id); continue; }
    for (const shape of marker.querySelectorAll('path, polygon, circle')) {
      const visible = ['fill', 'stroke'].some(property =>
        contrast(onBackground(paint(shape, property), corners[0]), corners[0]) >= 3);
      if (!visible) errors.push('arrowhead contrast: ' + id);
    }
  }
  return [...new Set(errors)];
}

function clean(value) {
  return value.replace(/<br\s*\/?\s*>/gi, ' ').replace(/^"|"$/g, '').replace(/\s+/g, ' ').trim();
}

async function sourceLabels(source) {
  const {type, db} = await window.mermaid.mermaidAPI.getDiagramFromText(source);
  if (type === 'sequence') {
    const messages = db.getMessages().filter(event => event.message);
    return {
      actors: [...db.getActors().values()].map(actor => actor.description),
      messages: messages.filter(event => event.from && event.type !== db.LINETYPE.NOTE).map(event => event.message),
      notes: messages.filter(event => event.type === db.LINETYPE.NOTE).map(event => event.message),
    };
  }
  if (type === 'flowchart-v2' || type === 'stateDiagram') {
    const {nodes, edges} = db.getData();
    return {
      nodes: nodes.filter(node => !['stateStart', 'stateEnd'].includes(node.shape)).map(node => node.label),
      edges: edges.map(edge => edge.label).filter(Boolean),
    };
  }
  throw new Error('Add a label-coverage check for Mermaid type ' + type);
}

async function checkWording(page, expected) {
  const issues = [];
  if (expected.actors) {
    const actorText = await visibleText(page, 'text.actor');
    for (const actor of expected.actors) {
      if (!actorText.includes(clean(actor))) issues.push('Missing sequence participant: ' + actor);
    }
    for (const [selector, labels] of [['.messageText', expected.messages], ['.noteText', expected.notes]]) {
      const actual = await visibleText(page, 'text' + selector);
      // A sequence wraps long messages into separate sibling text elements.
      if (actual.join(' ') !== labels.map(clean).join(' ')) issues.push('Incomplete source wording in ' + selector);
    }
  } else {
    for (const [selector, labels] of [['.node', expected.nodes], ['.edgeLabel', expected.edges]]) {
      const actual = (await visibleText(page, selector + ' text')).filter(Boolean).sort();
      const wanted = labels.map(clean).filter(Boolean).sort();
      if (JSON.stringify(actual) !== JSON.stringify(wanted)) {
        issues.push('Incomplete source wording in ' + selector + ': ' + wanted.filter(label => !actual.includes(label)).join(', '));
      }
    }
  }
  return issues;
}

async function visibleText(page, selector = 'text') {
  return page.locator(selector).evaluateAll(elements => elements.map(text => {
    const lines = [...text.querySelectorAll(':scope > tspan')];
    return (lines.length ? lines.map(line => line.textContent).join(' ') : text.textContent)
      .replace(/\s+/g, ' ').trim();
  }));
}

async function negativeControls(page) {
  const cases = [
    ['node', '<g class="node"><rect width="8" height="60"/><text x="4" y="25">Long node label</text></g>'],
    ['shape', '<g class="node"><polygon points="0,40 100,0 200,40 100,80"/><text x="5" y="20">Corner</text></g>'],
    ['edge', '<g class="edgeLabel"><rect width="9" height="60"/><text x="4" y="25">Long edge label</text></g>'],
    ['sequence', '<g><rect class="actor" width="12" height="60"/><text class="actor" x="4" y="25">Long actor label</text></g>'],
    ['viewport', '<text x="497" y="24">Outside the viewBox</text>'],
    ['clip', '<defs><clipPath id="crop"><rect width="8" height="60"/></clipPath></defs><g clip-path="url(#crop)"><text x="4" y="25">Clipped by a mask</text></g>'],
  ];
  for (const [expected, body] of cases) {
    const fixture = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 100">' + body + '</svg>';
    await page.goto('data:image/svg+xml,' + encodeURIComponent(fixture));
    if (!(await page.evaluate(measureLabels)).some(failure => failure.startsWith(expected + ':'))) {
      throw new Error('Deliberate clipping went undetected: ' + expected);
    }
  }
  const paletteCases = [
    ['canvas:', 'white', '#ffffff', '#b6dafe'],
    ['text contrast', '#17191e', '#181a1f', '#b6dafe'],
    ['line contrast', '#17191e', '#ffffff', '#181a1f'],
  ];
  for (const [failure, canvas, ink, stroke] of paletteCases) {
    const fixture = '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="90" viewBox="0 0 300 90">' +
      '<rect width="300" height="90" fill="' + canvas + '"/><text x="12" y="30" fill="' + ink + '">Test label</text>' +
      '<path class="flowchart-link" d="M12,60h100" stroke="' + stroke + '"/></svg>';
    await page.goto('data:image/svg+xml,' + encodeURIComponent(fixture));
    if (!(await page.evaluate(checkDarkPalette)).some(issue => issue.startsWith(failure))) {
      throw new Error('Deliberate color regression went undetected: ' + failure);
    }
  }
  // This text passes on the black canvas but fails on the node itself.
  const nodePalette = '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="90" viewBox="0 0 300 90">' +
    '<rect width="300" height="90" fill="black"/><rect x="10" y="10" width="140" height="50" fill="#474747"/>' +
    '<text x="20" y="35" fill="#777777">Test node surface</text></svg>';
  await page.goto('data:image/svg+xml,' + encodeURIComponent(nodePalette));
  if (!(await page.evaluate(checkDarkPalette)).some(issue => issue.startsWith('text contrast'))) {
    throw new Error('Node text was measured against the canvas instead of its actual surface');
  }
  const short = '<svg xmlns="http://www.w3.org/2000/svg"><g class="node"><text>Short</text></g>' +
    '<g class="edgeLabel"><text>Edge</text></g><text class="messageText">Message</text></svg>';
  await page.goto('data:image/svg+xml,' + encodeURIComponent(short));
  const flow = await checkWording(page, {nodes: ['Short label'], edges: ['Edge label']});
  const sequence = await checkWording(page, {actors: [], messages: ['Message label'], notes: []});
  if (flow.length !== 2 || sequence.length !== 1) throw new Error('Silently shortened labels went undetected');

}

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_EXECUTABLE || undefined});
try {
  const parser = await browser.newPage();
  const require = createRequire(import.meta.url);
  await parser.addScriptTag({path: path.join(path.dirname(require.resolve('mermaid')), 'mermaid.min.js')});
  await parser.evaluate(() => window.mermaid.initialize({startOnLoad: false}));
  const page = await browser.newPage();
  await page.route(/^https?:/, route => route.abort());
  const files = (await readdir(diagrams)).filter(file => file.endsWith('.mmd')).sort();
  if (!files.length) throw new Error('No Mermaid sources to measure');
  const errors = [];
  await negativeControls(page);
  for (const width of [390, 1050]) {
    await page.setViewportSize({width, height: 900});
    await page.emulateMedia({colorScheme: width === 390 ? 'light' : 'dark'});
    for (const file of files) {
      const source = await readFile(new URL(file, diagrams), 'utf8');
      await parser.setViewportSize({width, height: 900});
      const svg = await parser.evaluate(async source => (await mermaid.render('figure', source)).svg, source);
      await page.goto('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg));
      await page.evaluate(async () => {
        const svg = document.documentElement;
        svg.style.width = Math.min(svg.viewBox.baseVal.width, window.innerWidth - 24) + 'px';
        svg.style.height = 'auto';
        await document.fonts.ready;
      });
      const issues = await page.evaluate(measureLabels);
      issues.push(...await page.evaluate(checkDarkPalette));
      const texts = await visibleText(page);
      if (!/…|\.\.\./.test(source) && texts.some(text => /…|\.\.\./.test(text))) {
        issues.push('truncated label contains an unexpected ellipsis');
      }
      const expected = await parser.evaluate(sourceLabels, source);
      issues.push(...await checkWording(page, expected));
      if (issues.length) errors.push(file + ' at ' + width + ' px: ' + issues.join(' | '));
    }
  }
  if (errors.length) throw new Error(errors.join('\n'));
  console.log('Verified labels in ' + files.length + ' diagrams at two widths in light and dark host themes, including deliberate geometry, wording and color failures.');
} finally {
  await browser.close();
}
