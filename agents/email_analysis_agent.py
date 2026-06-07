from langchain_core.prompts import (
    PromptTemplate
)

from models.email_state import (
    EmailState
)

from models.analysis_response import (
    AnalysisResponse
)

import json


EMAIL_ANALYSIS_PROMPT = PromptTemplate(
    input_variables=["email"],
    template="""
You are a banking email analyst.

Analyze the email.

Extract:

1. Summary
2. Sentiment
3. Intents
4. Account Number
5. Card Number
6. Statement Period
7. Transaction Count

Valid Intents:

BALANCE_ENQUIRY
CARD_USAGE
STATEMENT_REQUEST

Return JSON only.

Customer Email:

{email}
"""
)


def email_analysis_agent(
    state: EmailState,
    llm
):

    email_content = (
        state["email_content"]
    )

    prompt = (
        EMAIL_ANALYSIS_PROMPT.format(
            email=email_content
        )
    )

    response = llm.invoke(
        prompt
    )

    data = json.loads(
        response.content
    )

    analysis = (
        AnalysisResponse(
            **data
        )
    )

    state["analysis"] = (
        analysis.model_dump()
    )

    state["logs"].append(
        "Email analysis completed"
    )

    return state