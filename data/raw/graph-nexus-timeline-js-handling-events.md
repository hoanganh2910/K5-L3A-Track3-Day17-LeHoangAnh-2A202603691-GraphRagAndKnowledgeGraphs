---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/handling-events.html
title: Handling Events
section: timeline-js
prev: graph-nexus-timeline-js-time-zones
next: graph-nexus-timeline-js-graph-nexus-integration
links: graph-nexus-timeline-react-handling-events
symbols: 
---
Plain JSReact

# Handling Events

## Handling Events

Nexus Timeline lets you respond to different kinds of events fired by the timeline:

- user interactions - e.g. when the user double-clicks on a group
- changing items in the timeline - e.g. when an entity is highlighted

To attach an event handler to an event, use the `timeline.on()` function. To detach it, use `timeline.off()`.

When an event fires, any attached event handler functions are passed a single object containing all the details of the event, for example which buttons or EventModifierKeys were active during the event. Use destructuring to extract only the properties you need:

```
function clickHandler({ id, button }) {
  // the user clicked the left mouse button or tapped on screen
  if (button === 0) {
    console.log(id);
  }
}
timeline.on('click', clickHandler);
```

To prevent default behavior of an event, call the `preventDefault()` function in the event handler:

```
function eventHandler({ preventDefault }) {
  // handler code
  preventDefault();
}
```

Some events, such as pointer-move or drag-move, fire continuously as the pointer moves. You can add a debouncing or throttling function to control this:

```
let timer;
function throttle(func, delay) {
  if (timer) return;
  timer = setTimeout(() => {
    func();
    timer = undefined;
  }, delay);
}
// throttle eventHandlerFunction to only run once every 100ms
timeline.on('pointer-move',() => {
  throttle(eventHandlerFunction, 100);
});
```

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
