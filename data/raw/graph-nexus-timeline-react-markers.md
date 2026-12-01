---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/markers.html
title: Markers
section: timeline-react
prev: graph-nexus-timeline-react-events
next: graph-nexus-timeline-react-time-series-charts
links: graph-nexus-timeline-js-markers, graph-nexus-timeline-react-api
symbols: 
---
Plain JSReact

# Markers

Markers allow you to flag a specific time or time range with a line that vertically crosses all the visible entities on the timeline.

Pass markers through the Timeline `markers` prop. Markers remain separate from the entity/event `data` prop.

By default, markers inherit their colors and text size from the `scales` options. However, markers can be individually styled by specifying `color`, `fontIcon` or `labelColor` and other options in the `Marker` object.

```
<Timeline
  data={{ entities, events }}
  markers={[
    {
      label: 'Incident',
      time: {
        start: new Date(2025, 7, 14, 9, 30),
        end: new Date(2025, 7, 14, 12, 30),
      },
    },
    {
      label: 'Resolution',
      time: new Date(2025, 7, 14, 13, 0),
      color: '#a3c096',
      labelColor: '#219ebc',
    },
  ]}
/>
```

See more in the Markers story.
