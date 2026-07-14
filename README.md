# SkillForge

Unified skill lifecycle management platform combining session capture, evolution, quality gates, and GitHub publishing for AI agents.

SkillForge automates the complete skill lifecycle: from capturing agent-LLM interactions, through intelligent skill evolution, quality review, to GitHub publication. Built for teams scaling AI agent capabilities.

## Features

- **Session Capture** — Intercept and store agent-LLM interactions via HTTP proxy or direct API
- **Skill Evolution** — Auto-generate skill proposals from sessions using 3-stage pipeline (summarize → aggregate → execute)
- **Quality Gates** — Multi-mode review system with 10-dimension evaluation and adversarial checking
- **GitHub Integration** — Automated commit, PR creation, README generation, and changelog management
- **Pluggable Storage** — Local filesystem, S3, or Alibaba OSS backends
- **OpenClaw Integration** — Optional agent-driven evolution for continuous improvement
- **Skill Taxonomy** — Automatic skill categorization and versioning

## Architecture

SkillForge implements a 4-layer architecture:

```
┌─────────────────────────────────────────────────────────┐
│              SkillForge Platform                         │
├───────────┬──────────────┬─────────────┬────────────────┤
│ Capture   │ Evolve       │ Review      │ Publish        │
├───────────┼──────────────┼─────────────┼────────────────┤
│ Sessions  │ Pipeline     │ Validation  │ GitHub Ops     │
│ Proxy     │ Engines      │ Evaluation  │ README Gen     │
│ Adapter   │ Skill Manager│ Adversarial │ Changelog      │
└───────────┴──────────────┴─────────────┴────────────────┘
         │           │            │             │
         └───────────┴────────────┴─────────────┘
              Storage Abstraction Layer
         (Local FS / S3 / Alibaba OSS)
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for detailed layer descriptions.

## Installation

```bash
pip install skillforge
```

## Quick Start

```bash
# Initialize a new SkillForge project
skillforge init

# Configure storage backend
skillforge config set storage.backend local

# Capture a session (via proxy or direct)
skillforge capture --session-id sess_001

# Run evolution pipeline
skillforge evolve --sessions-path ./sessions

# Review generated skills
skillforge review --mode validated

# Publish to GitHub
skillforge publish --commit-msg "Add new skills"
```

## Configuration

SkillForge uses YAML configuration files. Default location: `~/.skillforge/config.yaml`

```yaml
storage:
  backend: local  # local, s3, oss
  local:
    path: ./skills_data

capture:
  proxy:
    enabled: false
    host: 127.0.0.1
    port: 8000

evolve:
  pipeline:
    stages: 3  # summarize, aggregate, execute
    timeout: 300

review:
  mode: reviewed  # direct, validated, reviewed
  evaluation_dimensions: 10

publish:
  github:
    enabled: false
    repo: your-org/your-repo
    token_env: GITHUB_TOKEN
```

## Usage Modes

### Layer 1: Light (Archive Processing)

Process existing session archives without proxy:

```bash
skillforge evolve --sessions-path ~/.openclaw/agents/main/sessions/
```

**Best for:** Retroactive skill extraction from existing logs.

### Layer 2: Medium (Single Agent Proxy)

Capture CEO agent interactions in real-time:

```bash
skillforge proxy start --port 8000
# Route agent LLM calls through http://127.0.0.1:8000
skillforge evolve --continuous
```

**Best for:** Single high-value agent with quality gates.

### Layer 3: Full (Multi-Agent Network)

Deploy across all agents with shared storage:

```bash
skillforge proxy start --port 8000 --storage s3
# All agents route through proxy → S3 → Evolve Server
skillforge evolve --watch  # Watch for new sessions
skillforge review --auto-approve
skillforge publish --continuous
```

**Best for:** Organization-wide skill sharing and continuous improvement.

## CLI Commands

```
skillforge init              Initialize new project
skillforge config COMMAND    Manage configuration
skillforge capture COMMAND   Record sessions
skillforge evolve COMMAND    Generate skill proposals
skillforge review COMMAND    Quality gate and evaluate
skillforge publish COMMAND   GitHub operations
skillforge proxy COMMAND     Start HTTP proxy
skillforge version           Show version
```

Run `skillforge COMMAND --help` for detailed options.

## SKILL.md Format

Skills are documented in standardized SKILL.md format:

```yaml
---
name: skill_name
description: What this skill does
type: utility|analysis|integration|workflow|custom
version: 1.0.0
parameters:
  - name: param_name
    type: string|number|boolean
    description: Parameter description
---

# Skill Name

Markdown documentation for the skill.

## Usage

Examples and usage documentation.
```

## Integration with OpenClaw

Optional integration for agent-driven evolution:

1. Configure OpenClaw path in `config.yaml`
2. Enable agent mode: `skillforge config set evolve.agent.enabled true`
3. OpenClaw Agent analyzes sessions and generates proposals
4. Not required for core SkillForge operation

## Testing

Run the full test suite with:

```bash
pytest tests/ -v
```

Test coverage required: minimum 80%

**Test categories:**
- Unit tests — Individual module functionality
- Integration tests — Full pipeline end-to-end
- TDD — Failing test before implementation

## Storage Backends

### Local Filesystem (Default)

```yaml
storage:
  backend: local
  local:
    path: ./skills_data
```

Single-user development and testing.

### S3 Compatible

```yaml
storage:
  backend: s3
  s3:
    bucket: my-skills-bucket
    region: us-east-1
    endpoint: https://s3.amazonaws.com
```

Team collaboration with AWS S3.

### Alibaba OSS

```yaml
storage:
  backend: oss
  oss:
    bucket: my-skills-bucket
    endpoint: oss-cn-hangzhou.aliyuncs.com
    region: cn-hangzhou
```

Distributed storage for global deployments.

## Data Organization

SkillForge organizes data in a standard directory structure:

```
skills_data/
  sessions/
    sess_001.json          # Raw session data
    sess_002.json
  skills/
    skill_name.md          # Generated SKILL.md files
    other_skill.md
  manifests/
    2026-07-15.json        # Daily skill proposals
  versions/
    skill_name/
      v1.0.0.json          # Version history
      v1.0.1.json
```

## Contributing

Contributions are welcome! Please:

1. Write tests first (TDD)
2. Maintain 80%+ code coverage
3. Follow existing code style
4. Document new features in docs/

## License

MIT

## Support

For issues, questions, or contributions, please visit the project repository.
