---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/graph-nexus-integration.html
title: Nexus Integration
section: timeline-react
prev: graph-nexus-timeline-react-instance-methods
next: graph-nexus-timeline-react-export
links: graph-nexus-timeline-js-graph-nexus-integration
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

Here we are showing the code for React. If you'd like to see the plain JavaScript version, toggle to the Plain JS page.

## Range and getInRangeItems

Keep the chart synchronized with the range of the timeline. When the user pans or zooms the timeline, the chart should only show connections in the active range.

When the timeline range changes:

```
<Timeline data={timelineData} on={{ range: timelineRangeHandler }} onReady={setTimeline} />
```

Create a function that finds which entities are visible in the timeline and filter the chart to show the corresponding nodes: The `pickBy` function is provided by the lodash library.

```
function timelineRangeHandler() {
  const { entities, events } = timeline.getInRangeItems({ focus: false });
  setChartItems(pickBy(chartData, (_item, id) => events[id] || entities[id]));
};
```

## Focus and Selection

Select individual chart items and see their associated timeline. The Nexus Timeline `focus` API filters the timeline so that it only shows the events on or connected to whichever items are in focus. The example below synchronizes the items which are focused in Nexus Timeline with those that are selected in the chart.

When an item is selected in the chart:

```
onChange={chartChangeHandler}
```

Create a function that passes the chart selection to the timeline to focus:

```
function chartChangeHandler({ selection }) {
  if (selection) {
    setFocusedItems(selection);
  }
}
```

When an item is focused in the timeline:

```
<Timeline data={timelineData} on={{ range: timelineRangeHandler }} onReady={setTimeline} />
```

Create a function that passes the timeline focus to the chart selection:

```
function timelineChangeHandler({ focus }) {
  if (focus){
    setFocusedItems(Object.fromEntries(focus.map(id => [id, true])));
  }
}
```
