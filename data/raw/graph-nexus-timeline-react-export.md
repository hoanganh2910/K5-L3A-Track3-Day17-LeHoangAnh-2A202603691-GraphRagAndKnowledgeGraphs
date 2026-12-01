---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/export.html
title: Export
section: timeline-react
prev: graph-nexus-timeline-react-graph-nexus-integration
next: graph-nexus-timeline-react-migration
links: graph-nexus-timeline-js-export
symbols: 
---
Plain JSReact

# Export

You can export a static png image of your current timeline view using the `export` instance method.

```
import React, { useState } from 'react';
import { Timeline } from 'graph-nexus/react';
import { entities, events, markers } from './data';

export const Demo = () => {
  const [timeline, setTimeline] = useState(null);
  const exportPng = () => timeline?.export({ type: 'png' }).then(({ url }) => window.open(url));

  return <>
    <Timeline data={{ entities, events }} markers={markers} onReady={setTimeline} />
    <button onClick={exportPng}>Export PNG</button>
  </>;
};
```

Try exporting a timeline in our Export story.
