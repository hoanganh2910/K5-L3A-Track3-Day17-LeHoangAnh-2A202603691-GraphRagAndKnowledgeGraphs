---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/accessibility.html
title: Accessibility
section: timeline-js
prev: graph-nexus-timeline-js-architecture
next: graph-nexus-timeline-js-obfuscation-requirements
links: graph-nexus-timeline-react-accessibility
symbols: 
---
Plain JSReact

# Accessibility

## Accessibility

Designing accessible products means they can be used effectively by as many people as possible, providing an inclusive experience for people with impairments and different needs.

Accessible design improves the product for everyone, as well as creating a better user experience for users with disabilities. In addition, most countries support accessibility with laws and regulations on both public and private sector organizations.

There is no single universal standard, so we recommend that you always check what policies are relevant for you. However, the W3C's Web Content Accessibility Guidelines 2.1 are most often referenced as an acceptable standard.

## Compliance with Regulations

Nexus Timeline is not a complete application by itself, it is a toolkit that you integrate into your own product. This means that accessibility should be considered at the level of the end product to give your application users the best user experience possible.

Nexus Timeline as a visual medium is often exempt from compliance requirements because the functionality cannot always be fully reproduced in an accessible way. To help you with your accessibility audits, we have prepared a table that summarizes the guidelines of WCAG 2.1 and how they relate to Nexus Timeline.

We are always working on implementing features that make Nexus Timeline more accessible and easier to use. Some tips using various Nexus Timeline features are listed below.

## Keyboard Controls

Nexus Timeline doesn't have any native keyboard navigation behavior, which means that you can customize keyboard controls without having to override any default actions. To help you do this, Nexus Timeline offers a number of native events that you can respond to. It also supports standard element events such as `key-down`, `focus` and others.

This example shows how to customize keyboard navigation behavior by calling the `pan()` and `zoom()` in a handler triggered by a `key-down` event listener:

```
timeline.on('key-down', keydownHandler);

function keydownHandler(e) {
  if (e.keyCode === 37) {
    timeline.pan('left');
  } else if (e.keyCode === 39) {
    timeline.pan('right');
  } else if (e.keyCode === 73) {
    timeline.zoom('in');
  } else if (e.keyCode === 79) {
    timeline.zoom('out');
  }
}
```

Some browsers support some keyboard navigation by default, e.g. using the Tab key to iterate through form controls. When planning keyboard shortcuts, you should avoid overriding native browser and operating system shortcuts that affect the browser behavior.

## Accessible Styling

### Text

We recommend using simple sans-serif fonts as they are generally easier to read for most users. Alongside text, you should also convey the meaning in another way that doesn't require reading or understanding the language, such as font icons or glyphs.

### Color

The colors you use should always have a sufficient contrast ratio. Online tools such as the WebAIM Contrast checker can help you check your color combinations for accessibility. Special attention should be paid to contrast if users can switch between dark and light modes.

### Show meaning in multiple ways

You should not rely on a single method, such as color, to convey a meaning. Add as many markers for context or tooltips for extra information as needed. On entities you can use glyphs and font icons, while on events you can use font icons.

### Arrange Entities

Entities can be arranged into types and groups to help users understand how they are related to each other.

## ARIA Support

ARIA (Accessible Rich Internet Applications), is a set of roles and attributes that can supplement HTML elements or attributes that don't have built-in accessible semantics or behavior.

Nexus Timeline lets you set ARIA properties, such as `aria-label`, on the DOM element.

```
const labelAria = document.getElementById('chrono-graph-nexus-timeline');
const entityCount = Object.keys(timelineData.entities).length;
if (labelAria) {
  labelAria.setAttribute(
    'aria-label',
    `Nexus Timeline timeline showing ${entityCount} entities.`,
  );
}
```

Seeing the timeline is essential for spotting and understanding the patterns and connections revealed in the data, which makes challenging to make timelines accessible e.g. for screen readers. As an alternative, you can hide the timeline's `div` from screen readers using the `aria-hidden` property, and instead supply a text in the `aria-description` that summarizes the timeline to the extent needed in your context, for example:

The element here is a timeline made of entities and events, where entities represent employees and events represent their communications.

You can also use audio as an additional channel to written information or as an extra method of alerting or highlighting, but remember to never rely on audio alone. Click on an entity or an event to hear the name or time described.

```
function clickHandler(event) {
  const msg = new SpeechSynthesisUtterance();
  if (event.targetType === 'entity') {
    msg.text = event.label;
  } else if (event.targetType === 'event') {
    msg.text = event.time;
  }
  if (msg) {
    window.speechSynthesis.speak(msg);
  }
}
const timeline = createTimeline('accessibilityAudio');
```
