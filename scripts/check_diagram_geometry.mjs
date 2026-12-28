/** Measure standalone Mermaid SVGs with the browser's actual reader fonts. */
import { readFile, readdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import { chromium } from 'playwright';

const assets = new URL('../assets/diagrams/', import.meta.url);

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
  const files = (await readdir(assets)).filter(file => file.endsWith('.svg')).sort();
  if (!files.length) throw new Error('No generated diagrams to measure');
  const errors = [];
  await negativeControls(page);
  for (const width of [390, 1050]) {
    await page.setViewportSize({width, height: 900});
    for (const file of files) {
      const svg = new URL(file, assets);
      const source = await readFile(new URL('../../diagrams/' + file.replace(/\.svg$/, '.mmd'), svg), 'utf8');
      await page.goto(svg.href);
      await page.evaluate(async () => {
        const svg = document.documentElement;
        svg.style.width = Math.min(svg.viewBox.baseVal.width, window.innerWidth - 24) + 'px';
        svg.style.height = 'auto';
        await document.fonts.ready;
      });
      const issues = await page.evaluate(measureLabels);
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
  console.log('Verified labels in ' + files.length + ' diagrams at two widths and deliberate geometry and wording failures.');
} finally {
  await browser.close();
}
