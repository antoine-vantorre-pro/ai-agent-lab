from langgraph.graph import END, START, StateGraph

from doc_reviser.agents.answerer import answerer
from doc_reviser.graph.state import DocReviserState


builder = StateGraph(DocReviserState)
builder.add_node("answerer", answerer)
builder.add_edge(START, "answerer")
builder.add_edge("answerer", END)

graph = builder.compile()