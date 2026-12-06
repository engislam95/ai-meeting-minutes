
TEST_CASES = [
    {
        "name": "basic_action_items",
        "transcript": """
        Meeting topic: Website Launch.

        Ahmed will finish frontend development by Friday.
        Sara will prepare the testing plan before next Monday.

        We agreed to launch next Wednesday,
        provided that testing is successful.

        The team discussed performance issues on the homepage.
        """,
        "expected": {
            "topic": "Website Launch",
            "owners": ["Ahmed", "Sara"],
            "decisions_count": 1,
            "attendees": None,
        },
    },
    {
        "name": "missing_owner",
       "transcript": """
        Meeting topic: Database Migration.

        The team discussed migrating the database next month.
        Someone needs to prepare the migration checklist by Friday.
        """,
        "expected": {
            "topic": "Database Migration",
            "owners": [None],
            "decisions_count": 0,
            "attendees": None,
        },
    },
    {
        "name": "no_decisions",
        "transcript": """
        Meeting topic: Performance Review.

        The team discussed slow homepage loading.
        Ahmed will investigate the issue by Thursday.
        No decisions were made.
        """,
        "expected": {
            "topic": "Performance Review",
            "owners": ["Ahmed"],
            "decisions_count": 0,
            "attendees": None,
        },
    },
    {
        "name": "people_mentioned_not_attendees",
        "transcript": """
        Meeting topic: Project Update.

        Ahmed will update the frontend by Friday.
        Sara will prepare the report.

        The meeting discussed project progress.
        """,
        "expected": {
            "topic": "Project Update",
            "owners": ["Ahmed", "Sara"],
            "decisions_count": 0,
            "attendees": None,
        },
    },
    {
        "name": "multiple_discussion_topics",
        "transcript": """
        Meeting topic: Product Planning.

        The team discussed homepage performance,
        mobile responsiveness, and the upcoming release.

        We agreed to postpone the release until testing is complete.
        """,
        "expected": {
            "topic": "Product Planning",
            "owners": [],
            "decisions_count": 1,
            "attendees": None,
        },
    },
]
