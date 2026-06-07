# storage/email_repository.py

import csv
import json
import os

from datetime import datetime


EMAIL_FILE = "data/emails.csv"


def save_email(state):

    if not os.path.exists(EMAIL_FILE):

        with open(
            EMAIL_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                "id",

                "email_content",

                "summary",

                "sentiment",

                "intents",

                "entities",

                "validation_results",

                "api_results",

                "final_response",

                "created_at"
            ])

    next_id = 1

    with open(
        EMAIL_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        rows = list(
            csv.reader(file)
        )

        if len(rows) > 1:

            next_id = (
                len(rows)
            )

    with open(
        EMAIL_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            next_id,

            state["email_content"],

            state["analysis"].get(
                "summary"
            ),

            state["analysis"].get(
                "sentiment"
            ),

            json.dumps(
                state["analysis"].get(
                    "intents",
                    []
                )
            ),

            json.dumps(
                state["analysis"]
            ),

            json.dumps(
                state[
                    "validation_results"
                ]
            ),

            json.dumps(
                state[
                    "api_results"
                ]
            ),

            state["final_response"],

            datetime.now()
        ])

    return next_id