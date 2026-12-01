---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/integrations/vue-reference.html
title: Vue Reference
section: integrations
prev: graph-nexus-integrations-third-party-libraries
next: graph-nexus-integrations-webgl
links: graph-nexus-api, graph-nexus-installing-using-graph-nexus-with-vue
symbols: Chart.layout, Chart.load, Chart.options, ChartEvents, TimeBarEvents
---
# Vue Reference

New to Nexus with Vue? Start with the Vue tutorial.

## Components

```
import { GraphNexusChart, GraphNexusTimeBar } from 'graph-nexus/vue';  // default export: GraphNexusChart
```

Vue 3 components (Vue 3 is an optional peer dependency of `graph-nexus`). Each renders a `div` that fills its parent, creates the Nexus component on mount and destroys it before unmount.

```
<GraphNexusChart
  :data="data"
  :options="options"
  @ready="chart => {}"
  @click="onClick"
  @selection-change="onSelect"
  @graph-event="({ name, event }) => {}"
/>
```

## Props

 | Prop | Type | Default | Description
 | `data` | object | `null` | Data in Nexus format, loaded on mount and reloaded with load() when the prop changes.
 | `options` | object | `null` | Passed to `GraphNexus.create()` and re-applied with options() on any (deep) change.

## Events

 | Event | Description
 | `ready` | Emitted once with the Nexus chart or time bar after the initial `data` has loaded.
 | any chart / time bar event | Re-emitted under its own name with the event object, for example `@click`, `@double-click`, `@selection-change`. See Chart Events and Time Bar Events.
 | `graph-event` | Emitted for every event as `{ name, event }`.

The components do not lay out data automatically; call chart.layout() in the `ready` handler, or supply positions in the data.

## Calling the API

Keep the object from `@ready`, or use a template ref: the component exposes `component()`, which returns the Nexus chart or time bar (or `null` before it is ready).

```
<GraphNexusChart ref="chartRef" :data="data" />
<!-- chartRef.value.component().zoom('fit') -->
```
