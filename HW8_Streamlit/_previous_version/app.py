"""Start here: page structure, navigation, widgets, and explanatory text.

Run in a terminal: python -m streamlit run app.py
The ordinary 'Run Python File' button does not start the Streamlit web server.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

from graph_data import load_network, neighborhood_tables
from visualizations import degree_chart, neighborhood_chart


# Resolve paths relative to this file, not the terminal's current directory.
PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "facebook_combined.txt"
DOCS_DIR = PROJECT_DIR / "docs"


def show_writeup(filename: str) -> None:
    """Display the same Markdown draft that you can edit in docs/."""
    st.markdown((DOCS_DIR / filename).read_text(encoding="utf-8"))


def main() -> None:
    # Streamlit supplies the HTML, browser connection, and Python web server.
    st.set_page_config(page_title="Facebook Network Explorer", page_icon="🔗", layout="wide")
    st.title("Facebook Network Explorer")
    st.caption("IS445 · Two interactive views of an anonymized friendship network")

    # Widgets return ordinary Python values. Changing a widget reruns this
    # script from top to bottom; these if/elif blocks choose what to draw.
    page = st.sidebar.radio(
        "Explore",
        ["Start here", "1 · Degree distribution", "2 · Neighborhood network", "Writeup drafts"],
    )
    st.sidebar.markdown("[Dataset source](https://snap.stanford.edu/data/ego-Facebook.html)")
    st.sidebar.caption("A node is an anonymized person; an edge is a friendship connection.")

    if not DATA_PATH.exists():
        st.error(f"Dataset missing. Place facebook_combined.txt beside app.py. Expected: {DATA_PATH}")
        st.stop()

    # cache_data in graph_data.py prevents repeated disk reads. File modification
    # time is a cache key so replacing the input also refreshes the results.
    graph, nodes = load_network(str(DATA_PATH), DATA_PATH.stat().st_mtime_ns)
    left, middle, right = st.columns(3)
    left.metric("People / nodes", f"{graph.number_of_nodes():,}")
    middle.metric("Connections / edges", f"{graph.number_of_edges():,}")
    right.metric("Mean degree", f"{nodes['degree'].mean():.2f}")

    if page == "Start here":
        st.markdown("""
        This project asks two questions:

        1. **How unevenly are connections distributed?** Explore the number of
           people at each degree (number of connections) in the first view.
        2. **How are one person's neighbors connected to each other?** Choose a
           person and inspect part of their neighborhood in the second view.

        Use **Explore** in the sidebar to switch views. Each visualization has
        controls, hover details, and a writeup draft underneath it.

        The text file is an **edge list**: each row holds two node IDs connected
        by an undirected edge. The combined file contains connections, not names,
        demographic attributes, timestamps, or labeled social circles. These
        participants are not a representative sample of all Facebook users.
        """)
        with st.expander("Inspect the input: first 10 edges"):
            # Preserve the useful raw-data preview from the original starter.
            preview = pd.DataFrame(list(graph.edges())[:10], columns=["source", "target"])
            st.dataframe(preview, hide_index=True)
        st.info("Starter project: revise the questions, captions, and writeups to match your assignment rubric.")

    elif page == "1 · Degree distribution":
        st.header("1 · How many connections do people have?")
        st.write("Degree counts all connections a person has in the complete supplied network.")
        degree_min, degree_max = int(nodes["degree"].min()), int(nodes["degree"].max())
        limits = st.slider(
            "Include people with this degree range",
            min_value=degree_min, max_value=degree_max, value=(degree_min, degree_max),
            help="Filters the people counted; it does not delete edges or recalculate their degrees.",
        )
        scale = st.radio("Axis scale", ["Linear", "Logarithmic"], horizontal=True)
        # Filtering and counting happen in Python. Altair handles browser-side
        # hover and zoom. Both forms of interaction support exploration.
        selected = nodes[nodes["degree"].between(*limits)]
        if selected.empty:
            st.info("No people have degrees in this range. Widen the range to see points.")
        else:
            counts = selected.groupby("degree").size().reset_index(name="people")
            st.altair_chart(degree_chart(counts, scale == "Logarithmic"), width="stretch")
        st.caption(
            f"{len(selected):,} of {len(nodes):,} people included. Each dot is one observed degree; "
            "its height counts people with exactly that degree. Hover for values; scroll to zoom and drag to pan. "
            "Unobserved degree values are omitted."
        )
        with st.expander("Inspect the people in this range"):
            st.dataframe(selected.sort_values(["degree", "node"], ascending=[False, True]), hide_index=True)
        with st.expander("Writeup draft · visualization 1"):
            show_writeup("visualization_1_writeup.md")

    elif page == "2 · Neighborhood network":
        st.header("2 · How are a person's neighbors connected?")
        ranked = nodes.sort_values(["degree", "node"], ascending=[False, True])
        degrees = dict(zip(nodes["node"], nodes["degree"]))
        focus = st.selectbox(
            "Choose a focal person (ordered by degree; type an ID to search)",
            options=ranked["node"].tolist(),
            format_func=lambda node: f"ID {node} · degree {degrees[node]}",
        )
        neighbor_limit = st.slider("Maximum neighbors to draw", min_value=5, max_value=80, value=30, step=5)
        selection = st.radio(
            "When the person has more neighbors than the limit, show",
            ["Random sample (fixed seed)", "Highest degree neighbors"],
        )
        # Keep this small: the full graph would produce an unreadable hairball.
        # Retain ALL edges among the focal person and selected neighbors.
        node_table, edge_table = neighborhood_tables(
            str(DATA_PATH), DATA_PATH.stat().st_mtime_ns, focus, neighbor_limit, selection
        )
        st.altair_chart(neighborhood_chart(node_table, edge_table, degree_max=int(nodes['degree'].max())), width="stretch")
        total_neighbors = int(degrees[focus])
        shown_neighbors = len(node_table) - 1
        st.caption(
            f"ID {focus}: showing {shown_neighbors} of {total_neighbors} direct neighbors, "
            f"{len(node_table)} nodes and {len(edge_table):,} edges in the displayed subgraph. "
            "Orange marks the focal person; blue marks neighbors. Circle area represents full-network degree. "
            "Hover for the ID and degrees; scroll to zoom and drag to pan."
        )
        if shown_neighbors < total_neighbors:
            st.info(
                "This is a partial neighborhood. Hidden neighbors and their edges are excluded. "
                "The highest-degree option favors well-connected people; the random option samples "
                "neighbors reproducibly with seed 42."
            )
        st.caption(
            "Positions come from a spring layout of the displayed subgraph (seed 42). "
            "Distance is not geography or a measured social distance; changing the subset can move nodes."
        )
        with st.expander("Inspect displayed nodes"):
            st.dataframe(node_table[["node", "role", "full_degree", "displayed_degree"]], hide_index=True)
        with st.expander("Writeup draft · visualization 2"):
            show_writeup("visualization_2_writeup.md")

    else:
        st.info("These are editable drafts. Add your observations and any rubric-specific sections before submitting.")
        show_writeup("visualization_1_writeup.md")
        st.divider()
        show_writeup("visualization_2_writeup.md")


if __name__ == "__main__":
    main()
