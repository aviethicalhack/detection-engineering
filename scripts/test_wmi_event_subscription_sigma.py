import json
from pathlib import Path

DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "datasets"
    / "wmi_event_subscription_test_events.json"
)

DETECTED_EVENT_IDS = {19, 20, 21}


def detect_wmi_subscription(event):
    return event.get("EventID") in DETECTED_EVENT_IDS


def main():
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        events = json.load(file)

    passed = 0

    for event in events:
        actual = detect_wmi_subscription(event)
        expected = event["expected_detection"]

        if actual == expected:
            print(f"PASS: {event['test_id']}")
            passed += 1
        else:
            print(
                f"FAIL: {event['test_id']} "
                f"(Expected: {expected}, Actual: {actual})"
            )

    print(f"\nResults: {passed}/{len(events)} tests passed")

    if passed != len(events):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
