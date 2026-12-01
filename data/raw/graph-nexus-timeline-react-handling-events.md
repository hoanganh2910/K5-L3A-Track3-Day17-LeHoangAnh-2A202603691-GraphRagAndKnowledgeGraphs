---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/handling-events.html
title: Handling Events
section: timeline-react
prev: graph-nexus-timeline-react-time-zones
next: graph-nexus-timeline-react-state-management
links: graph-nexus-timeline-js-handling-events, graph-nexus-timeline-react-api, graph-nexus-timeline-react-heatmap, graph-nexus-timeline-react-time-series-charts
symbols: 
---
Plain JSReact

# Handling Events

## Handling Events

Nexus Timeline lets you respond to different kinds of events fired by the timeline:

- user interactions - e.g. when the user double-clicks on a group
- changing items in the timeline - e.g. when an entity is highlighted

To attach handlers, pass an `on` map keyed by Timeline event name.

When an event fires, any attached event handler functions are passed a single object containing all the details of the event, for example which buttons or `EventModifierKeys` were active during the event. Use destructuring to extract only the properties you need:

```
const handleClick = ({ id, button }) => {
  // the user clicked the left mouse button or tapped on screen
  if (button === 0) {
    console.log(id);
  }
};

<Timeline
  data={{ entities, events }}
  on={{ click: handleClick }}
/>
```

To prevent default behavior of an event, call the `preventDefault()` function in the event handler:

```
const preventDoubleClick = (event) => {
  event.preventDefault();
};

<Timeline
  data={{ entities, events }}
  on={{ 'double-click': preventDoubleClick }}
/>
```

See a complete list of the available events in the API Reference.

Check out the Events story to see events in action.

## Sub-items

When a user interacts with some types of items on the timeline, an event will return a `subItem` object in its handler that contains more information about the sub-item.

```
if (targetType === 'timeSeriesChart' && subItem) {
  const { x, y, value, time } = subItem;
  console.log(x, y, value, time);
}
```

Nexus Timeline returns a sub-item object for Heatmap Cells and Data Points.
