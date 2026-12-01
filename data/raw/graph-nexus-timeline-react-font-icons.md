---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/font-icons.html
title: Font Icons
section: timeline-react
prev: graph-nexus-timeline-react-heatmap
next: graph-nexus-timeline-js-handling-data
links: graph-nexus-timeline-js-font-icons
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
      text: '\u{f1b9}', // car icon
    },
  },
};

const events = {
  'email 1': {
    entityIds: ['Person 1'],
    time: new Date(2025, 7, 14, 9, 27),
    fontIcon: {
      fontFamily: 'Font Awesome 5 Free',
      fontWeight: 900,
      text: '\u{f2b6}', // open envelope icon
    },
  },
};

<Timeline data={{ entities, events }} />
```

See the Font Icons story for more details.

## Loading Font Icons

Fonts must be loaded into the page before they can be used in Nexus Timeline.

To ensure that Nexus Timeline is able to render your font icons, wait for them to load before passing your data to the `Timeline` component.

There are multiple ways to control font loading, including using dedicated libraries such as Web Font Loader.

Modern browsers also support the native `fonts.load()` function:

```
const loadFonts = () => {
  const fontAwesomeSolid = '900 16px "Font Awesome 5 Free"';
  document.fonts.load(fontAwesomeSolid);
};

export const MyComponent = () => {
  const [fontsReady, setFontsReady] = React.useState(false);

  React.useEffect(() => {
    loadFonts();
    document.fonts.ready.then(() => {
      setFontsReady(true);
    });
  }, []);

  if (!fontsReady) {
    return null;
  }

  return <Timeline data={{ entities, events }} />;
};
```
