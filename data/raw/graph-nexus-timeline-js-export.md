---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/export.html
title: Export
section: timeline-js
prev: graph-nexus-timeline-js-graph-nexus-integration
next: graph-nexus-timeline-js-migration
links: graph-nexus-timeline-react-export
symbols: 
---
Plain JSReact

# Export

You can export a static png image of your current timeline view using the `export` function.

```
import { createTimeline } from 'graph-nexus';
import { data } from './data';

const timeline = createTimeline('my-timeline');
timeline.set(data);
timeline.fit();
timeline.export({ type: 'png' }).then(({ url }) => {
  window.open(url);
});
```

Try exporting a timeline in our Export story.
