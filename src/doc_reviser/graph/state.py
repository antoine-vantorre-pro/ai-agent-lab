from typing import TypedDict


class Passage(TypedDict):
    id: str
    text: str
    source: str


class DocReviserState(TypedDict, total=False):
    document_text: str
    passages: list[Passage]
    concepts: list[dict]
    questions: list[dict]
    current_question: str
    answers: list[dict]
    answer: str
    verification: dict