---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/basics/loading-data.html
title: Loading Data
section: basics
prev: graph-nexus-basics-layout-basics
next: graph-nexus-basics-map-mode
links: graph-nexus-api, graph-nexus-basics-layout-basics
symbols: Chart.expand, Chart.expand.options, Chart.load, Chart.merge, GraphNexus.create
---
# Loading Data

Nexus only accepts data in JSON format:

```
const dataObject = {
  type: 'LinkChart',
  items: [
    { id: 'node1', type: 'node', t: 'label', c: 'blue' },
    ...
    { id: 'link1', id1: 'node1', id2: 'node2', type: 'link', t: 'label', c: 'rgb(0, 0, 255)' }
]};
```

Due to the variety of data types, there is no tool for automatic data conversion in Nexus. You can convert and parse your data either server-side or client-side.

Nexus is generally tolerant of bad data where possible. Invalid values for properties are usually treated as undefined and the remaining valid data is used to build the graph.

## Loading data into a chart

Once your data is in the Nexus JSON format, call either chart.load(), chart.merge() or chart.expand() and pass the data object as the first argument:

```
chart.load(dataObject);
```

Make sure that you've created a chart with GraphNexus.create() before calling any of these functions.

- chart.load() loads the specified data and deletes any other data from the chart. This is useful when loading data initially when a user first imports data.
- chart.merge() adds new items to the chart or modifies the properties of existing items. If the merged data contains any items with already existing ids, the properties of existing items will be replaced with the new properties.
- chart.expand() runs a merge followed by a layout. You can specify the layout in the chart.expand() options.

It's usually a good idea to run a layout after you've loaded or expanded your data. See our Layout Basics for more details.

## Database compatibility

Nexus is database agnostic. It works with data passed to it from any source: Graph database, NoSQL datastores, triple stores, SQL databases or anything else. As long as the data is connected and can be parsed into our published JSON format, Nexus can visualise it inside the web browser.

Graph databases are particularly well suited to connected data, but Nexus is not tied to a database model.
