# from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace, HuggingFaceEndpointEmbeddings
# from langchain_core.prompts import PromptTemplate
# from langchain_community.document_loaders import TextLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import FAISS

# model_name = r"C:\Users\itsam\LangChain Models\TinyLlama-1.1B-Chat-v1.0"

# # LLM setup
# llm = HuggingFacePipeline.from_model_id(
#     model_id=model_name,
#     task="text-generation",
#     model_kwargs={"temperature": 0.7, "max_length": 256}
# )
# model = ChatHuggingFace(llm=llm)

# # Load document (ensure docs.txt exists!)
# loader = TextLoader(r"C:\Users\itsam\LangChain Models\Runnables\docs.txt")
# documents = loader.load()

# # Split text
# text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
# docs = text_splitter.split_documents(documents)

# # Embeddings + Vector store
# embeddings = HuggingFaceEndpointEmbeddings(
#     model="sentence-transformers/all-MiniLM-L6-v2"
# )
# vector_store = FAISS.from_documents(docs, embeddings)

# # Retriever
# retriever = vector_store.as_retriever()

# # Manual retrieval
# query = "What are key takeaways from the document?"
# retrieved_docs = retriever.get_relevant_documents(query)
# retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

# # Pass to LLM
# prompt = f"Based on the following text, answer the question: {query}\n\n{retrieved_text}"
# answer = model.predict(prompt)

# print("Answer:", answer)






# from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_core.prompts import PromptTemplate
# from langchain_community.document_loaders import CSVLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from dotenv import load_dotenv
# import os

# # ---------------------------------------------
# # Load Google Gemini API Key
# # ---------------------------------------------
# load_dotenv("C:/Users/itsam/LangChain Models/.env")


# # ---------------------------------------------
# # 1. Gemini LLM Setup
# # ---------------------------------------------
# model = ChatGoogleGenerativeAI(
#     model="models/gemini-2.5-flash",
#     temperature=0.2,
# )

# # ---------------------------------------------
# # 2. Load CSV Document
# # ---------------------------------------------
# csv_path = r"C:\Users\itsam\LangChain Models\Runnables\aadhar_seeding_faqs.csv"

# loader = CSVLoader(file_path=csv_path)
# documents = loader.load()

# # ---------------------------------------------
# # 3. Split text for embeddings
# # ---------------------------------------------
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=500,
#     chunk_overlap=50
# )
# docs = text_splitter.split_documents(documents)

# # ---------------------------------------------
# # 4. Gemini Embeddings
# # ---------------------------------------------
# embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")

# # ---------------------------------------------
# # 5. Create Vector Store (FAISS)
# # ---------------------------------------------
# vector_store = FAISS.from_documents(docs, embeddings)

# # Create retriever
# retriever = vector_store.as_retriever()

# # ---------------------------------------------
# # 6. Manual RAG Retrieval
# # ---------------------------------------------
# query = "What are key takeaways from the document?"
# retrieved_docs = retriever.get_relevant_documents(query)
# retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

# # ---------------------------------------------
# # 7. Build Prompt
# # ---------------------------------------------
# prompt = f"""
# You are an expert assistant. Based on the retrieved text below,
# answer the question: "{query}"

# Retrieved text:
# {retrieved_text}

# Answer in clear bullet points.
# """

# # ---------------------------------------------
# # 8. Get final answer from Gemini
# # ---------------------------------------------
# answer = model.invoke(prompt).content

# print("\nFINAL ANSWER:\n", answer)








# from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_community.document_loaders import PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from dotenv import load_dotenv
# import os

# # ---------------------------------------------
# # Load API Key
# # ---------------------------------------------
# load_dotenv("C:/Users/itsam/LangChain Models/.env")
# print("Gemini Key Loaded:", bool(os.getenv("GOOGLE_API_KEY")))

# # ---------------------------------------------
# # 1. Gemini Models (LLM + Spell-Correct)
# # ---------------------------------------------
# llm = ChatGoogleGenerativeAI(
#     model="models/gemini-2.5-flash",
#     temperature=0.4
# )

# spell_corrector = ChatGoogleGenerativeAI(
#     model="models/gemini-2.5-flash",
#     temperature=0.1
# )

# # ---------------------------------------------
# # 2. Load PDF file
# # ---------------------------------------------
# pdf_path = r"C:\Users\itsam\LangChain Models\Runnables\Aadhaar_Seeding_FAQ.pdf"
# loader = PyPDFLoader(pdf_path)
# documents = loader.load()

# # ---------------------------------------------
# # 3. Split Text
# # ---------------------------------------------
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=400,
#     chunk_overlap=50
# )
# docs = text_splitter.split_documents(documents)

# # ---------------------------------------------
# # 4. Embeddings + FAISS Vectorstore
# # ---------------------------------------------
# embeddings = GoogleGenerativeAIEmbeddings(
#     model="models/text-embedding-004"
# )

# vector_store = FAISS.from_documents(docs, embeddings)
# retriever = vector_store.as_retriever()

# print("\n🔵 RAG + Spell Correction Ready! Type your questions.")
# print("Type 'exit' to quit.\n")

# # ---------------------------------------------
# # 5. Chat Loop
# # ---------------------------------------------
# while True:
#     question = input("You: ")

#     if question.lower() in ["exit", "quit", "bye"]:
#         print("Chatbot: Goodbye! 👋")
#         break

#     # -----------------------------------------
#     # STEP A: Correct Spelling
#     # -----------------------------------------
#     correction_prompt = f"""
#     Correct the spelling of the following question.
#     Respond ONLY with the corrected question, nothing else.

#     Question: {question}
#     """

#     corrected = spell_corrector.invoke(correction_prompt).content.strip()
#     print(f"🔧 Corrected Query: {corrected}")

#     # -----------------------------------------
#     # STEP B: Retrieve relevant docs
#     # -----------------------------------------
#     retrieved_docs = retriever.get_relevant_documents(corrected)
#     retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

#     if not retrieved_text.strip():
#         print("Chatbot: I cannot find this information in the document.")
#         continue

#     # -----------------------------------------
#     # STEP C: Final Answer from Gemini LLM
#     # -----------------------------------------
#     final_prompt = f"""
#     You are an AI assistant. Use ONLY the text below to answer.

#     Corrected Question: {corrected}

#     Retrieved Text:
#     {retrieved_text}

#     If answer not found, say:
#     "I cannot find this information in the document."
#     """

#     answer = llm.invoke(final_prompt).content
#     print("\nChatbot:", answer)









from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
import os

# -----------------------------------------------------
# Load API Key
# -----------------------------------------------------
load_dotenv("C:/Users/itsam/LangChain Models/.env")
print("Gemini Key Loaded:", bool(os.getenv("GOOGLE_API_KEY")))


# -----------------------------------------------------
# 1. Gemini Models
# -----------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0.4,
    safety_settings=None,
    top_p=0.9
)

spell_corrector = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0.1
)


# -----------------------------------------------------
# 2. Load PDF
# -----------------------------------------------------
pdf_path = r"C:\Users\itsam\LangChain Models\Runnables\Aadhaar_Seeding_FAQ.pdf"
loader = PyPDFLoader(pdf_path)
documents = loader.load()


# -----------------------------------------------------
# 3. Split Documents
# -----------------------------------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50
)
docs = splitter.split_documents(documents)


# -----------------------------------------------------
# 4. Embeddings + FAISS Vectorstore
# -----------------------------------------------------
embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
vector_db = FAISS.from_documents(docs, embeddings)
retriever = vector_db.as_retriever(search_kwargs={"k": 5})


print("\n🔵 PDF RAG + Web Search + Spell Correction READY!")
print("Type 'exit' to quit.\n")


# -----------------------------------------------------
# 5. Main Chat Loop
# -----------------------------------------------------
while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Chatbot: Goodbye! 👋")
        break

    # ------------------- Spell Correction -------------------
    correction_prompt = f"""
    Correct the spelling of the question below.
    ONLY return the corrected question.

    Question: {user_input}
    """
    corrected = spell_corrector.invoke(correction_prompt).content.strip()
    print(f"🔧 Corrected Query: {corrected}")

    # ------------------- DOC Retrieval ----------------------
    doc_results = retriever.get_relevant_documents(corrected)
    doc_text = "\n".join([d.page_content for d in doc_results]) or "NO_DOCUMENT_DATA"

    # ------------------- WEB Search -------------------------
    web_prompt = f"""
    You are a web search AI. Search the internet and return the most updated information
    related to the following query:

    Query: {corrected}

    Return your answer in a clear paragraph.
    """
    web_result = llm.invoke(web_prompt).content.strip()

    # ------------------- FINAL Combined Answer -------------------------
    final_prompt = f"""
    You are an AI assistant that uses BOTH the PDF content AND the Web search results.

    User Query: {corrected}

    -----------------------------
    📘 Information from PDF:
    {doc_text}

    🌍 Information from Web:
    {web_result}
    -----------------------------

    Now generate the BEST possible answer combining both.
    Only use relevant parts.
    If the PDF has the answer, prioritize it.
    If the Web provides updated info, include that.

    Respond clearly and concisely.
    """

    final_answer = llm.invoke(final_prompt).content
    print("\nChatbot:", final_answer)
