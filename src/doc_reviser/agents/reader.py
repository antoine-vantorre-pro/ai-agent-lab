#agent de premiere leccture, il extrait les passages et les concepts evoquées dans le document

from langchain_ollama import ChatOllama
import json
from pathlib import Path

from doc_reviser.graph.state import DocReviserState

schema_path = Path(__file__).parent / "schemas" / "lecture_document.json"

with schema_path.open(encoding="utf-8") as f:
    LECTURE_DOCUMENT_SCHEMA = json.load(f)

model = ChatOllama(
    model="deepseek-coder-v2:16b",
    temperature=0,
)

reader_model = model.with_structured_output(
    LECTURE_DOCUMENT_SCHEMA,
    method="json_schema",
)

def reader(state: DocReviserState) -> dict:
    document_text = state["document_text"]

    result = reader_model.invoke(
        f"Analyse ce document et extrais les passages importants "
        f"et les concepts abordés.\n\n{state['document_text']}"
    )

    return {
        "passages": result["passages_importants"],
        "concepts": result["concepts_abordes"],
    }