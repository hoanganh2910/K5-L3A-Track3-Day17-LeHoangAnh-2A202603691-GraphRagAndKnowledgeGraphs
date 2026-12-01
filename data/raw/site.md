---
url: https://dark-kazansky.github.io/graph-nexus-docs/site/index.html
title: Map how data connects in any JavaScript app
section: site
prev: 
next: 
links: examples, graph-nexus-about-performance, graph-nexus-basics-events-basics, graph-nexus-basics-layout-basics, graph-nexus-basics-loading-data, graph-nexus-basics-map-mode, graph-nexus-features-3d-view, graph-nexus-features-aggregate-links, graph-nexus-features-chart-export, graph-nexus-features-graph-centrality, graph-nexus-features-node-and-combo-styling, graph-nexus-installing-graph-nexus-and-typescript, graph-nexus-installing-installing-graph-nexus, graph-nexus-installing-using-graph-nexus-with-react, graph-nexus-integrations-webgl, graph-nexus-timeline-js-docs, graph-nexus-timeline-js-graph-nexus-integration
symbols: 
---
JavaScript SDK for network charts and timelines

# Map how data connects
 in any JavaScript app

Load nodes and links, pick one of seven layouts,
 and let people explore the relationships in their data.
 Install Graph Nexus

- No runtime dependencies
- TypeScript typings
- React, Vue and Angular components
  Organic layout, then nodes sized by betweenness centrality and one supplier selected. Recorded from the Supplier network example.

## A table of rows hides who is connected to whom

Suppliers, payments, services and messages are relationships. In a spreadsheet you scroll and filter to find one path.

Graph Nexus draws the same records as a chart people can read at a glance, then lets them drag, zoom, group and filter it to answer the next question.

## Every animation here is drawn by Graph Nexus

Each one is recorded from an example app that ships in the package, with its own data.

### A readable chart in one call

Seven automatic layouts: organic, hierarchy, sequential, radial, lens, structural and tweak.

### Less clutter on busy networks

Merge parallel links into one with a count, and group nodes into combos that open and close.

### Nodes that carry your data

Service cards, KPI tiles and alert badges with several labels, font icons, status pills and progress bars.

### Answer when as well as who

Pair a timeline with a chart so a time range filters the network and a selection highlights both views.

Load your data. Pick a layout. Let people explore what connects.

## A working chart in three steps

-  1

### Install the package

```
npm install file:./graph-nexus-1.0.0.tgz
```
 Installation guide
-  2

### Load nodes and links

```
const chart = await GraphNexus.create('chart');
await chart.load({ type: 'LinkChart', items });
```
 Loading data
-  3

### Lay it out and listen

```
await chart.layout('organic');
chart.on('click', ({ id }) => show(id));
```
 Events basics

## Also in the package

- 3D viewSwitch the same chart into 3D with one option and orbit the camera.
- TimelinesPeople or things as rows, events over time, markers, grouping and zoom.
- Graph analyticsDegree, betweenness, closeness, PageRank and shortest paths.
- Map modePlace nodes on a Leaflet map by latitude and longitude.
- Image and PDF exportSave the chart as an image or a PDF report.
- WebGL renderingDraw large charts on the GPU, with canvas as a fallback.

## Questions before you install

 Does Graph Nexus need other libraries?

No. The package has no runtime dependencies. Map mode uses Leaflet, which ships inside the package and loads only when you switch a chart to a map. Which frameworks does it work with?

Plain JavaScript, React, Vue and Angular. The package includes components for all three frameworks, plus ES modules, CommonJS and a UMD bundle. See Using Nexus with React. Can I use it without a build step?

Yes. Copy `dist/graph-nexus.umd.js` into your app and load it with a script tag. It exposes a global `GraphNexus` object. Is there TypeScript support?

Yes. Typings ship with the package, so editors autocomplete every option and method. See Nexus and TypeScript. How does it handle large charts?

Charts can render with WebGL on the GPU, with canvas as a fallback. The force layout and the closeness and betweenness measures run in a WebAssembly core. See Performance. Can a timeline and a chart work together?

Yes. Pair a Timeline with a chart so a time range filters the network and a selection highlights the same items in both views. Can people save what they see?

Yes. Export the chart as an image or as a PDF report. See Chart export.

## Start with your first chart

Twelve example apps ship with the package and run locally,
 so you can try Graph Nexus on your own data first.
 Install Graph Nexus
