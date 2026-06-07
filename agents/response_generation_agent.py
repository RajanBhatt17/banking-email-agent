from langchain_core.prompts import PromptTemplate

from models.email_state import EmailState


RESPONSE_PROMPT = PromptTemplate(
    input_variables=[
        "validation_results",
        "api_results"
    ],
    template="""
You are a professional banking customer support executive.

Generate a professional customer email.

Rules:

1. Be polite.
2. Be concise.
3. Explain successful requests.
4. Explain failed validations.
5. Request missing information if needed.

Validation Results:
{validation_results}

API Results:
{api_results}

Generate Email:
"""
)


def response_generation_agent(
    state: EmailState,
    llm
):

    validation_results = (
        state["validation_results"]
    )

    api_results = (
        state["api_results"]
    )

    prompt = RESPONSE_PROMPT.format(
        validation_results=validation_results,
        api_results=api_results
    )

    response = llm.invoke(prompt)

    state["final_response"] = (
        response.content
    )

    state["logs"].append(
        "Customer response generated"
    )

    return state