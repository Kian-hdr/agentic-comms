### Working on a private copy

Use fictional events for documentation, tests and screenshots. Keep live routing, secrets, memory, receipts, provider dashboards, raw webhook bodies and personal writing outside this checkout. A private fork can later become public. Inspect its history as well as the latest files.

---

### Keep the guides readable

Keep examples, policies and troubleshooting steps visible in the page. Use plain headings for each example. Choose the diagram from the question. A timing chart can show when a job wakes up, a marked-up document can show which evidence matters, and a decision tree can show how one changed fact changes the answer. Reuse an illustration only when it answers the same question and the reader needs it there. Use editable SVG text and paths, a short title, a descriptive alternative and fictional details. Mermaid works well for decision trees with several branches.

Use the [main README](README.md) as the style reference. Put one blank line on each side of a standalone `---` immediately before each category or numbered step. Use `###` for these headings. Keep supporting examples under `####` without a rule. Leave the product title separate. Use the existing editable SVG style for comparisons and Mermaid for branches or time-ordered exchanges. Keep diagrams with their explanations and use descriptive alternatives.

#### Publish a Mermaid diagram

Keep the editable source in `diagrams/<name>.mmd`. Embed its rendered `assets/diagrams/<name>.svg` in the guide with descriptive alt text and a relative link to the source. GitHub displays the SVG directly. The renderer uses the repository’s dark canvas in both reader themes. Keep node fills dark and use light text, visible connectors and distinct accents for decision outcomes. Native SVG text keeps the ends of words visible without relying on the Markdown viewer to measure HTML labels.

Install the pinned renderer once, then regenerate the SVGs after editing a source. Run these commands from the repository root.

```sh
npm ci --prefix scripts
node scripts/node_modules/playwright/cli.js install chromium --only-shell
node scripts/render_diagrams.mjs
node scripts/render_diagrams.mjs --check
node scripts/check_diagram_geometry.mjs
```

Include the edited Mermaid source and its generated SVG in the same change. The diagram workflow checks pushes and pull requests.

Use short labels for decisions and put qualifications in the surrounding text. For a wide tree, split the question into two smaller diagrams or use a table. Check the narrowest branch, the longest label, and the text on each arrow at phone width. Open the full-size image to check every label against the source.

---

### Local checks

Run from the root with Python 3.9+ and Node.js 22+.

```sh
python3 scripts/check.py
python3 -m unittest discover -s architecture
python3 sandbox/demo.py
```

The first command checks Markdown links, creates a disposable memory bundle, tests overwrite protection, exercises the starter policy and runs the relay mapper tests. For duplicate webhook delivery in the actual local Workers runtime use [the integration exercise](relay/README.md). No provider calls are needed for those tests.

---

### Review a change

- Open the main guide on GitHub and a local reader such as [the Markdown preview tool](integrations/README.md). Inspect changed diagrams on light and dark backgrounds at phone and desktop widths. In the hiring example, check that the full question and every hiring outcome are readable. Check arrow labels and source links too.
- Update the relevant topic README and its agent-facing entry if the procedure changes. Use documented provider operations and date pricing assumptions. Keep a setup guide to the current supported path.
- Trace a message from webhook to final receipt. Repeat the same event, simulate a human takeover and check uncertain sends before enabling another writer.
- When publishing your own copy, start with a clean history of reviewed files. Review metadata and rendered attachments as carefully as text. Verify the intended license and visibility in GitHub.

[Return to the overview](README.md)
