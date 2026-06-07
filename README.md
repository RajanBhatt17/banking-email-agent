Banking Email Agent

Overview: A multi-agent AI system that automates banking email processing using LangGraph. The system analyzes customer emails, validates account information, executes banking API operations, generates responses, and stores audit records.

Features:
* Email intent detection
* Account validation
* Statement requests
* Balance enquiries
* Multi-agent workflow orchestration
* FastAPI mock banking services
* CSV-based audit storage
* LangGraph state management

Technology Stack:
* Python
* LangGraph
* FastAPI
* Pydantic
* Requests
* Loguru

Project Architecture:

Customer Email
→ Email Analysis Agent
→ Validation Agent
→ API Execution Agent
→ Response Generation Agent
→ Audit Storage

Run Project

Start API Server:

```bash
uvicorn api_server:app --reload
```

Run Workflow:

```bash
python main.py
```

Future Improvements:

* PostgreSQL persistence
* Real LLM integration
* Docker deployment
* Human approval workflows
* Authentication and authorization
