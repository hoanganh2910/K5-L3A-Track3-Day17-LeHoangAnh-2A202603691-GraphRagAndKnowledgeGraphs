---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/timeline-basics.html
title: Timeline Essentials
section: timeline-js
prev: graph-nexus-timeline-js-updating
next: graph-nexus-timeline-js-scales
links: graph-nexus-timeline-js-api, graph-nexus-timeline-js-entities, graph-nexus-timeline-react-timeline-basics
symbols: 
---
Plain JSReact

# Timeline Essentials

## Items

Nexus Timeline is a JavaScript library that lets you add `Timeline` components to your web applications. `Timeline` components show the timelines of entities and linked events, creating time-based data visualizations.

Entities are persistent actors or objects with horizontally drawn timelines. Entities can be for example people, phone numbers or bank accounts, and they can have a `type` to define their styling and grouping behavior.

## Interactions

- Horizontal drag or scroll to pan the timeline.
- Vertical scroll to zoom the timeline.
- Drag + shift to zoom to a marquee range.

## Customization

Use timeline options to adapt appearance and interaction to your data and workflow.

## Options

Nexus Timeline allows you to set up the timeline in an almost infinite number of ways. Which means you can change the look, feel and behavior in a way that suits your requirements and data.

Most settings can be found in `TimelineOptions`. Pass them to the options method to make the changes. See the Timeline Options reference for the full list.

This is the default timeline. If no timeline options are defined then the default values will apply.

## Show Lens Highlight

By default, when the lens is available in the timeline, a highlight is shown across the timeline that indicates which entities will be opened in the lens. To disable the highlight, use the `showLensHighlight` option.

```
timeline.options({ showLensHighlight: false });
```

See the Lens story for more information.

## Label Area Width

By default, Nexus Timeline adjusts the width of the label area automatically to best display the entity labels in your data. Alternatively, you can set the label area width to a custom value and allow the user to adjust the area width by dragging.

```
timeline.labelAreaWidth('fixed', 200);
```

For further details see the labelAreaWidth() API and the Styling the Timeline story.
