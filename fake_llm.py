# fake_llm.py

import json


class FakeResponse:

    def __init__(self, content):

        self.content = content


class FakeLLM:

    def invoke(self, prompt):

        if "banking email analyst" in prompt.lower():

            response = {

                "summary":
                    "Customer requests account balance and statement",

                "sentiment":
                    "NEUTRAL",

                "intents": [

                    "BALANCE_ENQUIRY",

                    "STATEMENT_REQUEST"
                ],

                "account_number":
                    "1234567890",

                "card_number":
                    None,

                "statement_period":
                    "April-2026",

                "transaction_count":
                    None
            }

            return FakeResponse(
                json.dumps(response)
            )

        return FakeResponse(
            """
Dear Customer,

Your account balance is INR 125000.

Your statement for April 2026 has been generated.

Thank you,
Bank Support Team
"""
        )