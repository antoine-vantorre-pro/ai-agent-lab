from langgraph.graph import END, START, StateGraph

from doc_reviser.agents.answerer import answerer
from doc_reviser.graph.state import State


builder = StateGraph(State)
builder.add_node("answerer", answerer)
builder.add_edge(START, "answerer")
builder.add_edge("answerer", END)

graph = builder.compile()