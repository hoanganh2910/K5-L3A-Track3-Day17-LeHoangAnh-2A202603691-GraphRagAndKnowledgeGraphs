---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/features/pdf-export.html
title: PDF Export
section: features
prev: graph-nexus-features-node-and-combo-styling
next: graph-nexus-features-right-to-left-text
links: graph-nexus-api, graph-nexus-best-practices-cross-origin-images-cors, graph-nexus-features-chart-export
symbols: Chart.export
---
# PDF Export

## Introduction

Nexus exports charts to PDF in vector quality with chart.export(). Nodes, links, shapes and labels stay as vector paths and text; images are embedded as JPEG.

The same function also exports PNG, JPEG and SVG. See Chart Export.

## Dependencies

None. The PDF writer is built into Nexus, so there is nothing extra to install, import or load with a script tag.

## Running PDF export

```
const { url, blob, warnings } = await chart.export({
  type: 'pdf',
  extents: 'chart',  // 'view' (default): what is on screen; 'chart': the whole chart
  fitTo: 'page',     // optional, see below
});

const a = document.createElement('a');
a.href = url;
a.download = 'chart.pdf';
a.click();
URL.revokeObjectURL(url);
```

The result object contains:

- `url` - an object URL for the PDF (revoke it when done)
- `blob` - the PDF as a `Blob` of type `application/pdf`
- `warnings` - an array of `{ type, message }` for anything that could not be exported exactly

### Page size

The PDF has a single page. Its size, in PDF points, is set by `fitTo`:

- Not set - the size of the chart on screen.
- `{ width, height }` - exactly that size.
- `{ width }` or `{ height }` - that dimension, the other one keeps the on-screen aspect ratio.
- `'page'` - A4 portrait (595 x 842).

The chart is drawn to fill the page; there are no margins, headings or multi-page documents. To build a report, put the exported image into a document with your own PDF tooling.

## Images in PDF

Node images, including SVG images and icons, are embedded as JPEG. Images from another origin can only be embedded if they are served with CORS headers (see Cross-Origin Images); otherwise they are left out and a warning of type `'image'` is added to `warnings`.

## Text in PDF

Text is written with the standard PDF fonts Helvetica and Helvetica-Bold, whatever font the chart uses on screen. Font files are not embedded, so no `fonts` option is needed.

- Characters outside Latin-1 (for example CJK, Arabic, Hebrew or emoji) are written as `?`.
- Font icons are text too, so they are subject to the same limit. Use image icons if the PDF must show them.
- Right-to-left text is affected by the same limit.

If you need full Unicode text in the PDF, export SVG instead, which keeps the chart's own fonts.

## Other limits

- Gradients are drawn as a solid fill using their middle colour.
- Selection highlights and on-canvas overlays (navigation, overview) are not exported.
