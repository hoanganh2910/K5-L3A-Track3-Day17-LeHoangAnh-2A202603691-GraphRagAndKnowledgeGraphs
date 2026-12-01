---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/architecture.html
title: Architecture
section: timeline-js
prev: graph-nexus-timeline-js-migration
next: graph-nexus-timeline-js-accessibility
links: graph-nexus-timeline-react-architecture
symbols: 
---
Plain JSReact

# Architecture

## Architecture

### Security

Nexus Timeline is a low-risk, highly secure JavaScript library that is unlikely to be affected by common security vulnerabilities:

- No native data transfers with remote servers or server-side dependencies.
- No user data tracking or persistent data on local storage.
- Runs entirely within the browser using standard JavaScript. It has no plug-in or extension requirements.
- Source modules are readable ES modules; release bundles may be minified.
- Nothing is added to the global scope, protecting its functions.
- Nexus Timeline does not pollute prototypes.
- New APIs and features are tested to prevent introduction of vulnerabilities.

Graph Nexus is implemented in dependency-free JavaScript ES modules and bundled with esbuild. The project tests its public APIs, rendering, and interactions before release.

There is no accepted standard scanner for malicious JavaScript code. Our JavaScript files are built using secure processes and hosted on secure web servers. We will never add malicious behaviors to our source code, and we are confident that third parties cannot hijack or compromise our downloads.

## Dependencies

If you use the optional React wrapper, install React 17 or newer:

```
npm install react graph-nexus
```

## TypeScript

Graph Nexus includes Timeline declarations in `src/graph-nexus.d.ts`. Types are available automatically from the `graph-nexus` package.
