---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/installing/importing-graph-nexus.html
title: Importing Nexus
section: installing
prev: graph-nexus-installing-installing-graph-nexus
next: graph-nexus-installing-graph-nexus-and-typescript
links: 
symbols: 
---
# Importing Nexus

## Introduction

Once you've installed Nexus as a package, you can include it in your project just like other Javascript libraries. Nexus supports the two main types of module loaders (ES6 modules and CommonJS/UMD modules) by including two separate bundles.

## Import using ES6 imports

Import Nexus using the `'graph-nexus'` module specifier:

```
import GraphNexus from 'graph-nexus';
```

## Import using CommonJS/UMD

Require Nexus using the `'graph-nexus/umd'` module specifier or its alias `'graph-nexus'`:

```
const GraphNexus = require('graph-nexus');
```

For backwards compatibility and for use in `script` tags, this CommonJS/UMD module also sets a `GraphNexus` global variable where ever its used. For example:

```
require('graph-nexus');

// Access Nexus via the global variable
GraphNexus.create(...)
```
