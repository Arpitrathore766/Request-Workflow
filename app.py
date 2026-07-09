import streamlit as st
from classifier import classify_request
from workflows import execute_workflow
from logger import get_logs

st.set_page_config(page_title="AI Request Processor", layout="wide")

st.title("Incoming Request Processing Workflow")
st.write("Submit a request below to test the classification and branching logic.")

# Input Section
request_input = st.text_area("Enter Customer Request:", height=150)

if st.button("Process Request"):
    if request_input:
        with st.spinner("Processing..."):
            # 1. Classify Request
            classification = classify_request(request_input)
            
            # 2. Execute Branching Logic
            results = execute_workflow(classification, request_input)
            
            # 3. Display Outputs
            st.subheader("Processing Results")
            
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Classification Label:** {classification['type']}")
                st.warning(f"**Urgency Level:** {classification['urgency']}")
                st.success(f"**Final Status:** {results['status']}")
                
            with col2:
                st.write("**Remediation Steps Triggered:**")
                for action in results['actions_taken']:
                    st.write(f"- {action}")
                    
            st.write("---")
            st.write("**Generated Output / Draft Response:**")
            st.text_area("Draft", results['draft_response'], height=100, disabled=True)
            
    else:
        st.error("Please enter a request to process.")

# Optional: Display Audit Log
st.write("---")
if st.checkbox("Show Audit Log"):
    st.write(get_logs())