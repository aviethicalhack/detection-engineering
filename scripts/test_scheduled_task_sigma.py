
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "datasets" / "scheduled_task_test_events.json"


def matches_rule(event):
    return str(event.get("EventID")) == "4698"


def main():
    with DATASET.open("r", encoding="utf-8-sig") as file:
        events = json.load(file)

    passed = 0

    for event in events:
        actual = matches_rule(event)
        expected = event["expected_match"]

        success = actual == expected

        if success:
            passed += 1

        status = "PASS" if success else "FAIL"

        print(
            f"{status} | {event['test_id']} | "
            f"{event['description']} | "
            f"Expected: {expected} | Actual: {actual}"
        )

    print(f"\nResults: {passed}/{len(events)} tests passed")

    if passed != len(events):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
