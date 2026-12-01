"""Run synthetic Subversive Agents demonstrations without external effects."""

import argparse
import json
from lab import DEMOS, load_fixture


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demo", nargs="?", choices=["all", *DEMOS], default="all")
    parser.add_argument("--json", action="store_true", help="Emit all results as one JSON object")
    args = parser.parse_args()
    selected = DEMOS if args.demo == "all" else {args.demo: DEMOS[args.demo]}
    results = {name: fn(load_fixture()) for name, fn in selected.items()}
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print("SUBVERSIVE AGENTS: synthetic workflow demonstrations")
        print("No model calls, network access, credentials, or live releases.\n")
        for name, result in results.items():
            print(name.upper())
            for key, value in result.items():
                print(f"  {key.replace('_', ' ')}: {value}")
            print()


if __name__ == "__main__":
    main()
