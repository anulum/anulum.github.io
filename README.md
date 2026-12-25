<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
anulum.github.io — Overview
-->

# anulum.github.io

[![CI](https://github.com/anulum/anulum.github.io/actions/workflows/hooks.yml/badge.svg?branch=main)](https://github.com/anulum/anulum.github.io/actions/workflows/hooks.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/anulum/anulum.github.io/badge)](https://scorecard.dev/viewer/?uri=github.com/anulum/anulum.github.io)

Root GitHub Pages site of the `anulum` account. The site consists of the host-wide
`robots.txt`, the TDM Reservation Protocol file `/.well-known/tdmrep.json`
and a redirect to [anulum.li](https://anulum.li/). Project documentation sites
stay in their own repositories and are served beneath this host.

## Checks and contact

`tests/test_site.py` reads the published files as a crawler and a browser do. The
commit hooks and the hosted runs repeat it with the other checks; see
[CONTRIBUTING.md](CONTRIBUTING.md). Corrections go through an issue, security
concerns through [SECURITY.md](SECURITY.md).

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-10-20. Requests for permission: contact the
rightsholder through the contact listed in this repository.
