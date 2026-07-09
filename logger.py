import datetime

# In a real scenario, you could use SQLite or Google Sheets [cite: 25]
audit_log = []

def log_case(req_type: str, urgency: str, actions: list):
    """Logs the workflow execution for audit purposes."""
    entry = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": req_type,
        "urgency": urgency,
        "actions": actions
    }
    audit_log.append(entry)
    # Print to console as a simple debug output
    print(f"LOGGED: {entry}")

def get_logs():
    return audit_log