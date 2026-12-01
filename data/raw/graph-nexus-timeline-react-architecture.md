---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/react/architecture.html
title: Architecture
section: timeline-react
prev: graph-nexus-timeline-react-migration
next: graph-nexus-timeline-react-accessibility
links: graph-nexus-timeline-js-architecture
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

Graph Nexus is implemented in dependency-free JavaScript ES modules and bundled with esbuild. The React wrapper is a small optional integration.

There is no accepted standard scanner for malicious JavaScript code. Our JavaScript files are built using secure processes and hosted on secure web servers. We will never add malicious behaviors to our source code, and we are confident that third parties cannot hijack or compromise our downloads.

## Dependencies

The optional Timeline wrapper supports React 17 or newer:

```
npm install react graph-nexus
```

## TypeScript

Graph Nexus includes Timeline declarations in `src/graph-nexus.d.ts`. Types are available from `graph-nexus`.
