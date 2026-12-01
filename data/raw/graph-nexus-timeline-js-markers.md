---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/markers.html
title: Markers
section: timeline-js
prev: graph-nexus-timeline-js-events
next: graph-nexus-timeline-js-time-series-charts
links: graph-nexus-timeline-react-markers
symbols: 
---
Plain JSReact

# Markers

Markers allow you to flag a specific time or time range with a line that vertically crosses all the visible entities on the timeline.

Add markers to your timeline by using the `timeline.markers` API. You can add as many markers to your timeline as you like.

By default, markers inherit their colors and text size from the `scales` options. However, markers can be individually styled by specifying `color`, `fontIcon` or `labelColor` and other options in the `Marker` object.

```
timeline.markers([
  {
    label: 'Incident',
    time: { start: new Date(2025, 7, 14, 9, 30), end: new Date(2025, 7, 14, 12, 30) },
  },
  {
    label: 'Resolution',
    time: new Date(2025, 7, 14, 13, 0),
    color: '#a3c096',
    labelColor: '#219ebc',
  },
]);
```

See more in the Markers story.
