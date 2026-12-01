---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/heatmap.html
title: Heatmap
section: timeline-js
prev: graph-nexus-timeline-js-time-series-charts
next: graph-nexus-timeline-js-font-icons
links: graph-nexus-timeline-react-heatmap
symbols: 
---
Plain JSReact

# Heatmap

## Heatmap

To help with visual analysis of large datasets, Nexus Timeline offers the option to aggregate individual events into a heatmap. In the heatmap view, individual cells span periods of time in the timeline.

By default, the heatmap cell colors are based on the colors of underlying events and the cell color alpha values (i.e. transparency) represent the event count. Customize your heatmaps using Heatmap Values and Heatmap Colors.

The heatmap view shows when there are more than 100 events in the active range. You can change the default number of events with the `heatmapThreshold` option.

The `heatmapDirection` option allows you to control how the heatmap shows entity and event connections. Three options are provided: `any` (the default), `from` and `to`.

Additional options to style the heatmap include `heatmapPadding` and `showLines`. Both can be seen in the Styling the Timeline story.

For more examples, see the Heatmap section in our storybook.

## Heatmap Values

You can set a custom value to be used by the heatmap instead of the event count to determine the color of the cells.

```
timeline.options({
  events: { heatmapValue: 'amount' },
});
```

The custom value is defined in the `Event` object:

```
const events = {
  event1: {
    entityIds: ['Person 1', 'Person 2'],
    time: new Date(2025, 7, 14, 9, 27),
    data: { amount: 50 },
  },
};
```

## Heatmap Colors

Nexus Timeline also provides `heatmapColor` options that allow you choose a color scheme for your heatmap.

The default setting uses the event color for the heatmap cells (or the entity color if the events don't have a color assigned). The alpha value is based on the number of events or Heatmap Values.

See the Heatmap Colors story for more examples for this option.

## Reveal Events

```
timeline.reveal(['event2', 'event8']);
```

In addition, you can use the `revealHeatmapAlpha` option to fade out entity rows that don't have any revealed events.

```
timeline.options({
  events: { revealHeatmapAlpha: 0.3 },
});
```

Try it out in the Reveal story. Note that event folds are unavailable when using `reveal`.

## Heatmap Cells

Information for heatmap cells is available via the `subItem` object. When the `targetType` is 'cell', the `subItem` object will be returned with the values for that cell.

```
timeline.on('click', (pointerEvent) => {
  if (pointerEvent.targetType === 'cell') {
    const { value, x, y, width, height } = pointerEvent.subItem;
    alert([
      `Heatmap cell at x = ${x}, y = ${y}`,
      `Width: ${width}`,
      `Height: ${height}`,
      `Value: ${value}`,
    ].join('\n'));
  }
});
```

The `subItem` parameters `index` and `time` are unused by the heatmap and return `undefined`.

See the Heatmap Tooltips story for ideas about how to use the `subItem` object.
