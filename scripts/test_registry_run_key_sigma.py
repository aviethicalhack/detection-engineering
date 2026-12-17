import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "datasets" / "registry_run_key_test_events.json"


def matches_rule(event):
    if str(event.get("EventID")) != "13":
        return False

    target_object = event.get("TargetObject", "").lower()

    run_key_paths = (
        r"\software\microsoft\windows\currentversion\run",
        r"\software\microsoft\windows\currentversion\runonce",
    )

    return any(
        path + "\\" in target_object
        for path in run_key_paths
    )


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
        print(f"{status} | {event['test_id']} | {event['description']}")

    print(f"\nResults: {passed}/{len(events)} tests passed")

    if passed != len(events):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
