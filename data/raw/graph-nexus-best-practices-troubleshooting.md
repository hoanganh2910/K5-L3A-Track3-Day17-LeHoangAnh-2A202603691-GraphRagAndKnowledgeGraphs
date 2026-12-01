---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/best-practices/troubleshooting.html
title: Troubleshooting
section: best-practices
prev: graph-nexus-best-practices-resizing-components
next: graph-nexus-integrations-angular-reference
links: graph-nexus-api
symbols: Chart.expand, Chart.layout, Chart.merge, GraphNexus.info, GraphNexus.setSize
---
# Troubleshooting

## General troubleshooting tips

Before contacting Nexus Support about an issue, you may want to consider the following:-
- What version of Nexus are you using? Is it the latest?
- Are you running in WebGL or Canvas mode?

You can find the answers to these questions using the GraphNexus.info() function, and it's worth having this information to hand if you do contact Support.

## How can I stop Nexus being blurry?

If you change the size of the Nexus component, you should use the GraphNexus.setSize function. Do not set the width/height of the component yourself via the DOM or jQuery, because otherwise the component will not be scaled correctly.

## My chart has gone blank - what might be causing this?

Most often the container has no size. The chart fills its container element, so give the container an explicit height (for example in CSS) and use GraphNexus.setSize() if you resize it from code. Also check the developer tools console for errors, and call `GraphNexus.info()` to confirm which version and rendering mode are in use.

## Why do my SVG icons fail to load in some browsers?

If some browsers fail to load your SVG icons while others work correctly, it's likely a browser issue. One of the causes might be the size of the SVG file. To improve cross-browser compatibility, set the `width` and `height` attributes in your SVG files or optimise the size of your SVG using an optimiser such as SVGO.

## General browser issues

### JavaScript disabled

If Nexus won't load, make sure that JavaScript is enabled in your browser settings.

## Firefox

### Firefox on Windows

If you turn on hardware acceleration, font rendering in HTML5 Canvas may look blurred. To fix this, turn it off:

- Click on the Firefox Application Menu icon and click on Settings.
- Navigate to the General tab and scroll to the Performance section.
- Uncheck Use recommended performance settings. Additional settings will appear.
- Uncheck Use hardware acceleration when available.

### Firefox and context menus

You can configure Firefox to prevent JavaScript overriding standard context menus.

To do this, you need to ask your users to disable the right-click in the Configuration page.

- In address bar, type `about:config` and press Enter. When prompted, confirm that you wish to continue to change advanced configuration preferences.
- Navigate to the Search bar and start typing `dom.event.contextmenu.enabled`.
- Once the contextmenu event appears in the list, toggle it to to "false".

## How do I stop nodes moving around when I add data?

You can do this is using the chart.expand() function with the `fix` option set to 'adaptive' (default option), which adds new items to the chart and then lays them out while keeping existing nodes fixed.

For the organic layout, an alternative approach is to use chart.merge() and then in the promise apply chart.layout() with the `mode` option set to 'adaptive' - this will adjust the position of existing nodes slightly to make space for the new nodes.
