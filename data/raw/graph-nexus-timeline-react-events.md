---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/events.html
title: Events
section: timeline-react
prev: graph-nexus-timeline-react-entities
next: graph-nexus-timeline-react-markers
links: graph-nexus-timeline-js-events, graph-nexus-timeline-react-api
symbols: 
---
Plain JSReact

# Events

## Event Styling

Events can be styled and customized with the properties in the `Event` object.

```
const events = {
  event1: {
    entityIds: ['entity1'],
    time: new Date(2025, 7, 14, 8, 56),
  },
  event2: {
    entityIds: ['entity2', 'entity1'],
    time: new Date(2025, 7, 14, 8, 56, 10),
    color: '#e07a5f',
    lineWidth: 5,
  },
};

<Timeline data={{ entities, events }} />
```

In this example the `color` and `lineWidth` properties have been changed for "event2".

See the Styling Events story for more examples.

## Event Types

If you have a number of events that you want to customize in the same way, use the `EventType` object and then assign a `type` to the `Event`.

In these examples we are using a subset of the "Street Network Changes" from the City of New York. Here, the street change events are styled by the type of change. Each type of change has its own `EventType` where a `color` and `fontIcon` are added.

This is an example of how the `EventTypes` are shown in the data:

```
const eventTypes = {
  "Two-way Conversion": {
    "color": "#227c9d",
    "fontIcon": {
      "fontFamily": "Font Awesome 5 Free",
      "fontWeight": 900,
      "text": "\uf101"
    }
  },
  "One-way Conversion": {
    "color": "#ffcb77",
    "fontIcon": {
      "fontFamily": "Font Awesome 5 Free",
      "fontWeight": 900
    }
  }
};
```

This is how the `EventTypes` are assigned to the events using the `type` property:

```
const events = {
  "172 Stchange": {
    "entityIds": [
      "93 Ave",
      "Jamaica Ave"
    ],
    "time": 1436223600000,
    "type": "One-way Conversion"
  }
};
```

Pass event types inside the complete `data` object:

```
<Timeline data={{ entities, events, eventTypes }} />
```

## Event Base Types

Properties can be inherited using a `baseType`. In this example each event's `color` is derived from its `type`. The `fontIcon` is set on the `baseType` of each type.

```
const eventTypes = {
  "Street Change": {
    "fontIcon": {
      "fontFamily": "Font Awesome 5 Free",
      "fontWeight": 900,
      "text": "\uf101"
    }
  },
  "Brooklyn": {
    "color": "#17c3b2",
    "baseType": "Street Change"
  },
  "The Bronx": {
    "color": "#227c9d",
    "baseType": "Street Change"
  }
};
```

See the Inherited Styles story for more details.

## Default Event Type

Events that have unspecified properties will inherit them from the default type. Assign properties to the default event type as follows:

```
const eventTypes = {
  default: {
    color: '#EE9B00',
  },
};
```

Note the default type cannot have a `baseType`.

## Event Summaries

When multiple events are drawn too closely to one another, Nexus Timeline will combine them into event summaries to prevent overlapping.

For event joins, i.e. the points where events meet entity lines, the summary forms a single combined join taking the most used color of the events it contains.

For event lines, i.e. the vertical lines between connected entities, the summary forms a single translucent shape taking the most used color of the events it contains.

When interacting with any of the parts of an event summary, the `targetType` in the event handler is 'eventSummary' and the `eventIds` property contains the ids of all summarized events:

```
const handleClick = ({ targetType, eventIds }) => {
  // the user clicked an event or event summary
  if (targetType === 'event' || targetType === 'eventSummary') {
    console.log('Events hovered:', eventIds);
  }
};

<Timeline
  data={{ entities, events }}
  on={{ click: handleClick }}
/>
```

## Event Folds

When more than one event happens at the same time, Nexus Timeline allows you to inspect those events more closely in an event fold.

Because the events happen simultaneously, we imagine they are folded behind the timeline. To "unfold" them, event folds can be clicked and opened which brings the individual events into view.

The event folds are only visible once the timeline is sufficiently zoomed in so that any event summary they're part of has been resolved to single event times. Only one event fold can be open at a time.

All events within the fold have the same time stamp, shown by where the fold is attached to the scale. The time is accessible via the `Event` object, so a tooltip can be added if needed.

Event folds are shown by default. Hide them with `options={{ events: { showEventFolds: false } }}`.

When interacting with the fold, the `targetType` in the event handler is 'fold' and the `eventIds` property contains the ids of the events within the fold:

```
const handleClick = ({ targetType, eventIds }) => {
  // the user clicked a fold
  if (targetType === 'fold') {
    console.log('Events List: ', eventIds);
  }
};

<Timeline
  data={{ entities, events }}
  on={{ click: handleClick }}
/>
```

Take a peek at our Event Folds story for a working example.
