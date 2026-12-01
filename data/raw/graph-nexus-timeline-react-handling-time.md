---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/handling-time.html
title: Handling Time
section: timeline-react
prev: graph-nexus-timeline-js-updating-data
next: graph-nexus-timeline-react-time-zones
links: graph-nexus-timeline-js-handling-time
symbols: 
---
Plain JSReact

# Handling Time

## Handling Time

There are a number of formats to represent time, which means that each dataset you load into Nexus Timeline may need to be handled differently. You will need to convert your time into a Date object or a millisecond number. Standard JavaScript handles time down to millisecond resolution, which is one thousandth of a second.

```
const date1 = new Date(2022, 11, 14); // year, month, day
const date2 = Date.UTC(2022, 11, 14); // 1670976000000 milliseconds
```

Nexus Timeline will always return dates as Date objects. You can then convert them into the format that suits you best.

```
const isoDate1 = date1.toISOString(); // 2022-12-14T00:00:00.000Z
```

## Higher Resolution Time

For the majority of applications, milliseconds show sufficient time resolution to display your data. However, in some cases, milliseconds just aren't granular enough.

Nexus Timeline allows for the use of nanoseconds (1/1,000,000,000 of a second, or 10-9 seconds) by accepting and returning an extra value in addition to standard date values to account for these smaller fractions of seconds.

Depending on how time is recorded in your data, it is possible to break date strings into a Date object and a number of nanoseconds, shown in the following example:

```
const str = "Sep 24, 2019 17:56:40.563420880";

// split the date string at the decimal point into a date and a fraction of a second
const [dateText, fractionText] = str.split(".");

// convert "Sep 24, 2019 17:56:40" to a Date object
const time = new Date(dateText);

// pad the fraction to 9 digits by adding zeros if needed
const nanosecondsText = fractionText.padEnd(9, "0");

// convert the nanoseconds text string to a number
const timeNanoseconds = Number(nanosecondsText);
```

See the MDN docs for more information about manipulating strings.

You can then assign the values to the appropriate time properties, in this case to `time` and `timeNanoseconds`. Depending on the Scale Localization options you are using, the timeline could appear as below:

```
const timelineData = {
  entities: {
    ent1: { label: 'Entity 1' },
    ent2: { label: 'Entity 2' },
  },
  events: {
    evt1: {
      entityIds: ['ent1', 'ent2'],
      time: new Date('Sep 24, 2019 17:56:40'),
      timeNanoseconds: 563420880,
      color: '#FF8838',
    },
  },
};

<Timeline data={timelineData} />
```

Take a look at the Higher Resolution Time story for an example.

## Range Limits

If you use a `timeNanoseconds` value, Nexus Timeline will select a resolution to display the data depending on the values supplied. There are three levels of resolution available:

- Milliseconds (10-3 seconds)
- Microseconds (10-6 seconds)
- Nanoseconds (10-9 seconds)

Nexus Timeline will use the resolution required, so long as the time range of your data does not exceed the range limits for that resolution. The range limits are as follows:

 | Resolution | Range limits | ~ Range
 | Milliseconds | 00:00 1 January 1970 UTC ± 100,000,000 days | 547,945 years
 | Microseconds | A chosen midway point in the data ± 253 microseconds | 570 years
 | Nanoseconds | A chosen midway point in the data ± 253 nanoseconds | 208 days

If the time range exceeds these limits, Nexus Timeline will use the next best resolution. Fallbacks are reported in the developer console by default. Set `showWarnings` to `false` to hide these warnings.
