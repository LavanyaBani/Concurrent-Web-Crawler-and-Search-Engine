import json
import os


DOCUMENTS = {}


def save_document(url, text):

    DOCUMENTS[url] = text


def export_documents():

    os.makedirs("data", exist_ok=True)

    with open("data/documents.json", "w", encoding="utf-8") as f:json.dump( DOCUMENTS,f,indent=2,ensure_ascii=False)