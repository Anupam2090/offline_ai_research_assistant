from flask import Blueprint, request, jsonify
import os
import numpy as np

from backend.knowledge_base.pdf_loader import load_pdf
from backend.knowledge_base.text_chunker import chunk_text
from backend.knowledge_base.embeddings import generate_embeddings
from backend.knowledge_base.vector_store import create_vector_store, search
from backend.ai_engine.prompt_engine import build_prompt
from backend.ai_engine.ollama_client import query_ollama
from backend.ai_engine.response_guard import validate_response

api = Blueprint("api", __name__)

vector_index = None
text_chunks = []


@api.route("/upload", methods=["POST"])
def upload_pdf():
    global vector_index, text_chunks

    if "file" not in request.files:
        return jsonify({"error": "No file received"}), 400

    file = request.files["file"]

    # ✅ PROJECT ROOT PATH
    base_dir = os.getcwd()   # because we run with: python -m backend.app

    upload_dir = os.path.join(base_dir, "data", "uploaded_papers")
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, file.filename)
    file.save(file_path)

    # Process PDF
    text = load_pdf(file_path)
    text_chunks = chunk_text(text)
    embeddings = generate_embeddings(text_chunks)

    vector_index = create_vector_store(np.array(embeddings))

    return jsonify({"message": "PDF processed successfully"}), 200


@api.route("/ask", methods=["POST"])
def ask_question():
    global vector_index, text_chunks

    if vector_index is None:
        return jsonify({"error": "No document uploaded yet"}), 400

    question = request.json.get("question")

    q_embedding = generate_embeddings([question])
    indices = search(vector_index, q_embedding)

    context = "\n".join([text_chunks[i] for i in indices])
    prompt = build_prompt(context, question)

    answer = query_ollama(prompt)
    answer = validate_response(answer)

    return jsonify({"answer": answer}), 200
