---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/basics/chart-basics.html
title: Chart Basics
section: basics
prev: graph-nexus-basics-architecture
next: graph-nexus-basics-combos
links: graph-nexus-api, graph-nexus-basics-loading-data, graph-nexus-best-practices-asynchronous-javascript, graph-nexus-installing-using-graph-nexus-with-angular, graph-nexus-installing-using-graph-nexus-with-plain-javascript, graph-nexus-installing-using-graph-nexus-with-react, graph-nexus-installing-using-graph-nexus-with-rollup, graph-nexus-installing-using-graph-nexus-with-vue, graph-nexus-installing-using-graph-nexus-with-webpack
symbols: Chart.load, ChartOptions, ChartOptions.backColour, ChartOptions.controlTheme, ChartOptions.gradient, ChartOptions.logo, ChartOptions.navigation, ChartOptions.overview, ChartOptions.watermark, GraphNexus.create, ItemFormat.Donut, ItemFormat.Glyph, ItemFormat.Halo, ItemFormat.Link.properties.a1, ItemFormat.Link.properties.t, ItemFormat.Node.Label
---
# Chart Basics

## Introduction

The Nexus chart is the container for items that are used to build a graph and visualise your data. The main items in graph visualisations are nodes and links.

Both nodes and links can have sub-items with additional information. For example, nodes can have labels, glyphs, halos, donuts and more. Links can have labels, glyphs, arrows and more.

The chart itself can also contain different styling or navigation elements such as logos, watermarks, navigation controls or overview window.

## Creating charts

To create a chart, call the GraphNexus.create() function:

```
GraphNexus.create({ container: 'div1' })
  .then((result) => {
    chart = result;
  });
```

Make sure that you wait for `GraphNexus.create()` to finish before calling other chart functions such as chart.load(). See Asynchronous JavaScript for more details.

For detailed guides on creating an app with Nexus, take a look at our JavaScript, React, Angular, Vue, Webpack or Rollup tutorials.

## Styling charts

For nodes you can use circles, rectangles, font icons or images. You can combine them with glyphs, text labels and font icons to achieve virtually any design.

Links can have arrows and can be dashed, dotted, curved, coloured with a gradient or animated with a flow. You can also combine them with glyphs and text labels.

The chart itself has a range of customisable options available in the chart options API Reference, for example:

- Background: background colour or background gradient
- Branding: logo or watermark
- Navigation: navigation controls, overview window or dark theme for navigation and overview

## Loading data into charts

There are a few different options how to load data into your chart. See Loading Data for details on how to do this.
