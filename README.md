# SkillForge

Skill lifecycle management platform combining SkillClaw (capture/evolution) with Skill Foundry (quality gate/publishing).

## Features

- **Capture Layer** — Intercept and record agent-LLM interactions via proxy
- **Evolve Engine** — Auto-generate skill proposals from session data
- **Quality Gate** — 10-dimension evaluation with adversarial review
- **Publish Layer** — GitHub operations with SEO/GEO optimization

## Installation

```bash
pip install skillforge
```

## Quick Start

```bash
# Initialize config
skillforge config init

# Start capturing sessions
skillforge capture start --proxy-port 8000

# Evolve skills from sessions
skillforge evolve pipeline

# Review proposals
skillforge review list

# Publish approved skills
skillforge publish github
```

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for detailed system design.

## License

MIT - See LICENSE file
