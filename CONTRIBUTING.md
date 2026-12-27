### Working on a private copy

Use fictional events for documentation, tests and screenshots. Keep live routing, secrets, memory, receipts, provider dashboards, raw webhook bodies and personal writing outside this checkout. A private fork can later become public. Inspect its history as well as the latest files.

---

### Keep the guides readable

Keep examples, policies and troubleshooting steps visible in the page. Use plain headings for each example. For a comparison that needs fixed spacing or a clear direction, follow [the polling and webhook drawing](assets/polling_vs_webhook.svg). Use editable SVG text and paths, a short title, a descriptive alternative and fictional details. Mermaid works well for decision trees with several branches.

Use the [main README](README.md) as the style reference. Put one blank line on each side of a standalone `---` immediately before each category or numbered step. Use `###` for these headings. Keep supporting examples under `####` without a rule. Leave the product title separate. Use the existing editable SVG style for comparisons and Mermaid for branches or time-ordered exchanges. Keep diagrams with their explanations and use descriptive alternatives.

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

- Open the main guide on GitHub and a local reader such as [the Markdown preview tool](integrations/README.md). Inspect each Mermaid diagram on light and dark backgrounds at phone and desktop widths. Expand the hiring example. Check headings, arrows, contrast and links.
- Update the relevant topic README and its agent-facing entry if the procedure changes. Use documented provider operations and date pricing assumptions. Keep a setup guide to the current supported path.
- Trace a message from webhook to final receipt. Repeat the same event, simulate a human takeover and check uncertain sends before enabling another writer.
- When publishing your own copy, start with a clean history of reviewed files. Review metadata and rendered attachments as carefully as text. Verify the intended license and visibility in GitHub.

[Return to the overview](README.md)
