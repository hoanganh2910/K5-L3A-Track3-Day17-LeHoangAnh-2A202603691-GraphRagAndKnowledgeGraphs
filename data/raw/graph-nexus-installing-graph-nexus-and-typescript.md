---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/installing/graph-nexus-and-typescript.html
title: Nexus and TypeScript
section: installing
prev: graph-nexus-installing-importing-graph-nexus
next: graph-nexus-installing-upgrading
links: 
symbols: 
---
# Nexus and TypeScript

## Introduction

Nexus supports the use of TypeScript. You can write your application in TypeScript to make use of features such as intellisense, compile-time type checking and context-sensitive API documentation.

TypeScript is a strongly typed, open source superset of JavaScript that is compiled to simple JavaScript and runs on any browser. It features type annotations that let you record contracts of functions and variables in a lightweight way. It lets you use existing JavaScript code, import other JavaScript libraries, and call TypeScript code from JavaScript.

We regularly test our definition files against the latest available TypeScript version.

The minimum version of TypeScript supported by Nexus is TypeScript 4.2. Older versions may function as well but they haven't been tested and are not officially supported.

## Using TypeScript with Nexus

When using JavaScript libraries (such as Nexus) with TypeScript, it’s useful to have the type definitions for each library. Nexus comes with detailed type definitions that are updated every time there's a change to the Nexus API. Including these definitions in your project makes coding in TypeScript much easier.

The easiest way to include the TypeScript files is by installing Nexus as a package. This makes the TypeScript definitions available in your code automatically.

For examples of how to import Nexus as a package using the npm package manager, see the 'Using Nexus...' tutorials in the Installing Nexus section of our documentation.

## Using Nexus type definitions

You can use Nexus normally and TypeScript will provide type checking of your application code using the Nexus type definitions.

You can also import types from the Nexus package to help you develop more complex TypeScript applications. For example, to import Nexus along with the `Chart` and `TimeBar` types, you can use the following import pattern:

```
import GraphNexus, { Chart, TimeBar } from 'graph-nexus';
```

If you're using many types, it might be more convenient to access them by a namespace. For example:

```
import GraphNexus, * as kl from 'graph-nexus';
```
