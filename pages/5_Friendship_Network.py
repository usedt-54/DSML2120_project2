"""Friendship network centrality and community analysis."""
import networkx as nx
import plotly.graph_objects as go
import streamlit as st

from common import AUTHOR, SUBTITLE, page_header

NODES = [
    "Alice", "Bob", "Charlie", "Diana", "Eve",
    "Frank", "Grace", "Hannah", "Ian", "Jack",
]
EDGES = [
    ("Alice", "Bob"), ("Alice", "Charlie"), ("Bob", "Charlie"),
    ("Charlie", "Diana"), ("Diana", "Eve"), ("Bob", "Diana"),
    ("Frank", "Eve"), ("Eve", "Ian"), ("Diana", "Ian"),
    ("Ian", "Grace"), ("Grace", "Hannah"), ("Hannah", "Jack"),
    ("Grace", "Jack"), ("Charlie", "Frank"), ("Alice", "Eve"),
    ("Bob", "Jack"),
]

graph = nx.Graph()
graph.add_nodes_from(NODES)
graph.add_edges_from(EDGES)
degree = dict(graph.degree())
betweenness = nx.betweenness_centrality(graph, normalized=True)
closeness = nx.closeness_centrality(graph)
communities = list(nx.community.greedy_modularity_communities(graph))
community_of = {
    person: number
    for number, group in enumerate(communities, start=1)
    for person in group
}

# Degree reflects immediate reach; betweenness breaks ties among the top-degree nodes.
influential = max(NODES, key=lambda person: (degree[person], betweenness[person]))

st.set_page_config(page_title=f"Friendship Network · {AUTHOR}", layout="wide")
page_header("Friendship Network", SUBTITLE)
st.write(
    "Who has the most direct ties, and who helps connect classmates across the network? "
    "This undirected graph uses the 10 supplied people and all 16 listed friendships."
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("People", graph.number_of_nodes())
k2.metric("Friendships", graph.number_of_edges())
k3.metric("Detected groups", len(communities))
k4.metric("Most connected", influential)

positions = nx.spring_layout(graph, seed=17, k=0.9)
edge_x, edge_y = [], []
for left, right in graph.edges():
    x0, y0 = positions[left]
    x1, y1 = positions[right]
    edge_x.extend([x0, x1, None])
    edge_y.extend([y0, y1, None])

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=edge_x,
    y=edge_y,
    mode="lines",
    hoverinfo="skip",
    line={"width": 1.5, "color": "#9aa7b4"},
    name="Friendship",
))
palette = ["#277da1", "#43aa8b", "#f9c74f", "#9b5de5", "#f9844a"]
fig.add_trace(go.Scatter(
    x=[positions[name][0] for name in NODES],
    y=[positions[name][1] for name in NODES],
    mode="markers+text",
    text=NODES,
    textposition="top center",
    textfont={"color": "#263238", "size": 13},
    hovertext=[
        f"{name}<br>Degree: {degree[name]}"
        f"<br>Betweenness: {betweenness[name]:.3f}"
        f"<br>Closeness: {closeness[name]:.3f}"
        f"<br>Community: {community_of[name]}"
        for name in NODES
    ],
    hoverinfo="text",
    marker={
        "size": 23,
        "color": [
            "#d1495b" if name == influential
            else palette[(community_of[name] - 1) % len(palette)]
            for name in NODES
        ],
        "line": {"width": 2, "color": "white"},
    },
    name="Person",
))
fig.update_layout(
    height=560,
    margin={"l": 10, "r": 10, "t": 20, "b": 10},
    showlegend=False,
    xaxis={"visible": False},
    yaxis={"visible": False},
    plot_bgcolor="white",
    paper_bgcolor="white",
)
st.plotly_chart(fig, use_container_width=True)
st.caption(
    f"Red highlights {influential}, selected by highest degree and then betweenness. "
    "Other node colors identify detected communities; positions are for display."
)

st.subheader("Centrality for every person")
st.dataframe(
    [
        {
            "Person": person,
            "Degree": degree[person],
            "Betweenness": round(betweenness[person], 3),
            "Closeness": round(closeness[person], 3),
            "Community": community_of[person],
            "Influence highlight": "Most connected" if person == influential else "",
        }
        for person in NODES
    ],
    hide_index=True,
    use_container_width=True,
)

st.subheader("What stands out")
st.markdown(
    f"- **{influential} has the most direct friendships**, with {degree[influential]} ties. "
    "That gives them broad immediate reach for sharing information.\n"
    "- Betweenness is highest for people who bridge shortest paths; closeness is higher "
    "for people who can reach the others in fewer steps.\n"
    f"- Greedy modularity detects **{len(communities)} communities**: "
    + "; ".join(", ".join(sorted(group)) for group in communities)
    + ". These groups are inferred from the listed ties.\n"
    "- The graph is connected, though some links join its denser groups. Real information "
    "sharing also depends on contact frequency and willingness, which this network does not measure."
)
st.caption(
    "Degree counts direct ties. Betweenness and closeness are normalized centrality measures. "
    "Community detection uses NetworkX greedy modularity; layout uses a fixed seed."
)
