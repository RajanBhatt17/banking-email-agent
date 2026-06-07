import pytest

from workflows.banking_graph import (
    create_workflow
)

from main import llm


workflow = create_workflow(
    llm
)


def create_state(email):

    return {

        "email_content": email,

        "email_summary": "",

        "intents": [],

        "sentiment": "",

        "entities": {},

        "validation_results": {},

        "api_results": {},

        "final_response": "",

        "logs": []
    }


def test_balance_enquiry():

    email = """
    Please provide my account balance
    for account 1234567890
    """

    result = workflow.invoke(
        create_state(email)
    )

    assert (
        "BALANCE_ENQUIRY"
        in result["intents"]
    )

    assert (
        "balance"
        in result["api_results"]
    )


def test_card_transactions():

    email = """
    Please send last 5 transactions
    for card 4567XXXX8901
    """

    result = workflow.invoke(
        create_state(email)
    )

    assert (
        "CARD_USAGE"
        in result["intents"]
    )

    assert (
        "transactions"
        in result["api_results"]
    )


def test_statement_request():

    email = """
    Please send statement
    for April 2026
    """

    result = workflow.invoke(
        create_state(email)
    )

    assert (
        "STATEMENT_REQUEST"
        in result["intents"]
    )

    assert (
        "statement"
        in result["api_results"]
    )


def test_multi_intent():

    email = """
    Please provide account balance
    for account 1234567890

    and send April statement
    """

    result = workflow.invoke(
        create_state(email)
    )

    assert (
        "BALANCE_ENQUIRY"
        in result["intents"]
    )

    assert (
        "STATEMENT_REQUEST"
        in result["intents"]
    )


def test_partial_failure():

    email = """
    Please provide account balance
    for account 1234567890

    and card transactions
    for card 999999999
    """

    result = workflow.invoke(
        create_state(email)
    )

    assert (
        result["validation_results"]
        ["account"]["status"]
        == "VALID"
    )

    assert (
        result["validation_results"]
        ["card"]["status"]
        == "INVALID"
    )