from retrieval.similarity import search_faiss
from feedback.feedback_store import search_feedback
from llm.fix_generator import generate_fix

def faiss_lookup(log_snippet: str):
    return search_faiss(log_snippet)

def feedback_lookup(log_snippet: str):
    return search_feedback(log_snippet)

def call_llm_assistant(log_snippet: str):
    return generate_fix(log_snippet)