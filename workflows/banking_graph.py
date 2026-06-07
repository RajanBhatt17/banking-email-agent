# workflows/banking_graph.py

from langgraph.graph import (
    StateGraph
)

from models.email_state import (
    EmailState
)

from agents.email_analysis_agent import (
    email_analysis_agent
)

from agents.validation_agent import (
    validation_agent
)

from agents.api_execution_agent import (
    api_execution_agent
)

from agents.response_generation_agent import (
    response_generation_agent
)


def create_workflow(llm):

    graph = StateGraph(
        EmailState
    )

    def email_node(state):

        return (
            email_analysis_agent(
                state,
                llm
            )
        )

    def response_node(state):

        return (
            response_generation_agent(
                state,
                llm
            )
        )

    graph.add_node(
        "email_analysis",
        email_node
    )

    graph.add_node(
        "validation",
        validation_agent
    )

    graph.add_node(
        "api_execution",
        api_execution_agent
    )

    graph.add_node(
        "response_generation",
        response_node
    )

    graph.set_entry_point(
        "email_analysis"
    )

    graph.add_edge(
        "email_analysis",
        "validation"
    )

    graph.add_edge(
        "validation",
        "api_execution"
    )

    graph.add_edge(
        "api_execution",
        "response_generation"
    )

    graph.set_finish_point(
        "response_generation"
    )

    return graph.compile()