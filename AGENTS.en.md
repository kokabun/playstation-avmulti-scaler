# AGENTS.md — English Translation

[日本語（正本）](AGENTS.md)

This file defines shared rules for humans and AI agents working in this repository. The Japanese version is authoritative.

## Project purpose

Develop hardware and FPGA logic that accepts Sony PlayStation 1 / 2 / 3 AV MULTI video and digitizes, processes, and outputs progressive video with low latency. Rev.0 primarily targets PS1 RGB, the TVP7002PZP, a socketed Tang Nano 9K, an RGB888 internal pipeline, 240p Line2x, 480i Bob, and VGA output through an RGB565 resistor DAC.

## Language and documentation

- Japanese documents are authoritative, and `README.md` is written in Japanese.
- Japanese documents provide navigable links to related material and English translations.
- When practical, place an English translation beside its source as `<name>.en.md`.
- Japanese files link to English at the top; English files link back to Japanese.
- If translations conflict, the Japanese version takes precedence.
- Do not unnecessarily translate identifiers, part numbers, signal names, standard names, or tool-required literals.
- Create new documentation in Japanese first. A missing translation does not block the Japanese document.
- When substantially updating an English-only document, also create or migrate to an authoritative Japanese version.

## Design principles

- Do not guess unverified component values, LDOs, oscillators, FPGA pins, or AV MULTI pin functions.
- Mark unresolved items, assumptions, and measurements explicitly.
- Prefer primary sources and record URL, document number, revision, and relevant page or section for finalized decisions.
- Cross-check community references with primary sources or measurements.
- Independently verify connector orientation, pin numbers, voltage levels, and power rails before connection or manufacture.
- Rev.0 prioritizes observability, replaceable parts, fault isolation, and reproducible bring-up over compactness.
- Keep future concepts separate from committed Rev.0 scope.

## Verification

- Hardware: check ERC/DRC, footprints, connector orientation, PowerPAD, rail current, thermals, decoupling, and test points.
- FPGA: check simulation, clock domains, reset, line/field classification, and safe signal-loss behavior.
- BOM: check MPN, value, tolerance, rating, package, availability, alternatives, and evidence.
- Documentation: check translation links and significant inconsistencies.
- Do not commit generated outputs, backups, or tool-specific temporary files.

## Commit rules

Commit messages follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

```text
<type>[optional scope][optional !]: <description>

[optional body]

[optional footer(s)]
```

Common types are `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, and `chore`.

- Keep each commit to one logical, reviewable, reversible change.
- Mark breaking changes with `!` or a `BREAKING CHANGE:` footer.
- Record issue relationships in footers where relevant.
- Perform checks relevant to the change before committing.

## Git practices

- Use the GitHub `noreply` address rather than a personal email address.
- Do not delete, overwrite, rebase, or reset user changes without an explicit request.
- Obtain explicit approval before rewriting history or force pushing.
- Do not commit credentials, order information, personal information, or confidential material.

