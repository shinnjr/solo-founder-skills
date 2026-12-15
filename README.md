# solo-founder-skills

Seven operational `SKILL.md` agent playbooks extracted from daily autonomous shipping workflows, bundled with a zero-dependency validator and local skill installer (`skill-pack`).

## Included Skills (`skills/*/SKILL.md`)

1. **`scope`**: Idea-to-product scoping engine (recon first, pre-mortem, single approval gate on high-impact product calls).
2. **`verify`**: Evidence-first shipping verification (`lint`, live HTTP/container truth, independent cold critic review, clean git hygiene).
3. **`ui-craft`**: Anti-AI-slop design rules, surface modes, WCAG AA contrast floor, desktop/mobile visual verification.
4. **`debug`**: Root-cause-before-edit debugging protocol with a two-strike architectural reset rule.
5. **`venture-lab`**: Multi-source data opportunity validator with pre-flight demand checks and three-seat red-team council.
6. **`three-click-money-pass`**: Simplifying cluttered dashboards into 2-to-3-click self-serve conversion flows.
7. **`partner-outreach`**: Single-brand creator outreach playbook with live sandbox checks and human-tone guidelines.

## Quick Start

```bash
git clone https://github.com/shinnjr/solo-founder-skills.git
cd solo-founder-skills
PYTHONPATH=src python3 -m skill_pack.cli validate
PYTHONPATH=src python3 -m skill_pack.cli install --target /tmp/my-agent-skills --dry-run
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

All Rights Reserved (Source-Available, View-Only). See [LICENSE](LICENSE).
