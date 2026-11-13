"""Chart definitions: edit visual encodings, tooltips, and appearance here.

Altair is declarative: encode() maps table columns to visible properties.
'Q' means quantitative (numeric); 'N' means nominal (category or identifier).
These functions return charts; app.py displays them with st.altair_chart().
"""

import altair as alt
import pandas as pd


def degree_chart(counts: pd.DataFrame, logarithmic: bool) -> alt.Chart:
    """One point per observed degree, not one point per person.

    Log axes spread out the low-degree region and compress the long tail. We
    only plot positive degrees/counts, since logarithms cannot represent zero.
    An edge list without self-loops gives positive degree for every input ID.
    """
    scale_type = "log" if logarithmic else "linear"
    return (
        alt.Chart(counts)
        .mark_circle(size=65, color="#176b87", opacity=0.8)
        .encode(
            x=alt.X("degree:Q", title="Degree (connections per person)",
                    scale=alt.Scale(type=scale_type, zero=False)),
            y=alt.Y("people:Q", title="Number of people with this degree",
                    scale=alt.Scale(type=scale_type, zero=False)),
            tooltip=[alt.Tooltip("degree:Q", title="Degree", format=","),
                     alt.Tooltip("people:Q", title="People", format=",")],
        )
        .properties(height=420, title="Frequency of observed degrees")
        .interactive()  # Browser-side pan and zoom without a Python rerun.
    )


def neighborhood_chart(nodes: pd.DataFrame, edges: pd.DataFrame, degree_max: int) -> alt.LayerChart:
    """Layer light edge segments behind colored node circles.

    Coordinates are layout output, not measured variables, so hide their axes.
    Circle AREA maps to full degree. Full degree and displayed-subgraph degree
    are different quantities and are both labeled explicitly in the tooltip.
    """
    links = alt.Chart(edges).mark_rule(color="#94a3b8", opacity=0.3).encode(
        x=alt.X("x:Q", axis=None, scale=alt.Scale(zero=False)),
        y=alt.Y("y:Q", axis=None, scale=alt.Scale(zero=False)),
        x2="x2:Q", y2="y2:Q",
    )
    people = alt.Chart(nodes).mark_circle(opacity=0.95, stroke="white", strokeWidth=1).encode(
        x=alt.X("x:Q", axis=None, scale=alt.Scale(zero=False)),
        y=alt.Y("y:Q", axis=None, scale=alt.Scale(zero=False)),
        color=alt.Color("role:N", title="Role", scale=alt.Scale(
            domain=["Focal person", "Neighbor"], range=["#e76f00", "#176b87"])),
        size=alt.Size("full_degree:Q", title="Full-network degree",
                      scale=alt.Scale(domain=[0, degree_max], range=[20, 850])),
        tooltip=[alt.Tooltip("node:N", title="Node ID"),
                 alt.Tooltip("role:N", title="Role"),
                 alt.Tooltip("full_degree:Q", title="Full-network degree"),
                 alt.Tooltip("displayed_degree:Q", title="Degree in displayed subgraph")],
    )
    # Use the full graph's maximum so the size scale stays fixed across choices.
    return (links + people).properties(height=520, title="Selected person's neighborhood").interactive()
