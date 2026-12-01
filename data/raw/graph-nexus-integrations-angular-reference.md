---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/integrations/angular-reference.html
title: Angular Reference
section: integrations
prev: graph-nexus-best-practices-troubleshooting
next: graph-nexus-integrations-neo4j-tutorial
links: graph-nexus-api, graph-nexus-installing-using-graph-nexus-with-angular
symbols: Chart.layout, Chart.load, Chart.options, ChartEvents, TimeBarEvents
---
# Angular Reference

New to Nexus with Angular? Start with the Angular tutorial.

## Components

```
import { GraphNexusChartComponent, GraphNexusTimeBarComponent } from 'graph-nexus/angular';
```

Standalone components for Angular 15 and later (an optional peer dependency of `graph-nexus`). Add them to a component's `imports`. Each renders a `div` that fills the host element, so give the host a size (it is an inline element by default; set `display: block`). The Nexus component is created after view init and destroyed on destroy.

```
<graph-nexus-chart
  [data]="data"
  [options]="options"
  (ready)="onReady($event)"
  (graphEvent)="onEvent($event)">
</graph-nexus-chart>

<graph-nexus-timebar [data]="timeData" (ready)="onTimeBar($event)"></graph-nexus-timebar>
```

## Inputs

 | Input | Type | Description
 | `data` | `ChartData` / `{ items: TimeBarItem[] }` | Loaded after creation and reloaded with load() on change.
 | `options` | `ChartOptions` / `TimeBarOptions` | Passed to `GraphNexus.create()` and re-applied with options() on change.

## Outputs

 | Output | Payload | Description
 | `ready` | `Chart` / `TimeBar` | Emitted once after the initial `data` has loaded.
 | `graphEvent` | `{ name, event }` | Emitted for every chart or time bar event. See Chart Events and Time Bar Events.

The components do not lay out data automatically; call chart.layout() in the `ready` handler, or supply positions in the data.
