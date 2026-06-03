from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.2
)

parser = StrOutputParser()


code_generation_prompt = PromptTemplate(
template="""
You are an expert Python developer.
User task:{task}
Write complete, runnable Python code.
Rules:
- Return only Python code.
- Do not write explanation.
- Do not use markdown.
- Do not use ```python.
- Make code simple and beginner-friendly.
""",
input_variables=["task"]
)

code_fixing_prompt = PromptTemplate(
template="""
You are an expert Python debugging assistant.
The following Python code has an error.
Code:
{code}
Error:
{error}
Fix the code.
Rules:
- Return only corrected Python code.
- Do not write explanation.
- Do not use markdown.
- Do not use ```python.
""",
input_variables=["code", "error"]
)

explanation_prompt = PromptTemplate(
template="""
Explain this final working Python code in simple words:
{code}
""",
    input_variables=["code"]
)


code_generator_chain = code_generation_prompt | model | parser
code_fixer_chain = code_fixing_prompt | model | parser
explanation_chain = explanation_prompt | model | parser