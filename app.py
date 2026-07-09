import streamlit as st
import pandas as pd
from classifier import classify_request
from workflows import execute_workflow
from logger import get_logs

st.set_page_config(page_title="AI Request Processor", layout="wide")

st.title("Incoming Request Processing Workflow")
st.write("Test the classification and branching logic manually, or upload a batch file.")

# Create tabs for clean UI
tab1, tab2, tab3 = st.tabs(["Single Request", "Batch Processing", "Audit Log"])

# ==========================================
# TAB 1: SINGLE REQUEST (Your original code)
# ==========================================
with tab1:
    st.subheader("Process a Single Request")
    request_input = st.text_area("Enter Customer Request:", height=150)

    if st.button("Process Request", key="single_btn"):
        if request_input:
            with st.spinner("Processing with Groq..."):
                classification = classify_request(request_input)
                results = execute_workflow(classification, request_input)
                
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

# ==========================================
# TAB 2: BATCH PROCESSING (The New Feature)
# ==========================================
with tab2:
    st.subheader("Process Multiple Requests via CSV")
    st.write("Upload a CSV file containing a column named **'Request'**.")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        
        if 'Request' not in df.columns:
            st.error("Your CSV must contain a column named 'Request'.")
        else:
            st.write(f"Found **{len(df)}** requests. Ready to process.")
            
            if st.button("Process Batch"):
                # Setup a progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                results_list = []
                
                # Loop through each row in the CSV
                for index, row in df.iterrows():
                    req_text = row['Request']
                    status_text.text(f"Processing request {index + 1} of {len(df)}...")
                    
                    # AI Processing
                    classification = classify_request(req_text)
                    workflow_result = execute_workflow(classification, req_text)
                    
                    # Store results
                    results_list.append({
                        "Original Request": req_text,
                        "Assigned Type": classification['type'],
                        "Urgency": classification['urgency'],
                        "Final Status": workflow_result['status'],
                        "AI Draft Response": workflow_result['draft_response']
                    })
                    
                    # Update progress bar
                    progress_bar.progress((index + 1) / len(df))
                
                status_text.text("Batch processing complete!")
                
                # Convert results to a new DataFrame and display
                results_df = pd.DataFrame(results_list)
                st.dataframe(results_df)
                
                # Allow user to download the processed batch
                csv = results_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Download Processed Results (CSV)",
                    data=csv,
                    file_name='processed_requests.csv',
                    mime='text/csv',
                )

# ==========================================
# TAB 3: AUDIT LOG
# ==========================================
with tab3:
    st.subheader("System Audit Log")
    st.write("History of all processed requests in this session.")
    logs = get_logs()
    
    if logs:
        # Convert the dictionary logs into a readable dataframe
        log_df = pd.DataFrame(logs)
        st.dataframe(log_df, use_container_width=True)
    else:
        st.info("No requests have been processed yet.")