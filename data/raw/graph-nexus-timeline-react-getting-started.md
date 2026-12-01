---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/getting-started.html
title: Getting Started
section: timeline-react
prev: graph-nexus-timeline-react-api
next: graph-nexus-timeline-js-updating
links: graph-nexus-timeline-js-getting-started, graph-nexus-timeline-react-api
symbols: 
---
Plain JSReact

# Getting Started

## Introduction

Nexus Timeline is a JavaScript library for building time-based visualizations.

This guide introduces some of the basic principles of building a timeline to get you up-and-running with Nexus Timeline. If you are looking for the plain JavaScript version, use the toggle above.

We are going to embed a simple timeline in a React application, before adding data and attaching an event handler.

## Create and Serve an App

First we need to create an app to add a `Timeline` component to. If you don't have an existing project, you can easily create one with Create React App using either yarn:

```
npx create-react-app ~/path/to/project
```

or npm:

```
npx create-react-app ~/path/to/project --use-npm
```

Once this process has completed, you can start your app with either:

```
# for yarn
cd ~/path/to/project
yarn start
```

or:

```
# for npm
cd ~/path/to/project
npm start
```

## Installing

Install Graph Nexus and React from your package registry:

```
# npm
npm install graph-nexus react

# yarn
yarn add graph-nexus react
```

## Creating a Timeline

It's time to add a timeline to the app.

This guide assumes that your component is declared in `App.js`. You can also use a separate file but you will need to make sure your architecture includes it in the app.

To create a timeline, we need to import the `Timeline` component into the app and then pass some data into the `Timeline` component's props. Replace the contents of `App.js` with:

```
// App.js
import React from 'react';
import { Timeline } from 'graph-nexus/react';

const data = {
  entities: { 'Person 1': {}, 'Person 2': {} },
  events: {
    'Phone call 1': {
      entityIds: ['Person 1', 'Person 2'],
      time: new Date(2020, 6, 1, 12, 0),
    },
    'Phone call 2': {
      entityIds: ['Person 1', 'Person 2'],
      time: new Date(2020, 6, 1, 13, 0),
    },
  },
};

function App() {
  return <Timeline data={data} />;
}

export default App;
```

The timeline sets its height and width to equal the size of its parent element, so any styles should be set on the parent.

## Handling Interactions

Nexus Timeline has a few useful default functions to let users navigate the timeline. You can add your own custom behavior to user interactions by attaching a custom handler:

To define a custom handler, add a new handler to the `App()` function in `App.js`:

```
// App.js
const clickHandler = event => {
  window.alert(`You clicked a timeline item of type '${event.targetType}'`);
}
```

And now pass it to the `onClick` prop:

```
// App.js
<Timeline
  data={data}
  on={{ click: clickHandler }}
/>
```

Congratulations! You have created your first Nexus Timeline app. Here are some ideas what to do next:

- Check out more of Nexus Timeline's features in our Storybook.
- Find details on methods and data formats in our API Reference.
- Try out our live code Playground.
