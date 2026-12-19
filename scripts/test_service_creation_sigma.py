import json
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "datasets"
    / "service_creation_test_events.json"
)

def detect_service_creation(event):
    """Simulate the Sigma Event ID matching condition."""
    return event.get("EventID") == 7045


def main():
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        events = json.load(file)

    passed = 0
    failed = 0

    for event in events:
        actual = detect_service_creation(event)
        expected = event["expected_detection"]

        if actual == expected:
            print(f"PASS: {event['test_id']} - {event['description']}")
            passed += 1
        else:
            print(
                f"FAIL: {event['test_id']} - {event['description']} "
                f"(Expected: {expected}, Actual: {actual})"
            )
            failed += 1

    print("\nTest Summary")
    print(f"Total: {len(events)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
