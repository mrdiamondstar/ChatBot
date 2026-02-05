from langchain_google_genai import ChatGoogleGenerativeAI
#from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

import streamlit as st

import os
from dotenv import load_dotenv

load_dotenv()

GEMINIAI_API_KEY=os.getenv("GEMINIAI_API_KEY")

## Langmith tracking
LANGCHAIN_TRACING_V2="true"
LANGCHAIN_API_KEY=os.getenv("LANGCHAIN_API_KEY")

## Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant"),
        ("user", "Question: {question}")
    ]
) 

## streamlit framework

st.title('Feel free to ask DiamondAI')
input_text=st.text_input("YOU CAN TALK WITH ME")

# openAI LLm 
"""llm=ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    api_key=OPENAI_API_KEY
)"""

# GeminiAI LLm
llm= ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0,
    api_key=GEMINIAI_API_KEY
)


chain=prompt|llm|StrOutputParser()

if input_text:
    st.write(chain.invoke({'question':input_text}))