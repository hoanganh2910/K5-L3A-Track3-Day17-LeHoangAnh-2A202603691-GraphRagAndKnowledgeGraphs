---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/instance-methods.html
title: Instance Methods
section: timeline-react
prev: graph-nexus-timeline-react-state-management
next: graph-nexus-timeline-react-graph-nexus-integration
links: 
symbols: 
---
# Instance Methods

Use `onReady` to receive the Timeline instance and call methods such as `fit()`.

## Using onReady

```
const MyTimeline = ({ data }) => {
  const [timeline, setTimeline] = React.useState(null);

  return (
    <>
      <Timeline data={data} onReady={setTimeline} />
      <button onClick={() => timeline?.fit()}>Show all items</button>
    </>
  );
};
```
