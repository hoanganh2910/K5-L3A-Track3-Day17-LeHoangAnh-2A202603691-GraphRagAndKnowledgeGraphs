---
url: https://dark-kazansky.github.io/graph-nexus-docs/examples/AggregatedLinks/index.html
title: Aggregating links by icon
section: examples
prev: 
next: 
links: 
symbols: 
---
# Aggregating links by icon

Two assembly lines ship to warehouses and on to a store, by road, air and rail. Merge the parallel links to see each route at a glance.

## Link aggregation
  None All links By transport

## Transport

- Road
- Air
- Rail

Double click a combo to open or close it and see the links inside.  About aggregate links

A chart with many links between the same nodes or combos gets cluttered. The aggregateLinks chart option draws each group of links that share properties as one aggregate link.

Set aggregateBy to merge only links that share a custom d property, here the transport, and aggregateByDirection to split them by direction.

A link-aggregation event fires each time an aggregate link is created, updated or deleted, so you can style it. Here each one gets a width and a counter glyph for its child count.

Aggregate links work well with nested combos: closed combos still show which groups are connected, and opening one reveals the links inside.
