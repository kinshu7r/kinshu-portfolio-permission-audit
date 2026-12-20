# Portfolio Permission Audit

Filter sample links by explicit client approval, allowed uses and expiration.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Give an as_of date and intended use. Each output row has an ID, a strict approved boolean, an allowed uses list, and an optional expiration date (inclusive). ISO dates use YYYY-MM-DD. This tool relies on recorded permissions and cannot establish rights from a link.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "approved_ids": [
    "sample-a"
  ],
  "withheld": [
    {
      "id": "sample-b",
      "reason": "expired"
    },
    {
      "id": "sample-c",
      "reason": "permission_missing"
    },
    {
      "id": "sample-d",
      "reason": "use_not_approved"
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
