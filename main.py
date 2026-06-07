# main.py

from fake_llm import FakeLLM

from workflows.banking_graph import (
    create_workflow
)

from models.email_state import (
    EmailState
)

from config.settings import (
    settings
)

from storage.email_repository import (
    save_email
)

from storage.audit_repository import (
    create_audit_log
)

from utils.logger import (
    audit_logger
)


# --------------------------------------------------
# LLM Wrapper
# --------------------------------------------------

# class LlamaWrapper:

#     def __init__(self, llm):

#         self.llm = llm

#     def invoke(
#         self,
#         prompt: str
#     ):

#         result = self.llm(

#             prompt,

#             max_tokens=512,

#             temperature=0.1
#         )

#         text = (
#             result["choices"][0]["text"]
#         )

#         return type(

#             "Response",

#             (),

#             {

#                 "content": text

#             }

#         )


# --------------------------------------------------
# Load Model
# --------------------------------------------------

# audit_logger.info(
#     "Loading Llama model..."
# )

llm = FakeLLM()

# base_llm = Llama(

#     model_path=
#         settings.MODEL_PATH,

#     n_ctx=4096,

#     verbose=False
# )

# llm = LlamaWrapper(
#     base_llm
# )

# audit_logger.info(
#     "Model loaded successfully"
# )


# --------------------------------------------------
# Create Workflow
# --------------------------------------------------

workflow = create_workflow(
    llm
)

audit_logger.info(
    "Workflow initialized"
)


# --------------------------------------------------
# Sample Email
# --------------------------------------------------

customer_email = """
Hello Team,

Please provide my account balance
for account 1234567890.

Also send my April 2026 statement.

Thank you.
"""


# --------------------------------------------------
# Initial State
# --------------------------------------------------

initial_state: EmailState = {

    "email_content":
        customer_email,

    "analysis": {},

    "validation_results": {},

    "api_results": {},

    "final_response": "",

    "logs": []
}


# --------------------------------------------------
# Execute Workflow
# --------------------------------------------------

audit_logger.info(
    "Starting workflow execution"
)

result = workflow.invoke(
    initial_state
)

audit_logger.info(
    "Workflow completed"
)


# --------------------------------------------------
# Save Email Record
# --------------------------------------------------

email_id = save_email(
    result
)

audit_logger.info(
    f"Email saved with ID: {email_id}"
)


# --------------------------------------------------
# Save Audit Logs
# --------------------------------------------------

create_audit_log(

    email_id=email_id,

    event_type=
        "EMAIL_ANALYSIS",

    details=
        result["analysis"]
)

create_audit_log(

    email_id=email_id,

    event_type=
        "VALIDATION",

    details=
        result["validation_results"]
)

create_audit_log(

    email_id=email_id,

    event_type=
        "API_EXECUTION",

    details=
        result["api_results"]
)

create_audit_log(

    email_id=email_id,

    event_type=
        "RESPONSE_GENERATED",

    details={

        "response":
            result[
                "final_response"
            ]
    }
)


audit_logger.info(
    "Audit logs saved"
)


# --------------------------------------------------
# Display Results
# --------------------------------------------------

print("\n")
print("=" * 60)
print("FINAL CUSTOMER RESPONSE")
print("=" * 60)

print(
    result["final_response"]
)

print("\n")
print("=" * 60)
print("EMAIL ANALYSIS")
print("=" * 60)

print(
    result["analysis"]
)

print("\n")
print("=" * 60)
print("VALIDATION RESULTS")
print("=" * 60)

print(
    result["validation_results"]
)

print("\n")
print("=" * 60)
print("API RESULTS")
print("=" * 60)

print(
    result["api_results"]
)

print("\n")
print("=" * 60)
print("WORKFLOW LOGS")
print("=" * 60)

for log in result["logs"]:

    print(log)

print("\n")
print("=" * 60)
print(
    f"Email stored successfully. "
    f"Email ID = {email_id}"
)
print("=" * 60)