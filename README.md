# Threat Model STRIDE CLI

Turn a small architecture JSON file into a STRIDE threat register and review checklist.

## Job Signal

This repository is designed to demonstrate readiness for: **application security analyst, security engineer, cybersecurity instructor**.

## Problem

Threat modeling is valuable in interviews because it shows structured reasoning across architecture, trust boundaries, and controls.

## What It Shows

- Model systems, components, data flows, and trust boundaries in JSON.
- Generate STRIDE prompts and default mitigations for each flow.
- Export a register that can seed issues, design reviews, or lessons.

## Quickstart

```bash
python -m pip install -e .
python -m unittest discover -s tests
python -m threat_model_stride examples/architecture.json
```

## Portfolio Talking Points

- I can turn ambiguous security work into repeatable workflows.
- I can write clear documentation for analysts, engineers, and learners.
- I can build safe, local-first examples that avoid real secrets and third-party targets.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Safety

This project is for defensive security, education, and local synthetic data only.
