r"""Beginner guide: turn a list of friendships into data for our two charts.

1. WHAT KIND OF "GRAPH" IS THIS?

In data structures, a graph means objects plus connections between objects.
The graph is the relationship data; the picture we draw is a network diagram.
It does not need to have the x/y axes of a typical statistical chart.

    Node (also called vertex): one object, here an anonymized person.
    Edge: one connection, here a friendship between two people.
    Neighbor: a node connected directly to another node by one edge.
    Degree: how many edges touch a node. With no self-loops or duplicate
            connections, as here, this equals its number of distinct neighbors.

We model this file as a SIMPLE, UNDIRECTED, UNWEIGHTED graph:
    Simple: at most one edge per pair of nodes, and no self-connections.
    Undirected: 0--1 means a mutual connection, without an arrow.
                0--1 and 1--0 describe the same edge.
    Unweighted: an edge has no extra number indicating strength or cost.

For comparison, a "follows" relationship could be directed: A follows B does
not necessarily mean B follows A. A road graph could have weights for distances.

2. HOW DOES THE FILE STORE IT? AN EDGE LIST

Imagine a tiny example file containing these four lines:

    0 1
    0 2
    1 2
    2 3

Each line contains TWO NODE IDs, meaning "these two people are connected."
The IDs are labels, not amounts: ID 3 is not three times as important as ID 1.
This example has four nodes {0, 1, 2, 3} and four edges. Its drawing could be:

    0 ----- 1
     \     /
      \   /
        2 ----- 3

Node 2's neighbors are 0, 1, and 3, so its degree is 3. Node 3's degree is 1.
The file needs each undirected edge only once. Reading "0 1" creates both
nodes automatically if needed and records that each is the other's neighbor.
A person with NO connections cannot be recorded by a two-ID-per-line edge
list alone; that would require a separate node list or explicit add_node().

3. HOW IS IT HELD IN MEMORY? ADJACENCY LOOKUPS

An adjacency list groups connections by node. Conceptually, our example is:

    node ID -> neighbors
    0       -> [1, 2]
    1       -> [0, 2]
    2       -> [0, 1, 3]
    3       -> [2]

# this memory is created in the nx.read_edgelist() below. #

NetworkX supplies a Graph object with dictionary-based adjacency storage.
Think of it as a lookup table from each ID to its neighbors. Its actual nested
dictionaries also have space for node/edge attributes; we do not need those
extra attributes for this file. We use public methods rather than managing
these dictionaries ourselves.

Notice that 0--1 appears in TWO neighbor lists, but is still ONE edge.
Consequently, summing all degrees counts each edge twice.

Another common representation is an adjacency MATRIX: one row and column per
node, with 1 for a connection and 0 otherwise. A dense matrix needs V * V
entries for V nodes. Adjacency-list storage grows with nodes plus connections
(V + E, where E is edge count), which suits a network with many absent pairs.
An edge list is convenient on disk; adjacency lookups are convenient for asking
"who are this person's neighbors?" without rescanning every line of the file.

4. HOW CAN YOU ASK THE GRAPH QUESTIONS?

This small example can be typed into a Python console (separately from the app):

    import networkx as nx
    demo = nx.Graph()
    demo.add_edges_from([(0, 1), (0, 2), (1, 2), (2, 3)])
    sorted(demo.nodes())          # [0, 1, 2, 3]
    demo.number_of_edges()       # 4
    sorted(demo.neighbors(2))    # [0, 1, 3]
    demo.degree(2)               # 3
    demo.has_edge(0, 3)          # False
    dict(demo.degree())         # {0: 2, 1: 2, 2: 3, 3: 1}

To load your real file instead of adding example edges, use:
    graph = nx.read_edgelist("facebook_combined.txt", nodetype=int)

The functions below follow the same idea, then produce pandas DataFrames
(tables with named columns) that Altair can draw. File responsibilities are:
    graph_data.py:     file -> graph -> calculated tables
    plot_1.py / plot_2.py: calculated tables -> chart definitions
    app.py:            widgets + text + charts -> the Streamlit page

Reference: https://networkx.org/documentation/stable/reference/classes/graph.html
"""

# random chooses a subset of neighbors. NetworkX handles graph operations;
# pandas handles tables; Streamlit caches results between widget changes.
import random

import networkx as nx
import pandas as pd
import streamlit as st


# A line starting with @ is a Python "decorator": it adds behavior to a function.
# Streamlit reruns app.py when you change widgets. cache_data remembers results
# for the same function inputs, so the graph does not need rereading every time.
@st.cache_data(show_spinner="Reading the Facebook edge list...")
def load_network(data_path: str, modified_ns: int) -> tuple[nx.Graph, pd.DataFrame]:
    """Read the full network and return (graph, node-degree table).

    Inputs:
        data_path: location of the text file, as a Python string.
        modified_ns: last modification time of that file, supplied by app.py.
            This is part of the cache key even though the function body does
            not use it. Editing/replacing the file changes the time, which
            tells Streamlit to read it again rather than reuse an old result.

    Outputs:
        graph: a NetworkX Graph containing nodes and their connections.
        nodes: a pandas table with one row per person and columns node/degree.

    Python note: ': str' and ': int' describe expected input types. The arrow
    '-> tuple[nx.Graph, pd.DataFrame]' describes the two returned objects.
    These are type hints for readers/tools, not conversion instructions.
    """
    # Step 1: read the edge list, splitting each line at spaces/whitespace.
    # nodetype=int converts text IDs such as "107" to integer IDs such as 107.
    # This specification of nodetype is needed because the txt storage file will be read as strings, not int
    # create_using=nx.Graph() requests an UNDIRECTED graph. Graph collapses
    # repeated copies of an edge, including a reversed copy, into one edge.
    # It automatically creates nodes when their IDs first appear in the file.
    graph = nx.read_edgelist(data_path, nodetype=int, create_using=nx.Graph())

    # Step 2: remove self-loops: edges such as 5--5 (a person linked to themself).
    # nx.Graph permits these, so we explicitly remove them to get a simple graph.
    # The supplied Facebook file has none, so this does not change its data.
    # selfloop_edges() finds the loops; remove_edges_from() removes those edges.
    # A loop counts twice toward degree, which is another reason to exclude it
    # when explaining degree as "number of other people connected to this one."
    graph.remove_edges_from(nx.selfloop_edges(graph))

    # Step 3: turn the degrees into a table the chart can use.
    # graph.degree() gives (node ID, degree) pairs for ALL nodes, for example:
    #     [(0, 2), (1, 2), (2, 3), (3, 1)] in our tiny graph above.
    # sorted(...) puts those pairs in ID order, NOT in degree order.
    # DataFrame(..., columns=...) gives the two values readable column names:
    #     node   degree
    #        0        2
    #        1        2
    #        2        3
    #        3        1
    # This table summarizes people; it is different from the input edge list,
    # which has one row per connection, rather than one row per person.
    nodes = pd.DataFrame(sorted(graph.degree()), columns=["node", "degree"])

    # Return both objects. The caller can unpack them using:
    #     graph, nodes = load_network(...)
    return graph, nodes


# Cache each combination of focal person, cap, and selection method. Keep at
# most 64 combinations so exploring many people does not grow the cache forever.
#The focal person is the person you choose as the starting point for exploring the network—the person whose neighborhood you want to see.
@st.cache_data(show_spinner="Arranging this neighborhood...", max_entries=64)
def neighborhood_tables(
    data_path: str, modified_ns: int, focus: int, limit: int, selection: str
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Select one person's local network, then make drawing tables.

    focus: ID of the person chosen in the app, such as 107.
    limit: maximum number of that person's neighbors to include (5-80 in the UI).
        The focal person is extra: limit=30 means at most 31 displayed nodes.
    # This restrict the complexity of the graph drawn to a resonable level
    # The extra means out of the 30 neighbors, the focal person oneself is included in the head count, adding up to 31.
    selection: the app's choice of random or highest-degree neighbors.

    "One hop" means following ONE edge. In our tiny example, node 0's one-hop
    neighbors are 1 and 2. Node 3 is two hops away via 0--2--3, so it is not
    a direct neighbor of 0 and is not a candidate in this function.

    Returns two tables: one row per displayed node, and one row per displayed
    edge. The full graph stays available for measuring full-network degrees.
    """
    # Step 1: get the full graph. The second returned object is the degree table,
    # but we do not need it here. '_' conventionally means "ignore this value."
    graph, _ = load_network(data_path, modified_ns)

    # Step 2: look up all nodes connected DIRECTLY to focus.
    # This one is limiting the one hop requirement. It returns only nodes directly connected to focus.
    # neighbors() provides IDs to iterate over; sorted() collects them into a
    # list in ID order. With focus=0 in our tiny example, candidates = [1, 2].
    candidates = sorted(graph.neighbors(focus))

    # Step 3: choose which neighbors fit in the drawing.
    if selection == "Highest degree neighbors":
        # graph.degree(n) asks for ONE node's degree in the FULL graph.
        # lambda is a short function that supplies a sorting key for each n.
        # Python sorts smallest first, so negative degree puts high degrees
        # first. The second key, n, puts smaller IDs first if degrees tie.
        # [:limit] is a list slice: keep only the first 'limit' entries.
        chosen = sorted(candidates, key=lambda n: (-graph.degree(n), n))[:limit]
    else:
        # sample(list, k) picks k DIFFERENT entries without replacement.
        # min(...) prevents asking for 30 neighbors when only 2 exist.
        # 42 is an arbitrary fixed "seed": starting the random generator at
        # the same state gives the same sample for the same candidates/cap.
        # A local Random object does not change other code's random state.
        chosen = random.Random(42).sample(candidates, min(limit, len(candidates)))

    # Step 4: build an INDUCED SUBGRAPH: a smaller graph containing our selected
    # nodes and EVERY original edge whose two endpoints are selected.
    # [focus, *chosen] builds one list: '*' inserts all entries from chosen.
    # Example: focus=0 and chosen=[1, 2] gives [0, 1, 2]. The subgraph includes
    # 0--1, 0--2, AND 1--2. It is a triangle, not just spokes from node 0.
    # Node 3 and edge 2--3 are excluded because 3 was not selected.
    # .copy() makes an independent graph, instead of a view of the original.
    subgraph = graph.subgraph([focus, *chosen]).copy()

    # Step 5: choose drawing positions. The original file has NO x/y coordinates.
    # A spring layout acts like edges are springs pulling connected nodes
    # together, while nodes repel each other. It repeatedly adjusts positions.
    # iterations=60 caps those adjustment rounds; seed=42 makes the starting
    # arrangement reproducible. This is for drawing, not geographical distance
    # or proof of real-world social groups. A new subset may get a new layout.
    # positions is a dictionary: node ID -> [x coordinate, y coordinate].
    positions = nx.spring_layout(subgraph, seed=42, iterations=60)

    # Step 6: make one table row per displayed node.
    # The expression [ { ... } for node in ... ] is a "list comprehension":
    # loop over nodes, create one dictionary per node, collect them in a list.
    # DataFrame turns dictionary keys into column names and values into cells.
    # positions[node][0] gets x; positions[node][1] gets y. float() converts
    # each value into an ordinary Python decimal number for the chart.
    # The inline 'A if condition else B' chooses a label for the role column.
    # IMPORTANT: full_degree and displayed_degree answer different questions!
    # In the tiny example with selected nodes [0, 1, 2], node 2 has degree 3
    # in the full graph, but degree 2 in the drawing (edge 2--3 is excluded).
    node_table = pd.DataFrame([
        {
            "node": node,
            "x": float(positions[node][0]),
            "y": float(positions[node][1]),
            "role": "Focal person" if node == focus else "Neighbor",
            "full_degree": graph.degree(node),
            "displayed_degree": subgraph.degree(node),
        }
        for node in sorted(subgraph.nodes())
    ])
    # Step 7: make one table row per displayed edge.
    # subgraph.edges() gives endpoint pairs (a, b). For each pair we look up
    # a's drawing position and b's drawing position, producing columns:
    #     x, y = start position; x2, y2 = end position.
    # Altair draws a line segment (a "rule") between those two positions.
    # In an undirected graph, edges() lists each edge once, so we do not draw
    # a second overlapping line for its reverse direction.
    # There are at most 81 nodes with the app's cap, so at most 81*80/2 = 3,240
    # edges in this simple graph, below Altair's default 5,000-row table limit.
    # Explicit column names also give an empty edge table the expected columns.
    edge_table = pd.DataFrame([
        {"x": float(positions[a][0]), "y": float(positions[a][1]),
         "x2": float(positions[b][0]), "y2": float(positions[b][1])}
        for a, b in subgraph.edges()
    ], columns=["x", "y", "x2", "y2"])
    # Step 8: return the tables for a possible neighborhood chart that layers
    # line segments behind node circles. The current app uses load_network()
    # for its two degree charts; it does not call this optional function yet.
    return node_table, edge_table
