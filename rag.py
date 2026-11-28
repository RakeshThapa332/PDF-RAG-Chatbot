import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()


# LangChain Imports
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS

# PHASE 1: STREAMLIT UI
st.title("📚 RAG CHATBOT")

# Session State

if "messages" not in st.session_state:
    st.session_state.messages = []
    
# Display Previous Messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# PHASE 3: CREATE VECTOR STORE

@st.cache_resource
def get_vectorstore():

    # PDF File
    pdf_name = "./Intelligent_Diet_Recommendation_Engine_Using_Unsupervised_Machine_Learning (3).pdf"


    # 1. Load PDF
    loader = PyPDFLoader(pdf_name)

    documents = loader.load()


    # 2. Split Documents
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)


    # 3. Create Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


    # 4. Create FAISS Vector Store
    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )
    return vectorstore

# CHAT INPUT
prompt = st.chat_input(
    "Ask something about the PDF..."
)


if prompt:

    # Display User Message
    with st.chat_message("user"):
        st.markdown(prompt)


    # Save User Message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })


    try:
        # LOAD VECTOR STORE
        vectorstore = get_vectorstore()

        # RETRIEVER
        retriever = vectorstore.as_retriever(
            search_kwargs={"k": 3}
        )
        # PHASE 2: CONNECT GROQ LLM
        groq_chat = ChatGroq(
            groq_api_key=os.environ.get("GROQ_API_KEY"),
            model="llama-3.1-8b-instant"
        )
        # PROMPT TEMPLATE
        groq_sys_prompt = ChatPromptTemplate.from_template(
    """
    You are a document question-answering assistant.

    STRICT RULES:

    1. Answer ONLY using the information provided in the CONTEXT.
    2. Do NOT use your general knowledge.
    3. Do NOT use information from the internet or outside sources.
    4. Do NOT make assumptions or guesses.
    5. If the answer is not explicitly available in the CONTEXT,
       respond exactly with:

       "I could not find the answer in the document."

    CONTEXT:
    {context}

    QUESTION:
    {question}

    Answer only from the CONTEXT.
    Start the answer directly.
    """
)

        # SEMANTIC SEARCH

        retrieved_docs = retriever.invoke(prompt)

        # CREATE CONTEXT

        context = "\n\n".join(
            doc.page_content
            for doc in retrieved_docs
        )
        # CREATE LANGCHAIN CHAIN

        chain = (
            groq_sys_prompt
            | groq_chat
            | StrOutputParser()
        )
        # GENERATE RESPONSE
        response = chain.invoke({
            "context": context,
            "question": prompt
        })

        # DISPLAY RESPONSE
        with st.chat_message("assistant"):
            st.markdown(response)

        # Save Assistant Response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })


    except Exception as e:

        st.error(f"Error: {str(e)}")
     