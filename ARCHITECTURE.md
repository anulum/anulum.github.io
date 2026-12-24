<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
anulum.github.io — Architecture
-->

# Architecture

GitHub Pages serves this repository at the root of `https://anulum.github.io`. It is written by hand, has no build step and publishes no package. `pyproject.toml` only configures the checks.

## What is served

| File | Purpose | Read by |
| --- | --- | --- |
| `index.html` | Sends a visitor to `anulum.li`, carries the reservation as a meta tag and asks search engines not to list it | Browsers, search engines |
| `robots.txt` | Refuses the listed crawlers on the whole host and admits all others | Crawlers |
| `.well-known/tdmrep.json` | Reserves text and data mining for the whole host | Crawlers that follow the TDM Reservation Protocol of a W3C Community Group |
| `.nojekyll` | Makes GitHub publish the directory that begins with a dot | GitHub Pages |

GitHub publishes the other files of the repository as well. A visitor needs none of them.

## Why it is a repository of its own

A crawler looks for `robots.txt` and `/.well-known/` at the root of a host only. The documentation sites of the projects lie beneath this host, one path for each repository, and cannot carry these files for the host. So one repository holds them for all.

```text
https://anulum.github.io/                 this repository
https://anulum.github.io/<project>/       the Pages site of that project,
                                          or a redirect to its own domain
```

## Rules

- **One target.** The refresh, the canonical address and the link lead to `anulum.li`. Every other link stays on this host.
- **Nothing is loaded.** The page has no script, style sheet, image or form.
- **The page is not listed.** It is a redirect, so search engines are asked to leave it out and to list `anulum.li`.
- **The reservation covers the whole host.** The page and the protocol file state it; `robots.txt` refuses the listed crawlers on every path.
- **A project site stays with its project.** Its pages, its build and its corrections belong there.

`tests/test_site.py` holds these rules by reading the files as a browser and a crawler do. It runs with every commit and in the hosted hooks run.

## Limits

A project site with its own domain is not on this host, and nothing here applies to it. It needs its own `robots.txt` and its own reservation file.

GitHub sends the response headers; this repository cannot set any. The reservation therefore stands in files and in the page only. The [threat model](docs/THREAT_MODEL.md) says what follows from that.
