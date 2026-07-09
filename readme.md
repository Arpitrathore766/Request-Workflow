AI Request Processing Prototype
Overview
A proof-of-concept prototype that uses the Groq API (llama-3.1-8b-instant) and Streamlit to automatically classify incoming customer requests and trigger specific multi-step remediation workflows.

##### Setup Instructions ######

### Mac/Linux
export GROQ_API_KEY="your_actual_api_key_here"
streamlit run app.py

### Windows
set GROQ_API_KEY="your_actual_api_key_here"
streamlit run app.py

Remediation Branches
Complaint (High Urgency): Triggered by anger or dissatisfaction. Actions: Drafts an apology, escalates to a senior handler, flags as priority, and sets a 2-hour follow-up.

Service Request (Medium Urgency): Triggered by account update or change requests. Actions: Drafts a confirmation, routes to the relevant department, and activates a 48-hour SLA timer.

General Enquiry (Low Urgency): Triggered by standard questions (e.g., hours, shipping). Actions: Generates an AI answer from the knowledge base and logs the case as resolved.