from classifier import generate_ai_response
from logger import log_case

def process_complaint(request_text: str) -> dict:
    """Remediation steps for a Complaint[cite: 17]."""
    # Step 1: Draft acknowledgment
    draft_response = generate_ai_response(f"Acknowledge this complaint empathetically: {request_text}")
    
    # Step 2: Escalate and set follow-up
    action_summary = [
        "Escalated to senior handler.",
        "Case logged with Priority Flag.",
        "2-hour follow-up reminder set."
    ]
    log_case("Complaint", "High", action_summary)
    
    return {
        "status": "Escalated",
        "draft_response": draft_response,
        "actions_taken": action_summary
    }

def process_enquiry(request_text: str) -> dict:
    """Remediation steps for a General Enquiry[cite: 17]."""
    # Step 1: Generate knowledge base response
    draft_response = generate_ai_response(f"Answer this general enquiry politely: {request_text}")
    
    # Step 2: Log as resolved
    action_summary = [
        "AI response generated from knowledge base.",
        "Case logged as Resolved."
    ]
    log_case("General Enquiry", "Low", action_summary)
    
    return {
        "status": "Resolved",
        "draft_response": draft_response,
        "actions_taken": action_summary
    }

def process_service_request(request_text: str) -> dict:
    """Remediation steps for a Service Request[cite: 17]."""
    # Step 1: Route to department
    draft_response = "We have received your request and forwarded it to the relevant department."
    
    # Step 2: Set SLA timer
    action_summary = [
        "Routed to relevant department.",
        "Confirmation message generated.",
        "48-hour SLA timer activated."
    ]
    log_case("Service Request", "Medium", action_summary)
    
    return {
        "status": "Routed",
        "draft_response": draft_response,
        "actions_taken": action_summary
    }

def execute_workflow(classification: dict, request_text: str) -> dict:
    """Routes the request to the correct branch[cite: 4]."""
    req_type = classification.get("type")
    
    if req_type == "Complaint":
        return process_complaint(request_text)
    elif req_type == "General Enquiry":
        return process_enquiry(request_text)
    elif req_type == "Service Request":
        return process_service_request(request_text)
    else:
        return {"error": "Unknown request type"}