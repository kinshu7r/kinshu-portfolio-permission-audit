"""Filter sample links by explicit client approval, allowed uses and expiration."""
import argparse
import json
from pathlib import Path

from datetime import date


def run(data):
    today = date.fromisoformat(data["as_of"])
    deduped = set()
    approved = []
    withheld = []
    for sample in data["samples"]:
        code = sample["id"]
        if code in deduped or type(sample["approved"]) is not bool:
            raise ValueError("IDs must be unique and approvals must be boolean")
        deduped.add(code)
        expires = date.fromisoformat(sample["expires"]) if sample.get("expires") else None
        if not sample["approved"]:
            withheld.append({"id": code, "reason": "permission_missing"})
        elif data["use"] not in sample["uses"]:
            withheld.append({"id": code, "reason": "use_not_approved"})
        elif expires is not None and expires < today:
            withheld.append({"id": code, "reason": "expired"})
        else:
            approved.append(code)
    return {"approved_ids": approved, "withheld": withheld}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
