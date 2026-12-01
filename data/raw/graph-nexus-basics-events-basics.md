---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/basics/events-basics.html
title: Events Basics
section: basics
prev: graph-nexus-basics-combos
next: graph-nexus-basics-layout-basics
links: graph-nexus-about-accessibility, graph-nexus-api, graph-nexus-basics-map-mode
symbols: Chart.off, Chart.on, ChartEvents, ChartEvents.all, ChartEvents.click, ChartEvents.context-menu, ChartEvents.double-click, ChartEvents.drag-end, ChartEvents.drag-move, ChartEvents.drag-over, ChartEvents.drag-start, ChartEvents.hover, ChartEvents.key-down, ChartEvents.key-up, ChartEvents.map, ChartEvents.pointer-down, ChartEvents.pointer-move, ChartEvents.pointer-up, ChartEvents.prechange, ChartEvents.progress, ChartEvents.selection-change, ChartEvents.setDragOptions, ChartEvents.view-change, ChartEvents.wheel, TimeBar.off, TimeBar.on, TimeBarEvents
---
# Events Basics

## Introduction

Nexus lets you respond to virtually any event on the chart or time bar elements.

To attach a handler function to an event, you can use the chart.on() and timebar.on() methods. To detach them, use chart.off() and timebar.off().

For a list of events, see the Chart Events API Reference and Time Bar Events API Reference.

If you want to use events in map mode, read more in our Map mode events documentation.

## Handling events

To add an event handler, create an event handler function for the event and attach it using the `on()` function.

When an event fires, any attached handler functions are passed a single object containing all the event details. You can use destructuring to find the properties you want:

```
function clickHandler({ id, button }) { // we only need the button and item id
  // the user clicked the left mouse button or tapped on screen
  if (button === 0) {
    console.log(id);
  }
}

chart.on('click', clickHandler);
```

To detach the event handler, use the `off()` function and specify which handler and/or event should be detached.

```
chart.off('click', clickHandler);
```

If no handler is supplied, all handlers for the specified event are detached. If no event name is supplied, all event handlers for all events are detached.

## Overriding default actions

Some Nexus events come with default behaviours. For example, dragging a node will move it, clicking on a link will select it, or double-clicking the chart background will zoom in.

To prevent default behaviour, call the `preventDefault()` function in the handler:

```
// prevent link selection on 'click'
chart.on('click', ({ id, preventDefault }) => {
  const chartItem = chart.getItem(id); // get the clicked item
  if (chartItem && chartItem.type === 'link') {
    // if the item was a link
    preventDefault(); // prevent default behaviour
  }
});
```

Nexus events come with useful event details that capture the context including which button or keyboard key was pressed or which pointing device was used. You can use this information and the setDragOptions function to customise the behaviour.

```
// if control key is held down when a drag starts, pan the chart
chart.on('drag-start', ({ modifierKeys, setDragOptions }) => {
  if (modifierKeys.ctrl) {
    setDragOptions({ type: 'pan' });
  }
});

```

## Legacy bind() events

The Nexus events system using `bind()` was deprecated and is no longer supported. It has been replaced with events system using `on()` which offers improved flexibility and closer match to the native DOM events while still being very intuitive to use.

### Migrating events from bind() to on()

- See the Events comparison table and find the appropriate events you will need. Review the information provided in the table and in documentation and take note of all changes: Events comparison table

 | bind() event | on() event | Notes
 | all | all | No behaviour changes.
 | click | click | Now fires after the pointer-up event when the pointer is released, rather than when a pointer is pressed. Note that selection now happens after the click event, so you shouldn't call `chart.selection()` inside the click handler. Use the selection-change event instead or combine the id with the current chart.selection() manually.
 | contextmenu | context-menu | Now also fires for button 0 + Ctrl on MacOS.
 | dblclick | double-click | Now fires on a double click over the same element within a short period of time.
 | delete | --- | Removed. Use key-down event and listen directly for the delete key (keyCode 46).
 | dragcomplete | --- | Removed. Use drag-end to complete all actions at the end of a drag.
 | dragend | drag-end | Called after the item movement is finished and when pointer is released or drag is cancelled.
 | --- | drag-move | New event fires continuously as the pointer moves during a drag. Consider adding a debounce or throttle function.
 | dragover | drag-over | No behaviour changes.
 | dragstart | drag-start | Now fires when the pointer is held down and moved beyond a small threshold, rather than when the pointer is pressed. Names of some dragger types have changed, e.g. `'hand'` is now `'pan'`. See the event documentation for details.
 | edit | --- | Removed. Use key-down event and listen directly for the edit (F2) key (keyCode 113).
 | error | --- | Removed. Any error that occurs in the event or another handler is passed directly to the handler.
 | hover | hover | No behaviour changes.
 | keydown | key-down | Some default shortcuts have changed. See Accessibility for more.
 | --- | key-up | New event fires when key is released.
 | map | map | No behaviour changes.
 | mousedown | pointer-down | Now fires when a pointer of any pointing device presses down on the chart. Use the event's `pointerType` property to get the device. Note that selection of items is no longer this event's default behaviour as selection now happens on click.
 | --- | pointer-move | New event fires continuously as the pointer moves. Consider adding a debounce or throttle function.
 | --- | pointer-up | New event fires when the pointer is released.
 | mousewheel | wheel | No behaviour changes.
 | overview | --- | Removed. Use the click event and listen for `_overviewIcon` in the `id` property.
 | prechange | prechange | No behaviour changes.
 | progress | progress | No behaviour changes.
 | selectionchange | selection-change | Now fires during the marquee drag whenever the selection is updated, rather than at the end of drag. Consider adding a debounce or throttle function.
 | touchdown | --- | Removed. Pointer events are fired by any type of pointing device (mouse, touch or pen). Use the pointer-down event and `pointerType` property to get the device. Note that selection of items is no longer this event's default behaviour as selection now happens on click.
 | viewchange | view-change | The event now fires continuously as the view changes, rather than in certain intervals. Consider adding a debounce or throttle function.
- Replace `bind()` with `on()` and `unbind()` with `off()` in your calls.
- If you were listening to multiple events in a single call, make sure each event is called separately.
- Use destructuring to find the properties you need inside the object containing the event details.
- To prevent default behaviour, call the `preventDefault()` function.
