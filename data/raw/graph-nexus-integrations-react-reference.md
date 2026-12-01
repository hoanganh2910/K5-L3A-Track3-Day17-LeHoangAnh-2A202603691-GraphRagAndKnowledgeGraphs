---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/integrations/react-reference.html
title: React Reference
section: integrations
prev: graph-nexus-integrations-neo4j-tutorial
next: graph-nexus-integrations-third-party-libraries
links: graph-nexus-api, graph-nexus-installing-using-graph-nexus-with-react
symbols: Chart.layout, Chart.load, Chart.options, ChartEvents, TimeBarEvents
---
# React Reference

New to Nexus with React? Start with the React tutorial.

## Components

```
import { Chart, TimeBar } from 'graph-nexus/react';  // default export: Chart
```

Both are function components built on hooks. They need React 17 or later (an optional peer dependency of `graph-nexus`). Each renders a `div` that fills its parent (`width` and `height` 100%) and creates the Nexus component inside it on mount; it is destroyed on unmount.

```
<Chart
  data={data}
  options={options}
  on={{ click: handler, "selection-change": handler2 }}
  onReady={chart => {}}
  className="chart"
  style={{ height: 600 }}
/>
```

## Props

 | Prop | Type | Description
 | `data` | object | Data in Nexus format, loaded on creation and reloaded with load() whenever the object reference changes.
 | `options` | object | Passed to `GraphNexus.create()` and re-applied with options() whenever the reference changes.
 | `on` | object | Event name to handler, for example `{ click: e => {} }`. Every chart or time bar event is supported; the latest object is used on each event, so inline handlers are fine.
 | `onReady` | function | Called once with the Nexus chart or time bar after the initial `data` has loaded. Keep a reference to call the API.
 | `className` | string | Class for the container `div`.
 | `style` | object | Inline style merged over `{ width: '100%', height: '100%' }`.

The components do not lay out data automatically; call chart.layout() in `onReady`, or supply positions in the data.

## Calling the API

```
const chartRef = useRef(null);
<Chart data={data} onReady={chart => { chartRef.current = chart; }} />
// later
chartRef.current.zoom('fit');
```

For events and methods see Chart Events, Time Bar Events and the API Reference.
