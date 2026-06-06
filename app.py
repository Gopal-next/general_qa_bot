# # Create Gradio interface


# import gradio as gr
# from rag.retriever import retriever_qa

# import os
# os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
# rag_application = gr.Interface(
#     fn=retriever_qa,
#     flagging_mode="never",
#     inputs=[
#         gr.File(label="Upload PDF File", file_count="single", file_types=['.pdf'], type="filepath"),  # Drag and drop file upload
#         gr.Textbox(label="Input Query", lines=2, placeholder="Type your question here...")
#     ],
#     outputs=gr.Textbox(label="Output"),
#     title="RAG Chatbot",
#     description="Upload a PDF document and ask any question. The chatbot will try to answer using the provided document."
# )

# # rag_application.launch(server_name="0.0.0.0", server_port=7860, share=True)
# rag_application.launch()

import os
import streamlit as st
from rag.retriever import retriever_qa

# Fix for local development stability
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import os
# Force ChromaDB to completely skip the posthog tracking module initialization
os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY_TRANSFORM"] = "False"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

# Configure clean layout constraints
st.set_page_config(page_title="AI Document Assistant", page_icon="📝", layout="centered")

st.title("📝 AI Document Assistant")
st.caption("Powered by Streamlit & Google Gemini 2.5 Flash")
st.markdown("---")

# File Uploader component
uploaded_file = st.file_uploader("Upload a reference PDF document", type=["pdf"])

# Keep persistent message state tracks across stream reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

# Output past messages safely
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept new user queries
if query := st.chat_input("Ask a question about your document..."):
    if not uploaded_file:
        st.error("Please drop or upload a target PDF file first before starting queries.")
    else:
        # Display user question instantly
        with st.chat_message("user"):
            st.markdown(query)
        st.session_state.messages.append({"role": "user", "content": query})

        # Process through the RAG pipeline directly
        with st.chat_message("assistant"):
            with st.spinner("Analyzing document context..."):
                try:
                    # Save the uploaded file payload to a temporary file path so PyPDFLoader can read it
                    temp_file_path = os.path.join("temp_uploads", uploaded_file.name)
                    os.makedirs("temp_uploads", exist_ok=True)
                    
                    with open(temp_file_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    
                    # Execute your core RAG system logic directly
                    answer = retriever_qa(temp_file_path, query)
                    
                    # Display and save the answer
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    
                    # Clean up disk footprint after processing
                    if os.path.exists(temp_file_path):
                        os.remove(temp_file_path)
                        
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")