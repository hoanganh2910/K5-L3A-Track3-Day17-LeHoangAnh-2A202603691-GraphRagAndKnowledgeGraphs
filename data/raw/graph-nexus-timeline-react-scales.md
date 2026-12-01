---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/scales.html
title: Scales
section: timeline-react
prev: graph-nexus-timeline-react-timeline-basics
next: graph-nexus-timeline-react-entities
links: graph-nexus-timeline-js-scales, graph-nexus-timeline-react-api
symbols: 
---
Plain JSReact

# Scales

## Scale Localization

Dates and times are displayed in the scale in US English format by default. You can use the `dateOrder` and `twelveHourClock` options for basic adjustment of the US English format.

For further customization of the displayed date and time you can use:

- `dateTimeFormats` for different scale zoom levels and wrapping options. Each one is a string containing formatting codes and/or literal characters.
- `dateTimeNames` for months and days of the week, as well as the AM/PM symbols.

Format codes: `f` through `fffffffff` select one through nine fractional-second digits, while `t` and `tt` select the localized short and full AM/PM names.

```
<Timeline
  data={{ entities, events }}
  options={{
    scales: {
      dateTimeFormats: {
        date: 'yyyy-MM-dd',
      },
    },
  }}
/>
```

You can see some examples of date and time formatting for different locales in the Scales Options story.

## Scale Wrapping

By default, time flows along the timeline component in a linear way, showing events in the sequence that they occurred.

Nexus Timeline offers an alternative view of time using scale wrapping, which positions events based on part of their timestamp, such as the hour of the day or the day of the week. This lets you visualize repeating patterns within the data, making it clearer how activity is distributed. This is also sometimes called "pattern of life" analysis.

You can change the timeline's scale wrapping by setting the `wrapping` option, for example:

```
<Timeline
  data={{ entities, events }}
  options={{
    scales: {
      wrapping: 'week',
    },
  }}
/>
```

There are four scale wrapping options available in Nexus Timeline:

- `day` - the scale is one day long, and events are positioned by the hour of day that they occurred.
- `week` - the scale is one week long, and events are positioned by the time since the start of the week.
- `month` - the scale is 31 days long, and events are positioned based on their time within the month.
- `year` - the scale is one year long, and events are positioned by their time since the start of the year.

When the scale is wrapped, its labels show times within the wrapped interval, instead of specific dates and times. You can still zoom in to see details of events in a particular part of the scale. The `fit()` instance method will fit the view to the whole wrapped interval, instead of the range of event times.

Internally, scale wrapping uses a base range. Values from the `range` event handler are relative to that base range.

The base ranges for each wrapping option are:

 | Wrapping | Start | End
 | day | 12 am on Jan 1, 2000 | 12 am on Jan 2, 2000
 | week | 12 am on Monday, Jan 3, 2000 | 12 am on Monday, Jan 10, 2000
 | month | 12 am on Jan 1, 2000 | 12 am on Feb 1, 2000
 | year | 12 am on Jan 1, 2000 | 12 am on Jan 1, 2001

Use the Timeline instance's `range()` method with dates relative to the base range.

Timestamps passed to `click` and `hover` handlers are also relative to the base range.

Check out the Scale Wrapping story to see an example of scale wrapping in action.

Note that if scale wrapping is applied, time series charts will be hidden.
