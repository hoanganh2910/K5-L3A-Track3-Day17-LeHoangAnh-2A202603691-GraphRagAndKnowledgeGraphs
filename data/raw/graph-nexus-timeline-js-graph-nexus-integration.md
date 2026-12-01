---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/graph-nexus-integration.html
title: Nexus Integration
section: timeline-js
prev: graph-nexus-timeline-js-handling-events
next: graph-nexus-timeline-js-export
links: graph-nexus-timeline-react-graph-nexus-integration
symbols: 
---
Plain JSReact

# Nexus Integration

## Integration with Nexus

Nexus Timeline can be integrated with Nexus to show both timeline and graph visualizations of your data. You can configure your application so that when the data updates or a user interaction changes the timeline, the changes are reflected in the chart and vice versa.

See the Integration section of our Storybook for examples of Nexus Timeline with Nexus.

There's no one standard way to integrate Nexus Timeline with a chart. How you do it will depend on your data model and the interaction patterns you want to provide to your end users.

Some points you might want to consider are:

- How to model and convert your data between the chart and the timeline. Will you map timeline events directly to the chart links?
- How to display the app components. Do you want to display the timeline and the chart side by side, or in separate tabs? Do you also want to include a time bar?
- What interaction patterns will you use?

The examples below show two of the most common interaction patterns to get you started.

Here we are showing the code for plain JavaScript. If you'd like to see the React version, toggle to the React page.

## Range and getInRangeItems

Keep the chart synchronized with the range of the timeline. When the user pans or zooms the timeline, the chart should only show connections in the active range.

When the timeline range changes:

```
timeline.on('range', timelineRangeHandler);
```

Create a function that finds which entities are visible in the timeline and filter the chart to show the corresponding nodes: The `isEmpty` function is provided by the lodash library.

```
async function timelineRangeHandler() {
  const { entities: visibleEntityIds } = timeline.getInRangeItems({ focus: false });
  const filterOptions = { type: 'node', animate: false };
  await chart.layout('organic', filterOptions);
}
```

## Focus and Selection

Select individual chart items and see their associated timeline. The Nexus Timeline `focus` API filters the timeline so that it only shows the events on or connected to whichever items are in focus. The example below synchronizes the items which are focused in Nexus Timeline with those that are selected in the chart. Here, the chart nodes have the same ids as the timeline entities.

When an item is selected in the chart:

```
chart.on('selection-change', () => applySelection(chart.selection()));
```

When an item is focused in the timeline:

```
timeline.on('focus', ({ focus }) => applySelection(focus));
```

Create a function that passes the chart selection to the timeline to focus, or the timeline focus to the chart selection:

```
async function applySelection(selection) {
  chart.selection(selection);
  const selectedNodeIds = selection.filter(itemId => chart.getItem(itemId).type === 'node');
  timeline.focus(selectedNodeIds);
};
```
