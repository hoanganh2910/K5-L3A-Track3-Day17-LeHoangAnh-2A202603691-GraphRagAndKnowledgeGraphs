---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/handling-data.html
title: Handling Data
section: timeline-js
prev: graph-nexus-timeline-js-font-icons
next: graph-nexus-timeline-js-updating-data
links: 
symbols: 
---
# Handling Data

In order to display your data in Nexus Timeline, first it needs to be transformed into JSON format. This example shows how to convert a CSV file to the correct JSON format, but a similar method can be applied to whichever format your original data is in.

In our example, we're using a subset of the "What's on the menu?" data from the New York Public Library. Download the CSV here.

The code below uses the NPM packages csvtojson and fs-extra to help with transforming and saving the appropriate file.

```
const csvtojson = require('csvtojson');
const fs = require('fs-extra');

async function transformData() {
  // read the csv file
  const csvData = await csvtojson().fromFile('mini-dish.csv');
  // create an empty object for events
  const events = {};
  // create an empty object for entities
  const entities = {};

  // iterate through the csv data and assign the
  // values in the file to the appropriate API
  csvData.forEach(({ name, first_appeared, last_appeared, highest_price }, index) => {
    // ...
  });
}
```

This is the result of the transformation - a JSON file.

Once the JSON file is correctly formatted it can be used to create a timeline:

```
import { createTimeline } from 'graph-nexus';
const data = require('dishes-data.json');

const timeline = createTimeline('handlingDataExample');

timeline.set(data);
timeline.fit();
```
