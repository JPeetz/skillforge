# SkillForge Architecture

## Four-Layer Pipeline

1. **Capture Layer** - API Proxy intercepts agent LLM calls
2. **Evolve Engine** - Transforms sessions into skill proposals (summarize→aggregate→execute)
3. **Review Layer** - Applies quality gates (10-dimension evaluation)
4. **Publish Layer** - Handles GitHub operations and documentation

## Storage Abstraction

- Local filesystem (default)
- S3 compatible
- Alibaba OSS

## Integration Layers

- **Layer 1 (Light)**: Archive session processing, no proxy
- **Layer 2 (Medium)**: CEO agent proxy with quality gates
- **Layer 3 (Full)**: All-agent feedback loop
