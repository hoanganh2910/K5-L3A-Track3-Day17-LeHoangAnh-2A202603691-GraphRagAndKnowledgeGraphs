---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/best-practices/obfuscation-requirements.html
title: Obfuscation Requirements
section: best-practices
prev: graph-nexus-best-practices-image-formats
next: graph-nexus-best-practices-resizing-components
links: 
symbols: 
---
# Obfuscation Requirements

## Obscuring Nexus source code

Nexus source code must be obscured within your application. To prevent it being accessed or reused by third parties you need to:

- Exclude the words 'Nexus' or 'Graph Nexus' from any folder or path names.
- Combine the Nexus files with the source code from your application, so that Nexus is not available as a separate file. We recommend using Terser with any of the following bundlers (any tool which achieves the results listed is acceptable):

- Webpack
- Parcel
- Rollup
- Remove the copyright notice (this is usually a minification step).
- Ensure you are not deploying source maps of your source code to your end users.
- Fully integrate Nexus into your product. We don't allow direct exposure of the Nexus API to end users via your own API ‘wrapper’.

## Before deployment

Before you deploy your code, you also need to check that:

- The words 'Nexus' or 'Graph Nexus' aren’t in any folder or path names.
- The final file containing Nexus is at least 20% larger than the original Nexus library file.
- There are no Graph Nexus copyright notices in your deployed code bundles.
