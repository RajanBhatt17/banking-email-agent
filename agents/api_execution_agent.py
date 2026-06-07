# agents/api_execution_agent.py

from concurrent.futures import (
    ThreadPoolExecutor
)

from models.email_state import (
    EmailState
)

from config.settings import (
    settings
)

from utils.api_client import (
    safe_get
)


def api_execution_agent(
    state: EmailState
):

    analysis = state["analysis"]

    validation_results = (
        state["validation_results"]
    )

    intents = (
        analysis["intents"]
    )

    api_results = {}

    futures = {}

    with ThreadPoolExecutor(
        max_workers=3
    ) as executor:

        if (
            "BALANCE_ENQUIRY"
            in intents
        ):

            if (
                validation_results
                ["account"]
                ["status"]
                == "VALID"
            ):

                account_number = (
                    analysis[
                        "account_number"
                    ]
                )

                url = (
                    f"{settings.API_BASE_URL}"
                    f"/account-balance/"
                    f"{account_number}"
                )

                futures[
                    "balance"
                ] = executor.submit(
                    safe_get,
                    url
                )

        if (
            "CARD_USAGE"
            in intents
        ):

            if (
                validation_results
                ["card"]
                ["status"]
                == "VALID"
            ):

                card_number = (
                    analysis[
                        "card_number"
                    ]
                )

                url = (
                    f"{settings.API_BASE_URL}"
                    f"/card-transactions/"
                    f"{card_number}"
                )

                futures[
                    "transactions"
                ] = executor.submit(
                    safe_get,
                    url
                )

        if (
            "STATEMENT_REQUEST"
            in intents
        ):

            statement_period = (
                analysis.get(
                    "statement_period"
                )
            )

            if statement_period:

                url = (
                    f"{settings.API_BASE_URL}"
                    f"/statement/"
                    f"{statement_period}"
                )

                futures[
                    "statement"
                ] = executor.submit(
                    safe_get,
                    url
                )

        for (
            key,
            future
        ) in futures.items():

            api_results[
                key
            ] = future.result()

    state["api_results"] = (
        api_results
    )

    state["logs"].append(
        "API execution completed"
    )

    return state