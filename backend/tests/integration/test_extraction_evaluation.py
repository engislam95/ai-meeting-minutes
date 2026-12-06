
from app.providers.generation.ollama_provider import OllamaProvider
from app.schemas.meeting_extraction import MeetingExtraction
from tests.integration.test_extraction_cases import TEST_CASES

provider = OllamaProvider()

results = []

for case in TEST_CASES:
    print(f"\n{'=' * 60}")
    print(f"Test: {case['name']}")
    print("=" * 60)

    try:
        raw_result = provider.extract(case["transcript"])
        extraction = MeetingExtraction.model_validate_json(raw_result)

        expected = case["expected"]

        actual_owners = [
            item.owner for item in extraction.action_items
        ]

        checks = {
            "topic": (
                extraction.topic.casefold() == expected["topic"].casefold()
                if extraction.topic else False
            ),
            "owners": actual_owners == expected["owners"],
            "decisions_count": (
                len(extraction.decisions) == expected["decisions_count"]
            ),
            "attendees": extraction.attendees == expected["attendees"],
        }

        passed = all(checks.values())

        results.append({
            "name": case["name"],
            "passed": passed,
            "checks": checks,
        })

        for check, success in checks.items():
            status = "PASS" if success else "FAIL"
            print(f"{status}: {check}")

        print("\nExtracted information:")
        print(extraction.model_dump_json(indent=2))

    except Exception as error:
        print(f"ERROR: {error}")

        results.append({
            "name": case["name"],
            "passed": False,
            "checks": {},
        })


print(f"\n{'=' * 60}")
print("EVALUATION SUMMARY")
print("=" * 60)

for result in results:
    status = "PASS" if result["passed"] else "FAIL"
    print(f"{status}: {result['name']}")

total = len(results)
passed = sum(result["passed"] for result in results)

print(f"\nPassed: {passed}/{total}")
print(f"Failed: {total - passed}/{total}")
print(f"Success rate: {passed / total * 100:.1f}%")
