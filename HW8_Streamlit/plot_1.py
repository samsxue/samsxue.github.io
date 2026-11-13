"""Build visualization 1 with Altair. Edit your first chart's design here.

app.py prepares a table and calls make_plot_1(table).
This file creates and returns the chart; app.py displays it with Streamlit.
Run the app with `python -m streamlit run app.py`, rather than running this file.
"""

import altair as alt


# name in the caller. Here it needs the REAL columns 'node' and 'degree'
# returned by graph_data.load_network() and selected in app.py.
def plot_distribution(data, bins = 100):
    # Start an Altair chart using the supplied table.
    chart = alt.Chart(data).mark_bar(binSpacing = 0).encode(
        x = alt.X("degree:Q", bin = alt.Bin(maxbins = bins), title = "Number of Connections"),
        y = alt.Y("count():Q", title = "Number of People with that Number of Connections"),
    )

    # # A "mark" is the shape used to draw data: bars, circles, lines, etc.
    # chart = chart.mark_bar(color="steelblue")
    # Tooltips above show these columns when the viewer hovers over a bar.
    chart = chart.properties(height=300)

    # return sends the chart back to the line that called this function.
    # Merely creating an Altair chart does not display it on a Streamlit page.
    return chart
