"""Audit motor_configuration.json for strict RFC-8259 JSON and electrical safety issues."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path


def audit_motor_config(path: str | Path) -> dict[str, object]:
    raw = Path(path).read_text(encoding="utf-8")
    strict_json = True
    warnings: list[str] = []

    try:
        data = json.loads(raw, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
    except ValueError as exc:
        strict_json = False
        warnings.append(f"Non-RFC-8259 JSON constant detected: {exc}")
        data = json.loads(raw)

    pc = data.get("position_controller", {})
    ps = data.get("powerstage", {})
    cc = data.get("current_controller", {})
    enc = data.get("encoder", {})

    for key in ("position_limit_upper", "position_limit_lower"):
        val = pc.get(key)
        if isinstance(val, float) and math.isinf(val):
            warnings.append(f"{key} is unbounded ({val})")

    if ps.get("undervoltage_threshold", 0) == 0:
        warnings.append("powerstage.undervoltage_threshold is 0.0 (undervoltage cutoff disabled)")
    if ps.get("overvoltage_threshold", 0) == 0:
        warnings.append("powerstage.overvoltage_threshold is 0.0 (overvoltage cutoff disabled)")
    if cc.get("i_limit", 0) <= 0:
        warnings.append("current_controller.i_limit must be > 0")
    if enc.get("cpr", 0) <= 0:
        warnings.append("encoder.cpr must be > 0")

    return {"file": str(path), "strict_rfc8259_json": strict_json, "warnings": warnings}


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    target = args[0] if args else "motor_configuration.json"
    report = audit_motor_config(target)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
