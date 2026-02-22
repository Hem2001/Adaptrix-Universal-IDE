import streamlit as st
from api.agent import refactor_whole_file

st.set_page_config(page_title="AI Code Guardian", page_icon="🛡️", layout="wide")

st.title("🛡️ AI Code Guardian")
st.markdown("### The PEP 8 Quality Assurance Agent")
st.write("Upload your Python files to refactor them into clean, professional code.")

uploaded_files = st.file_uploader("Choose Python files", type="py", accept_multiple_files=True)

if uploaded_files:
    if st.button("🚀 Refactor Files"):
        for uploaded_file in uploaded_files:
            with st.spinner(f"🤖 Refactoring {uploaded_file.name}..."):
                # Read file content
                code = uploaded_file.getvalue().decode("utf-8")
                
                # Process the file
                refactored_result = refactor_whole_file(code)
                
                # Logic: Only show error if the AI call itself failed
                if refactored_result.startswith("Error:"):
                    st.error(f"❌ API Error on {uploaded_file.name}: {refactored_result}")
                else:
                    st.success(f"✅ {uploaded_file.name} Refactored Successfully!")
                    
                    # Layout: Show side-by-side comparison or just the result
                    col1, col2 = st.columns(2)
                    with col1:
                        st.caption("Original Code")
                        st.code(code, language='python')
                    with col2:
                        st.caption("Refactored Code")
                        st.code(refactored_result, language='python')
                    
                    st.download_button(
                        label=f"💾 Download fixed_{uploaded_file.name}",
                        data=refactored_result,
                        file_name=f"fixed_{uploaded_file.name}",
                        mime="text/x-python"
                    )
                    st.divider()
        st.balloons()
else:
    st.info("💡 Pro Tip: You can upload multiple files at once to refactor your whole project.")