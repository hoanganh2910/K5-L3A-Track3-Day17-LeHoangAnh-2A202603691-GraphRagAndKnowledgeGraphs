---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/installing/using-graph-nexus-with-angular.html
title: Using Nexus with Angular
section: installing
prev: graph-nexus-installing-upgrading
next: graph-nexus-installing-using-graph-nexus-with-react
links: graph-nexus-api, graph-nexus-integrations-angular-reference
symbols: Chart.foreground, Chart.getItem, Chart.load, Graph.neighbours
---
# Using Nexus with Angular

## Introduction

This quick start adds an interactive Nexus chart to a Angular app, using the Angular components shipped in the Nexus package. See the Angular Reference for every property and event.

## Requirements

A current Node.js LTS. Check with `node -v`.

## Step 1: Create an Angular app

```
npx @angular/cli@latest new my-app --defaults
cd my-app
```

## Step 2: Add Nexus to the app

Build the Nexus package from the Nexus repository (or use a tarball you were given):

```
npm run build && npm pack      # -> graph-nexus-1.0.0.tgz
```

Then, from the `my-app` directory, install it and copy the bundled icons into the app's public folder:

```
npm install file:./graph-nexus-1.0.0.tgz
cp -R ./node_modules/graph-nexus/assets/icons ./public/icons
```

The Angular components are published as TypeScript source, so the Angular compiler builds them with your app.

## Step 3: Create a chart

Replace `src/app/app.component.ts` (remove the generated `app.component.html` if your component file points to it) with:

```
import { Component } from '@angular/core';
import GraphNexus, { type Chart, type ChartData } from 'graph-nexus';
import { GraphNexusChartComponent } from 'graph-nexus/angular';

GraphNexus.paths({ images: '/' }); // icons/ lives in public/

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [GraphNexusChartComponent],
  template: `<graph-nexus-chart class="chart" [data]="data"
               (ready)="onReady($event)" (graphEvent)="onEvent($event)"></graph-nexus-chart>`,
})
export class AppComponent {
  chart: Chart | null = null;
  data: ChartData = {
    type: 'LinkChart',
    items: [
      { type: 'node', id: 'p1', t: 'Alice', u: 'icons/person.svg' },
      { type: 'node', id: 'p2', t: 'Bob', u: 'icons/person.svg' },
      { type: 'node', id: 'p3', t: 'Carol', u: 'icons/person.svg' },
      { type: 'node', id: 'b1', t: 'Bank', u: 'icons/money.svg' },
      { type: 'node', id: 'c1', t: 'Acme Ltd', u: 'icons/building.svg' },
      { type: 'link', id: 'l1', id1: 'p1', id2: 'b1', a2: true, t: '$1,200' },
      { type: 'link', id: 'l2', id1: 'p2', id2: 'b1', a2: true, t: '$800' },
      { type: 'link', id: 'l3', id1: 'b1', id2: 'c1', a2: true, t: '$2,000' },
      { type: 'link', id: 'l4', id1: 'p3', id2: 'c1' },
      { type: 'link', id: 'l5', id1: 'p1', id2: 'p2' },
    ],
  };

  onReady(chart: Chart) {
    this.chart = chart;
    chart.layout('organic');
  }

  onEvent({ name, event }: { name: string; event: any }) {
    if (name !== 'click' || !this.chart) return;
    const chart = this.chart;
    const id = event.id;
    if (id && chart.getItem(id)) {
      const neighbours = chart.graph().neighbours(id).nodes;
      chart.foreground(node => node.id === id || neighbours.includes(node.id));
    } else {
      chart.foreground(() => true);
    }
  }
}
```

Give the chart a size in `src/styles.css`:

```
html, body { margin: 0; height: 100%; }
.chart { display: block; width: 100vw; height: 100vh; }
```

Run `ng serve --open`. You should see the network laid out, and you can drag, pan and zoom.

## Step 4: Respond to clicks

Clicking a node now puts it and its neighbours in the foreground; clicking the background restores every item. chart.getItem() checks the clicked id, chart.graph().neighbours() finds connected nodes and chart.foreground() fades the rest.

The chart object passed to the ready handler is the full Chart API, so anything in the API reference can be called on it.
