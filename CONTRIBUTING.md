<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
anulum.github.io — Contributing
-->

# Contributing

Open an issue before a larger change. The crawler list and the reservation state a legal position; a proposal to change them needs its reason and its source. [ARCHITECTURE.md](ARCHITECTURE.md) says what each published file is for.

The commit hooks check the published files, form, spelling, links, types, licences and secrets. The development container in `.devcontainer/` holds all they need; on Linux with Python 3.12 and ShellCheck they also run directly:

    tools/install_check_tools.sh
    .venv/bin/pre-commit install
    .venv/bin/pre-commit run --all-files

A commit subject follows Conventional Commits, for example `fix(site): correct the canonical address`.

Contributions are accepted under the licence of this repository, AGPL-3.0-or-later. Name the origin and licence of any material you did not write.
