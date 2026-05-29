"""
Knowledge Graph (KG) Demo in Python
-----------------------------------

This program demonstrates:
1. What a Knowledge Graph is
2. How to build a simple KG using Python
3. Popular tools used for Knowledge Graph development

Libraries Used:
- networkx  : graph creation and visualization
- matplotlib: graph plotting

Install dependencies:
pip install networkx matplotlib

Author: OpenAI Example
"""

import networkx as nx
import matplotlib.pyplot as plt


# -------------------------------------------------------
# STEP 1: Define entities and relationships
# -------------------------------------------------------

# A knowledge graph stores:
# (Subject) ---- Relationship ----> (Object)

triples = [
    ("Python", "is_a", "Programming Language"),
    ("Python", "developed_by", "Guido van Rossum"),
    ("Knowledge Graph", "uses", "Nodes"),
    ("Knowledge Graph", "uses", "Edges"),
    ("Neo4j", "is_a", "Graph Database"),
    ("Neo4j", "used_for", "Knowledge Graph"),
    ("RDF", "is_a", "Data Model"),
    ("SPARQL", "queries", "RDF"),
]


# -------------------------------------------------------
# STEP 2: Create the Knowledge Graph
# -------------------------------------------------------

KG = nx.DiGraph()

# Add triples into graph
for subject, relation, obj in triples:
    KG.add_node(subject)
    KG.add_node(obj)
    KG.add_edge(subject, obj, label=relation)


# -------------------------------------------------------
# STEP 3: Display Nodes and Relationships
# -------------------------------------------------------

print("\n========== KNOWLEDGE GRAPH ==========\n")

print("Nodes in KG:\n")
for node in KG.nodes():
    print("-", node)

print("\nRelationships in KG:\n")
for u, v, data in KG.edges(data=True):
    print(f"{u} --[{data['label']}]--> {v}")


# -------------------------------------------------------
# STEP 4: Visualize the Knowledge Graph
# -------------------------------------------------------

plt.figure(figsize=(12, 8))

# Position nodes
pos = nx.spring_layout(KG, seed=42)

# Draw nodes
nx.draw_networkx_nodes(
    KG,
    pos,
    node_color="skyblue",
    node_size=3000
)

# Draw edges
nx.draw_networkx_edges(
    KG,
    pos,
    arrowstyle="->",
    arrowsize=20,
    edge_color="gray"
)

# Draw labels
nx.draw_networkx_labels(
    KG,
    pos,
    font_size=10,
    font_weight="bold"
)

# Draw edge labels (relationships)
edge_labels = nx.get_edge_attributes(KG, 'label')

nx.draw_networkx_edge_labels(
    KG,
    pos,
    edge_labels=edge_labels,
    font_color='red'
)

plt.title("Simple Knowledge Graph Example")
plt.axis('off')
plt.show()


# -------------------------------------------------------
# STEP 5: Popular Tools for Building Knowledge Graphs
# -------------------------------------------------------

tools = {
    "Neo4j": "Graph database platform using Cypher query language",
    "Apache Jena": "Framework for RDF and SPARQL",
    "Protégé": "Ontology editor for semantic web",
    "RDFLib": "Python library for RDF processing",
    "NetworkX": "Python library for graph analysis",
    "GraphDB": "Semantic graph database",
}

print("\n========== TOOLS USED FOR KNOWLEDGE GRAPHS ==========\n")

for tool, description in tools.items():
    print(f"{tool}: {description}")


# -------------------------------------------------------
# STEP 6: Basic Graph Analysis
# -------------------------------------------------------

print("\n========== GRAPH ANALYSIS ==========\n")

print("Number of Nodes:", KG.number_of_nodes())
print("Number of Edges:", KG.number_of_edges())

print("\nDegree of each node:\n")
for node, degree in KG.degree():
    print(f"{node}: {degree}")


# -------------------------------------------------------
# END OF PROGRAM
# -------------------------------------------------------

"""
Expected Learning Outcome
-------------------------
Students will understand:
- Structure of Knowledge Graphs
- Nodes and relationships
- Triple representation (Subject-Predicate-Object)
- KG visualization
- Tools and technologies used in KG development
"""
