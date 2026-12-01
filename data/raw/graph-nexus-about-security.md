---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/about/security.html
title: Security
section: about
prev: graph-nexus-about-performance
next: graph-nexus-timeline-js-docs
links: graph-nexus-best-practices-obfuscation-requirements
symbols: 
---
# Security

Web application developers are serious about security. They work hard to maintain secure environments and minimize the risk of attack. But there are still security violations, and without due diligence it’s possible to expose serious vulnerabilities. For more information, see the Open Web Application Security Project’s (OWASP) Ten Most Critical Web Application Security Risks.

## Nexus Is Inherently Secure

 Nexus is a low-risk, highly secure JavaScript library. It is unlikely to be affected by common security vulnerabilities because:

- There are no third-party dependencies in the core library. Nexus code was written by the Graph Nexus team.*
- Nexus does not natively send data to remote servers or depend on server-side components.
- Internal data structures are not available through the global scope or public interface.
- Nexus does not track user data or persist data in any form of local storage.
- Source code is obfuscated and minified before distribution, so it’s difficult for malicious agents to hijack.
- Nexus runs wholly within the browser using standard JavaScript. Browsers are frequently patched to reduce the likelihood of security breaches.

In addition, new APIs and features are carefully examined to make sure they do not introduce security liabilities. Nexus is a closed-source product - every line of code is reviewed by multiple expert developers and tested thoroughly by our experienced QA team.

 * Using map mode requires importing Leaflet as a third-party plugin. Using PDF chart export requires importing PDFKit and optionally SVG-to-PDFKit as third-party plugins.

## Automated Tooling

Nexus source code is developed and built with an automated toolchain which uses a linter (eslint, including a Static Analysis / SAST step). This helps to identify potential security vulnerabilities and ensure consistency and quality across the codebase. Our tools are configured according to modern best practice guidelines.

If our automated tooling identifies a vulnerability, we review it internally and deal with it before release.

There is no accepted standard scanner for malicious JavaScript code. Our JavaScript files are built using secure processes and hosted on secure web servers. We will never add malicious behaviours to our source code, and we are confident that third parties cannot hijack or compromise our downloads.

## Policy Review

We review this policy every six months, in line with the latest recommendations for web application security.
