# models/email_state.py

from typing import TypedDict, Dict, List, Any


class EmailState(TypedDict):

    email_content: str

    analysis: Dict[str, Any]

    validation_results: Dict[str, Any]

    api_results: Dict[str, Any]

    final_response: str

    logs: List[str]