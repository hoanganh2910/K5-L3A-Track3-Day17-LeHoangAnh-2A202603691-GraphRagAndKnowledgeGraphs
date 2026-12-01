---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/basics/architecture.html
title: Architecture
section: basics
prev: graph-nexus-installing-using-graph-nexus-with-plain-javascript
next: graph-nexus-basics-chart-basics
links: graph-nexus-about-security, graph-nexus-integrations-third-party-libraries, graph-nexus-integrations-webgl
symbols: 
---
# Architecture

Nexus architecture is simple, secure and scalable. It doesn't require dedicated visualisation servers or additional security measures.

The core of the Nexus architecture is made of a Nexus component and a JavaScript controller.

Once you deploy the component to a web server and embed it on a web page, it sends function calls to the controller and receives events back from it. You can customise the controller to trigger the events your users expect when they're working with charts.

Here's how Nexus architecture fits together:

## Compatibility

Nexus is entirely self-contained and can be hosted on any web server. Assets such as icons and images can also be hosted on your server.

## Security

Nexus doesn't extend any base JavaScript prototypes, define global variables, or depend on any third party libraries. The only features requiring third-party plugins are optional to use. See our Third Party Libraries documentation for details.

There is no link maintained between Nexus and any remote server. You can safely include Nexus behind security defences without having to configure and manage access. Read more in our Security documentation.

## Rendering graphics

Nexus supports:

- WebGL (default)
- HTML5 Canvas
