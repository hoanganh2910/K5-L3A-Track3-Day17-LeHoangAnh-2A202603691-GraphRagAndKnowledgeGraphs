---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/state-management.html
title: State Management
section: timeline-react
prev: graph-nexus-timeline-react-handling-events
next: graph-nexus-timeline-react-instance-methods
links: 
symbols: 
---
# State Management

On every render, Graph Nexus compares the `data` and `options` prop references. The wrapper calls `set(data)` when data changes.

Use `data={{ entities, events }}` rather than individual data props.

Because Timeline data uses referential equality, replace changed ancestors in the `data` object instead of mutating them.

This holds true across the data tree: if a nested property changes, create changed ancestor objects before passing the new `data` prop.

```
const entities = {
  'smith-j' : {
    label: 'John Smith',
    fontIcon: { text: '0' },
  },
};
```

To change John Smith's `fontIcon.text` property, we can't simply mutate the first object and pass the same into the entities prop, as the change will not be recognized and our timeline will stay the same.

To correctly render this change, we have to create new objects for `entities`, `smith-j` (i.e. `entities['smith-j']`), and `fontIcon`. In the object below, we've starred the properties that need to be re-created:

```
const entities* = {
  'smith-j'* : {
    label: 'John Smith',
    fontIcon*: { text: '0' },
  },
};
```

In a real app, we would have something like:

```
// Clone the entities object before making any changes
const newEntities = Object.assign({}, this.state.entities);

// Clone and update the entity we want to change
const newEntity = Object.assign({}, newEntities['smith-j'], {
  fontIcon: {
    ...newEntities['smith-j'].fontIcon,
    text: '$',
  }
});

// Write the change back to the newEntities object
newEntities['smith-j'] = newEntity;

// Update app state and trigger a re-render
this.setState({ entities: newEntities });
```

For an example of passing state changes in and out of the `Timeline` component, see the Change Event story.

Using immutability in your app's code provides better performance, fewer unexpected side-effects, and allows you to rewind or undo user actions.

There are many code patterns and functions designed for immutability, including:

- `Object.assign()`
- The spread operator `const events = {...this.state.events};`
- Array operators like `map` and `filter`
- Utility libraries like lodash

We use these patterns throughout our stories.
