# SkillForge Architecture

## System Overview

SkillForge is a 4-layer skill lifecycle management platform:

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

## Layers

### 1. Capture Layer

Records agent-LLM interactions for evolution.

**Modules:**
- `capture/session_store.py` — Session creation, message recording
- `capture/proxy.py` — HTTP proxy for LLM call interception
- `capture/claw_adapter.py` — Auto-configuration for agents

**Data Model:**
```python
{
    "session_id": "sess_...",
    "agent_id": "agent_...",
    "created_at": "ISO8601",
    "messages": [
        {"role": "user|assistant", "content": "...", "timestamp": "ISO8601"}
    ]
}
```

### 2. Evolve Layer

Auto-generates skill proposals from sessions.

**Modules:**
- `evolve/skill_manager.py` — SKILL.md parsing and creation
- `evolve/pipeline/summarizer.py` — Session → trajectory
- `evolve/pipeline/aggregation.py` — Group sessions by skill
- `evolve/pipeline/execution.py` — Generate skill proposals
- `evolve/engines/workflow.py` — Fixed 3-stage pipeline
- `evolve/engines/agent.py` — OpenClaw-driven evolution

**Pipeline Stages:**
1. Summarize — Extract intent and approach from sessions
2. Aggregate — Group sessions by referenced skills
3. Execute — Generate SKILL.md proposals

### 3. Review Layer

Quality gate before publishing.

**Modules:**
- `review/validate.py` — SKILL.md format validation
- `review/evaluate.py` — 10-dimension evaluation
- `review/adversarial.py` — Adversarial review checklist
- `review/categorize.py` — Skill taxonomy

**Quality Modes:**
- `direct` — Skip review (for trusted users)
- `validated` — PRM + verifier scores required
- `reviewed` — Full adversarial review required (default)

### 4. Publish Layer

GitHub operations and documentation.

**Modules:**
- `publish/github.py` — Commit, PR, and branch operations
- `publish/readme.py` — README generation
- `publish/changelog.py` — CHANGELOG/DEVLOG management
- `publish/seo_geo.py` — SEO/GEO metadata

## Storage Layer

Pluggable storage abstraction supports multiple backends:

- `storage/local.py` — Filesystem (single-user)
- `storage/s3.py` — S3-compatible (team)
- `storage/oss.py` — Alibaba OSS (distributed)

**Data Organization:**
```
sessions/
  sess_001.json          # Session data
  sess_002.json
skills/
  skill_name.md          # SKILL.md files
  other_skill.md
manifests/
  2026-07-15.json        # Proposed skills
versions/
  skill_name/
    v1.0.0.json          # Skill history
    v1.0.1.json
```

## SKILL.md Format

Standard format used throughout SkillForge:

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

## Integration Points

### With OpenClaw

- `evolve/engines/agent.py` — Optional integration
- `evolve/engines/openclaw_runner.py` — Subprocess management
- Not required for core operation

### With Skill Foundry

- Quality gate (review layer) extracted from Skill Foundry
- GitHub publishing follows Skill Foundry conventions
- Compatible with existing skill_workshop tool

## Deployment Models

### Layer 1 — Light (Archive Sessions)

```
SkillClaw pipeline → existing session archive → drafts → Skill Foundry review
```

No proxy, no agent integration. Feed from ~/.openclaw/agents/main/sessions/.

### Layer 2 — Medium (CEO Agent Proxy)

```
CEO Agent → SkillClaw Proxy → sessions → evolve pipeline → drafts → review
```

Single proxy instance, real-world usage patterns.

### Layer 3 — Full (All Agents)

```
All Agents → Proxy(s) → Shared Storage → Evolve Server → review → publish
```

Multi-agent cross-pollination and continuous improvement.

## Testing Strategy

- **Unit tests** — Each module has isolated tests (conftest.py provides fixtures)
- **Integration tests** — Full pipeline end-to-end
- **TDD** — Failing test before implementation
- **Coverage** — Minimum 80% code coverage

Run: `pytest tests/ -v`
