---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/font-icons.html
title: Font Icons
section: timeline-js
prev: graph-nexus-timeline-js-heatmap
next: graph-nexus-timeline-js-handling-data
links: graph-nexus-timeline-react-font-icons
symbols: 
---
Plain JSReact

# Font Icons

## Font Icons

Nexus Timeline allows you to display font icons on entities, events, glyphs and markers.

Font icons on events are only displayed at zoom levels where the individual events in the timeline are not drawn too closely to one another.

You can set a font family on each individual icon with the `fontFamily` property. Use escaped character code values in the `text` property to set font icons:

```
const entities = {
  'Person 1': {
    fontIcon: {
      fontFamily: 'Font Awesome 5 Free',
      fontWeight: 900, // use the 'solid' font icon
      text: '', // car icon
    },
  },
};

const events = {
  'email 1': {
    entityIds: ['Person 1'],
    time: new Date(2025, 7, 14, 9, 27),
  },
};
```

See the Font Icons story for more details.

## Loading Font Icons

Fonts must be loaded into the page before they can be used in Nexus Timeline.

To ensure that Nexus Timeline is able to render your font icons, wait for them to load before calling `set()`.

There are multiple ways to control font loading, including using dedicated libraries such as Web Font Loader.

Modern browsers also support the native `fonts.load()` function:

```
const fontAwesomeSolid = '900 16px "Font Awesome 5 Free"';
document.fonts.load(fontAwesomeSolid);

document.fonts.ready.then(() => {
  const timeline = createTimeline('my-timeline');
  timeline.set({ entities, events });
});
```
