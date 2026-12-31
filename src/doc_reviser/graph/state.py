from dataclasses import dataclass


class Passage(TypedDict):
    id: str
    text: str
    source: str

@dataclass
class DocReviserState(total=False):
    """
    Input state for the DocReviser agent.
    """
    document_text: str
    passages: list[Passage]  #extrait du doc pour que le prof site ses sources
    concepts: list[dict]     #carte synthetique des idées importantes et de leur relation, l'apprenti-concepteur s'en sert pour ordonner ses questions
    questions: list[dict]
    current_question: str
    answers: list[dict]
    answer: str
    verification: dict
    history: list[dict[str, str]]

@dataclass
class Context():
    """Context parameters for the agent.

    Set these when creating assistants OR when invoking the graph.
    See: https://langchain-ai.github.io/langgraph/cloud/how-tos/configuration_cloud/
    """

    my_configurable_param: str
