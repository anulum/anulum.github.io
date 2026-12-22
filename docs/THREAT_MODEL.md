<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
anulum.github.io — Threat model
-->

# Threat model

## What is protected

- **The reservation.** Rights holders and crawlers read from this host that text and data mining is reserved.
- **The address.** Visitors of the host are sent to `anulum.li` and nowhere else.
- **The write access to `main`.** GitHub Pages publishes whatever `main` holds.

## Threats and answers

| Threat | Answer |
| --- | --- |
| A change removes the reservation or lets a listed crawler in | `tests/test_site.py` reads the published files as a crawler does and refuses the change. |
| The redirect leads to another host | The same test compares the refresh target, the canonical address and the link. |
| A script or a foreign resource enters the page | The page has none, and the test refuses any. |
| A workflow is changed upstream | Actions are pinned to commit hashes, and no workflow may write to the repository. |
| A tool of the checks is replaced | Python tools are installed from locked hashes; the other programs are compared with fixed SHA-256 sums. |
| A secret reaches the public history | GitHub secret scanning with push protection is switched on, and a hosted run reads every commit. |

## What remains

- A crawler can ignore `robots.txt` and the reservation. Both state a position; neither blocks access.
- GitHub serves the site without response headers of our own, so the reservation stands in files and in the page only.
- One person holds the publishing rights. See [MAINTAINERS.md](../MAINTAINERS.md).
- No independent security assessment has been made.
