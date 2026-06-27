from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


STRIDE = {
    "Spoofing": "Confirm strong authentication and service identity.",
    "Tampering": "Validate integrity controls, authorization, and change audit.",
    "Repudiation": "Confirm logs are complete, attributable, and retained.",
    "Information Disclosure": "Confirm encryption, minimization, and access control.",
    "Denial of Service": "Confirm rate limits, quotas, and graceful degradation.",
    "Elevation of Privilege": "Confirm least privilege and privilege-boundary tests.",
}


def generate_register(model: dict[str, Any]) -> list[dict[str, str]]:
    register: list[dict[str, str]] = []
    for flow in model.get("data_flows", []):
        source = flow.get("source", "unknown")
        destination = flow.get("destination", "unknown")
        data = flow.get("data", "unspecified data")
        boundary = flow.get("trust_boundary", "unspecified boundary")
        for category, mitigation in STRIDE.items():
            register.append({
                "flow": f"{source} -> {destination}",
                "data": str(data),
                "trust_boundary": str(boundary),
                "category": category,
                "review_question": f"How could {category.lower()} affect {data} moving from {source} to {destination}?",
                "default_mitigation": mitigation,
            })
    return register


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a STRIDE threat register from architecture JSON.")
    parser.add_argument("model", type=Path)
    args = parser.parse_args(argv)
    model = json.loads(args.model.read_text(encoding="utf-8"))
    print(json.dumps(generate_register(model), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
