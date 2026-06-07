# storage/audit_repository.py

import csv
import json
import os

from datetime import datetime


AUDIT_FILE = (
    "data/audit_logs.csv"
)


def create_audit_log(

    email_id,

    event_type,

    details

):

    if not os.path.exists(
        AUDIT_FILE
    ):

        with open(

            AUDIT_FILE,

            "w",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(
                file
            )

            writer.writerow([

                "id",

                "email_id",

                "event_type",

                "event_details",

                "created_at"
            ])

    next_id = 1

    with open(

        AUDIT_FILE,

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

        AUDIT_FILE,

        "a",

        newline="",

        encoding="utf-8"

    ) as file:

        writer = csv.writer(
            file
        )

        writer.writerow([

            next_id,

            email_id,

            event_type,

            json.dumps(
                details
            ),

            datetime.now()
        ])