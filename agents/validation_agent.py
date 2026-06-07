# agents/validation_agent.py

from models.email_state import (
    EmailState
)

from config.settings import (
    settings
)

from utils.api_client import (
    safe_get
)


def validation_agent(
    state: EmailState
):

    analysis = state["analysis"]

    validation_results = {}

    account_number = (
        analysis.get(
            "account_number"
        )
    )

    if account_number:

        validation_results["account"] = (
            safe_get(
                f"{settings.API_BASE_URL}"
                f"/validate-account/"
                f"{account_number}"
            )
        )

    else:

        validation_results["account"] = {

            "status":
                "MISSING"
        }

    card_number = (
        analysis.get(
            "card_number"
        )
    )

    if card_number:

        validation_results["card"] = (
            safe_get(
                f"{settings.API_BASE_URL}"
                f"/validate-card/"
                f"{card_number}"
            )
        )

    else:

        validation_results["card"] = {

            "status":
                "MISSING"
        }

    state["validation_results"] = (
        validation_results
    )

    state["logs"].append(
        "Validation completed"
    )

    return state