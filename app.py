import streamlit as st

from chains import code_generator_chain, code_fixer_chain, explanation_chain
from code_runner import run_python_code
from utils import clean_code, save_code_to_file


st.set_page_config(
    page_title="Self-Correcting Code Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("Self-Correcting Code Assistant using LangChain")

st.write(
    "This AI writes Python code, runs it, reads the error, fixes it, and tries again automatically."
)

task = st.text_area(
    "Enter your coding task:",
    placeholder="Example: Write Python code to create a simple calculator."
)

max_attempts = st.slider("Maximum correction attempts", 1, 5, 3)

if st.button("Generate and Run Code"):
    if not task:
        st.warning("Please enter a coding task.")
    else:
        with st.spinner("Generating code..."):
            code = code_generator_chain.invoke({"task": task})
            code = clean_code(code)
            save_code_to_file(code)

        st.subheader("Initial Generated Code")
        st.code(code, language="python")

        attempt_history = []

        for attempt in range(1, max_attempts + 1):
            st.write(f"### Attempt {attempt}")

            result = run_python_code()

            attempt_history.append({
                "attempt": attempt,
                "success": result["success"],
                "output": result["output"],
                "error": result["error"]
            })

            if result["success"]:
                st.success("Code ran successfully!")

                if result["output"]:
                    st.subheader("Program Output")
                    st.code(result["output"])

                break

            else:
                st.error("Code failed.")

                st.subheader("Error")
                st.code(result["error"])

                if attempt < max_attempts:
                    with st.spinner("Fixing code using LangChain..."):
                        code = code_fixer_chain.invoke({
                            "code": code,
                            "error": result["error"]
                        })

                        code = clean_code(code)
                        save_code_to_file(code)

                    st.subheader(f"Corrected Code After Attempt {attempt}")
                    st.code(code, language="python")

                else:
                    st.warning("Maximum attempts reached. Code still has errors.")

        st.subheader("Final Code")
        st.code(code, language="python")

        with st.spinner("Generating explanation..."):
            explanation = explanation_chain.invoke({"code": code})

        st.subheader("Code Explanation")
        st.write(explanation)

        st.subheader("Attempt History")

        for item in attempt_history:
            st.write(f"Attempt {item['attempt']} - {'Success' if item['success'] else 'Failed'}")

        st.download_button(
            label="Download Final Code",
            data=code,
            file_name="final_code.py",
            mime="text/plain"
        )