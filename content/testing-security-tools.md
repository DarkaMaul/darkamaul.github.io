---
title: "What 43 workflows taught me about testing security tools"
description: "A rare feature in a test corpus can matter to some of the most widely used projects."
date: 2026-12-13
author: Alexis Challande
---

When we tested [zizmor](https://github.com/zizmorcore/zizmor) against 41,253 GitHub Actions workflows, only 43 used YAML anchors. It would have been easy to dismiss a feature that showed up in roughly one workflow out of a thousand. Then we looked at the projects using it. They included Bitcoin Core, PHP and OpenSSL.

An anchor lets a workflow author define a value once and refer to it elsewhere. For someone reviewing a workflow, a reference is a prompt to go and read the original value. A static analyzer has to make that connection too. If it misses the reference, the analysis can look complete while leaving out some of the configuration.

## What goes into the test set?

The 41,253 files came from 6,612 repositories that used GitHub Actions among the 10,000 most-starred repositories created between 2022 and 2025. That selection helped us find out how popular projects used the feature. It also limits what we can conclude. The fraction of workflows using anchors in this sample says little about a company’s private workflows.

A similar question came up in my [doctoral research](https://blog.quarkslab.com/commit-level-vulnerability-dataset.html). We could collect thousands of vulnerability identifiers, but to evaluate patch detection we needed something more specific. We needed a version that contained the bug and a version with the fix. We found fixing commits for 1,359 vulnerabilities.

## Keep the unusual cases

For a tool that checks workflows, I’d keep two sets of tests. One would track the mix of files people actually write. The other would deliberately overrepresent cases that are easy to miss. I’d report the results separately.

The first tells maintainers how often their users might run into a problem. The second tells them whether a change has quietly broken a feature that a few important projects rely on. A single percentage can hide that distinction.

[Read the full study on the Trail of Bits blog](https://blog.trailofbits.com/2026/05/22/we-hardened-zizmors-github-actions-static-analyzer/).
