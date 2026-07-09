# 🤖 AI-Powered Incoming Request Processing Prototype

## 📌 Overview

This proof-of-concept prototype demonstrates an automated, AI-driven workflow for processing incoming customer requests.

The application automatically:

* Ingests customer requests through a simulated inbox.
* Classifies requests based on **intent** and **urgency**.
* Routes requests through conditional branching logic.
* Executes classification-specific remediation workflows.
* Generates AI-assisted response drafts.
* Maintains an audit trail of processing actions and statuses.

The goal of this prototype is to demonstrate how AI can move beyond generic response generation and support **multi-step workflow orchestration and automated remediation**.

---

## 🛠️ Tools & Technologies Used

| Component          | Technology             | Purpose                                        |
| ------------------ | ---------------------- | ---------------------------------------------- |
| Frontend Interface | Streamlit              | Simulated inbox and processing dashboard       |
| AI Engine          | Groq API               | High-speed LLM inference                       |
| Language Model     | `llama-3.1-8b-instant` | Classification and response generation         |
| Backend Logic      | Python                 | Workflow orchestration and conditional routing |
| Batch Processing   | Pandas                 | CSV request processing and audit export        |

---


## ⚙️ Setup Instructions

Follow the steps below to run the prototype locally.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd ai-request-processing
git checkout Batch_feature
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Ensure Python is installed, then run:

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

The application requires a Groq API key.

#### Windows Command Prompt

```bash
set GROQ_API_KEY=your_api_key_here
```

#### Windows PowerShell

```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

#### macOS / Linux

```bash
export GROQ_API_KEY="your_api_key_here"
```

> **Security Note:** Never commit API keys directly to the repository.

### 5. Run the Application

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser and provide a simulated customer request inbox.

---

## 🧠 Workflow Design & Classification Logic

The system uses a two-stage architecture:

### Stage 1: Deterministic AI Classification

When a customer request is submitted, the request text is sent to the LLM with a strict classification prompt.

The model is instructed to return only structured JSON:

```json
{
  "type": "category",
  "urgency": "level"
}
```

The supported request categories are:

* `Complaint`
* `Service Request`
* `General Enquiry`

The supported urgency levels are:

* `High`
* `Medium`
* `Low`

A low temperature value is used to reduce output variation and improve classification consistency.

### Stage 2: Conditional Workflow Routing

The Python router reads the structured classification result and maps the request to the appropriate remediation workflow.

```text
Incoming Request
        │
        ▼
┌─────────────────────┐
│    AI Classifier    │
│                     │
│  Type + Urgency     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│    Python Router    │
└──────────┬──────────┘
           │
     ┌─────┼─────────────┐
     │     │             │
     ▼     ▼             ▼
 Complaint Service     General
   High    Request     Enquiry
           Medium        Low
     │       │            │
     ▼       ▼            ▼
 Escalate   Route       Respond
 Priority   SLA         Resolve
 Follow-up  Timer       Log
```

If the AI service fails or the API request times out, the application uses a fallback mechanism.

The request is safely classified as:

```text
Type: General Enquiry
Urgency: Low
```

This safeguard prevents the workflow pipeline from crashing.

---

## 🔀 Remediation Strategies

The prototype implements three distinct request-processing branches.

### 🔴 1. Complaint — High Urgency

#### Trigger Logic

This branch is triggered by requests containing signals such as:

* Anger
* Strong dissatisfaction
* Product failure
* Poor customer experience
* Serious service complaints

#### Remediation Workflow

```text
Complaint Detected
        │
        ▼
Generate Empathetic Acknowledgment
        │
        ▼
Escalate to Senior Handler
        │
        ▼
Apply Priority Flag
        │
        ▼
Schedule 2-Hour Follow-Up
```

#### Actions Performed

1. Generate an empathetic AI acknowledgment.
2. Escalate the request to a senior handler.
3. Log the case with a priority flag.
4. Schedule a 2-hour follow-up reminder.

---

### 🟠 2. Service Request — Medium Urgency

#### Trigger Logic

This branch handles actionable customer requests such as:

* Updating account information
* Changing personal details
* Updating a billing address
* Requesting account modifications
* Other service-related actions

#### Remediation Workflow

```text
Service Request Detected
        │
        ▼
Generate Confirmation Message
        │
        ▼
Route to Relevant Department
        │
        ▼
Activate 48-Hour SLA Timer
```

#### Actions Performed

1. Generate a confirmation message for the requester.
2. Route the request details to the relevant department.
3. Activate a 48-hour SLA timer.

---

### 🟢 3. General Enquiry — Low Urgency

#### Trigger Logic

This branch handles informational questions such as:

* Business hours
* Shipping information
* Product information
* Holiday schedules
* General company information

#### Remediation Workflow

```text
General Enquiry Detected
        │
        ▼
Generate AI Response
        │
        ▼
Return Information
        │
        ▼
Log Case as Resolved
```

#### Actions Performed

1. Generate a polite AI response to the customer's question.
2. Simulate knowledge-base information retrieval.
3. Log the request as `Resolved`.

---

## 🧪 End-to-End Examples

### Example 1: Complaint Branch

#### Input Request

> I am absolutely angry about the service I received today. The product arrived completely broken, and the entire experience has been terrible.

#### Classification

```text
Type: Complaint
Urgency: High
```

#### Output Actions

```text
Status: Escalated

Actions:
✓ Empathetic acknowledgment generated
✓ Request escalated to senior handler
✓ Priority flag applied
✓ 2-hour follow-up scheduled
```

---

### Example 2: Service Request Branch

#### Input Request

> Hello, I recently moved and need to update my account details. Could you please change the billing address on file to my new apartment?

#### Classification

```text
Type: Service Request
Urgency: Medium
```

#### Output Actions

```text
Status: Routed

Actions:
✓ Confirmation response generated
✓ Request forwarded to relevant department
✓ 48-hour SLA timer activated
```

---

### Example 3: General Enquiry Branch

#### Input Request

> Hi there, I was just wondering what your standard business hours are for the upcoming holiday weekend? Do you offer international shipping?

#### Classification

```text
Type: General Enquiry
Urgency: Low
```

#### Output Actions

```text
Status: Resolved

Actions:
✓ Informational response generated
✓ Customer query answered
✓ Request logged as resolved
✓ No human intervention required
```

---

## 📊 Batch Processing

The prototype also supports batch request processing through CSV upload.

Users can upload multiple customer requests using a CSV file.

### Example Input

```csv
request  # Column name
"My product arrived damaged and I am extremely unhappy."
"I need to update my billing address."
"What are your business hours?"
```

Each request is processed through the same workflow:

```text
CSV Upload
    │
    ▼
Read Requests with Pandas
    │
    ▼
AI Classification
    │
    ▼
Conditional Routing
    │
    ▼
Execute Remediation Strategy
    │
    ▼
Generate Audit Log
    │
    ▼
Download Results
```

The generated audit trail can contain fields such as:

| Request                 | Type            | Urgency | Status    | Action             |
| ----------------------- | --------------- | ------- | --------- | ------------------ |
| Product arrived damaged | Complaint       | High    | Escalated | Senior escalation  |
| Update billing address  | Service Request | Medium  | Routed    | Department routing |
| Business hours          | General Enquiry | Low     | Resolved  | AI response        |

---

## 🛡️ Error Handling & Reliability

The prototype includes defensive error handling to ensure the workflow remains operational even when external AI services fail.

Example logic:

```python
try:
    classification = classify_request(request_text)

except Exception:
    classification = {
        "type": "General Enquiry",
        "urgency": "Low"
    }
```

This fallback mechanism ensures:

* API failures do not crash the application.
* Timeout errors are handled gracefully.
* Invalid model responses do not stop batch processing.
* Every incoming request receives a valid routing path.

---

## 🎯 Key Technical Decisions

### Structured JSON Output

The AI model is constrained to return structured JSON rather than conversational responses. This makes the output reliable for downstream Python routing logic.

### Low-Temperature Classification

A low temperature setting is used during classification to improve consistency and reduce unnecessary variation.

### Dictionary-Based Routing

Classification results are mapped to predefined Python remediation functions, keeping workflow orchestration simple and deterministic.

### Lightweight Architecture

A complex RAG system was intentionally excluded from the proof of concept. The priority was to deliver reliable classification, branching logic, and workflow execution within the 5-day prototype timeline.

---

## 🚀 Future Enhancements

### 1. Real System Integration

Connect the workflow directly with production systems such as:

* CRM platforms
* Ticketing systems
* Internal notification systems
* Customer support platforms

### 2. Human-in-the-Loop Workflow

Introduce a fourth branch:

```text
Critical Escalation
        │
        ▼
Immediate Priority Flag
        │
        ▼
Human Review Required
        │
        ▼
Manual Override / Approval
```

This branch would handle edge cases requiring human judgment.

### 3. Analytics Dashboard

Extend the Streamlit interface with analytics for:

* Request volume by category
* Urgency distribution
* Resolution status
* SLA compliance
* Average processing time
* Escalation trends

### 4. Production Knowledge Base Integration

Replace the simulated knowledge-base response with a production RAG pipeline using:

* Document embeddings
* Vector search
* Internal policy documents
* Product documentation
* Verified customer support content

---

## 🎥 Demo

**Demo Video:**
`[Insert Demo Video Link Here]`

**Source Code Repository:**
`[Insert GitHub Repository Link Here]`

---

## ✅ Conclusion

This prototype demonstrates how AI can be used not only for text generation, but also as a component in a structured workflow automation system.

The solution successfully demonstrates:

* AI-based intent classification
* Urgency detection
* Structured JSON outputs
* Conditional workflow routing
* Three distinct remediation strategies
* AI-generated response drafts
* Batch CSV processing
* Audit logging
* Error handling and fallback routing

The result is a lightweight, reliable proof of concept that demonstrates the transition from **manual request triage** to **AI-assisted workflow orchestration**.
