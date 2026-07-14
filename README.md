# SkillForge

A framework for creating, evolving, reviewing, and publishing reusable AI agent skills.

## Overview

SkillForge provides a comprehensive system for managing the full lifecycle of reusable skills that can be integrated into AI agent systems. From initial skill capture through evolution, review, and publication, SkillForge streamlines the process of building and maintaining a skill library.

### Key Features

- **Skill Capture**: Define and structure new skills with clear specifications
- **Evolution**: Automatically improve and refine skills over time
- **Review**: Collaborative review and validation of skills
- **Publishing**: Distribute skills to various storage backends (S3, OSS, local)
- **Storage Abstraction**: Unified interface for multiple storage providers

## Quick Start

### Installation

```bash
pip install skillforge
```

### Basic Usage

```python
from skillforge import SkillForge

# Initialize the system
forge = SkillForge()

# Create a new skill
skill = forge.capture.create_skill(
    name="my-skill",
    description="A custom skill",
    executor="python"
)

# Evolve the skill
evolved = forge.evolve.improve(skill)

# Review the skill
review = forge.review.validate(evolved)

# Publish the skill
forge.publish.upload(review)
```

### Command Line Interface

```bash
# Create a new skill
skillforge create skill --name my-skill

# Evolve an existing skill
skillforge evolve run --skill-id my-skill

# Review a skill
skillforge review validate --skill-id my-skill

# Publish a skill
skillforge publish upload --skill-id my-skill
```

## Project Structure

- **skillforge/capture**: Skill definition and capture
- **skillforge/evolve**: Skill evolution and improvement engines
- **skillforge/review**: Skill validation and review
- **skillforge/publish**: Skill distribution and publishing
- **skillforge/storage**: Storage backend abstraction
- **tests/**: Test suite
- **docs/**: Documentation

## Requirements

- Python 3.10+
- See `pyproject.toml` for full dependency list

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please see CONTRIBUTING.md for guidelines.
