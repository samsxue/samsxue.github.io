"""Build visualization 2 with Altair. Edit your second chart's design here.

app.py calls connection_num_max(degree_counts), then displays the chart.
The input counts people at each observed degree in the real Facebook network.
"""

import altair as alt


# This function has one input:
# data: a table with numerical columns 'degree' and 'people'.
def connection_num_max(data):
    # domainMin=0 sets the initial axis minimum explicitly instead of letting
    # Altair choose it automatically. The maximum still follows the data.
    # app.py adds .interactive(), so mouse panning can change the visible range.
    chart = alt.Chart(data).mark_bar(binSpacing=0).encode(
        x = alt.X("degree:Q", title="Connection Count (Degree)",
                  scale=alt.Scale(domainMin=0)),
        y = alt.Y("people:Q", title="Number of People",
                  scale=alt.Scale(domainMin=0))
    )

    return chart


# YOUR NEXT STEP: change the marks/encodings to create your second visualization.
# Add or change function inputs only when your chart needs them, and update
# the matching connection_num_max(...) call in app.py at the same time.
