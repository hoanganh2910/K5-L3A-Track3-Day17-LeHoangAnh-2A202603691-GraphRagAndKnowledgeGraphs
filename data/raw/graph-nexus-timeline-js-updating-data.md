---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/updating-data.html
title: Updating Data
section: timeline-js
prev: graph-nexus-timeline-js-handling-data
next: graph-nexus-timeline-js-handling-time
links: 
symbols: 
---
# Updating Data

Nexus Timeline must decide if any data has changed every time the API is called and make the respective updates. The `Timeline` assumes that whenever a new object is passed into a property, something has changed and Nexus Timeline will redraw. If the same object is passed into `set()`, it assumes nothing has changed, even if the object itself has been altered.

By relying on referential equality to detect changes, Nexus Timeline can quickly and efficiently respond to re-renders, even in very large data sets.

This means that applications must be disciplined in how state is updated to prevent unnecessary redraws being called. For example, passing a new object with identical property values into the entities property will trigger the data to be reloaded and redrawn.

This holds true across the state tree: if a sub property has changed, a whole new object hierarchy must be created and passed into the relevant property. Consider the following object in the entities property:

```
const entities = {
  'smith-j' : {
    label: 'John Smith',
    fontIcon: { text: '0' },
  },
};
```

To change John Smith's `fontIcon.text` property, we can't simply mutate the first object and pass the same into the entities property, as the change will not be recognized and our timeline will stay the same.

To correctly render this change, we have to create new objects for `entities`, `smith-j` (i.e. `entities['smith-j']`), and `fontIcon`. In a real app, we would have something like:

```
// In this example, we assume that the app has a 'let currentData'
// variable containing an object with properties
// 'entities', 'events', 'entityTypes' and 'eventTypes'.

// Clone the entities object before making any changes
const newEntities = Object.assign({}, currentData.entities);

// Clone and update the entity we want to change
const newEntity = Object.assign({}, newEntities['smith-j'], {
  fontIcon: {
    ...newEntities['smith-j'].fontIcon,
    text: '$',
  }
});

// Write the change back to newEntities
newEntities['smith-j'] = newEntity;

// Update the app's currentData object with the changed
// entities object and pass the new object to the timeline.
currentData = { ...currentData, entities: newEntities }
timeline.set(currentData);
```

Using immutability in your app's code provides better performance, fewer unexpected side-effects, and allows you to rewind or undo user actions.

There are many code patterns and functions designed for immutability, including:

- `Object.assign()`
- The spread operator `const events = { ...state.events };`
- Array operators like `map` and `filter`
- Utility libraries like lodash

We use these patterns throughout our stories.
