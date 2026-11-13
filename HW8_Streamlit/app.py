"""A simple, one-page frame for your homework.

Run this file with: python -m streamlit run app.py
Read from top to bottom: the page appears in the same order as this code.
Each chart is made in its own file, then displayed on this page.
Both charts use the real facebook_combined.txt through graph_data.py.
"""

from pathlib import Path

import streamlit as st

# Import means "make this function from another file available here."
# Python looks for plot_1.py and plot_2.py in the same folder as app.py.
from plot_1 import plot_distribution
from plot_2 import connection_num_max
from graph_data import load_network


# 1. PAGE TITLE AND INTRODUCTION
# st commands put something on the web page. Edit the text inside the quotes.
st.set_page_config(page_title="Facebook Connectivity Visualizations")
st.title("Facebook Connectivity Visualizations")
st.write("Explore connection counts in the Facebook network from Stanford SNAP.")
st.caption("IDs are anonymized people. Degrees count connections recorded in this dataset.")


# 2. FILE -> graph_data.py -> EDGE TABLE AND PERSON TABLE
# __file__ is the location of app.py. .parent gets the folder containing it.
# This finds the dataset even when you start Streamlit from another folder.
data_path = Path(__file__).resolve().parent / "facebook_combined.txt"

if not data_path.exists():
    st.error("Place facebook_combined.txt in the same folder as app.py.")
    st.stop()

# Call the function in graph_data.py. It returns TWO objects:
# edges: a pandas table with one row per connection ('source', 'target').
# nodes: a pandas table with columns 'node' (ID) and 'degree' (connection count).
# This reads the file each time Streamlit runs this page.
# CONNECTION COUNTS [2]: receive the table with each person's 'degree' count.
edges, nodes = load_network(data_path)
# len(table) counts rows: one row per person in nodes, per connection in edges.
st.write("People:", len(nodes), "| Connections:", len(edges))

if st.checkbox("Show the first 10 rows of the calculated person table"):
    st.dataframe(nodes.head(10), hide_index=True)


st.divider()  # A horizontal line separating sections.

# 3. VISUALIZATION 1: CONTROL -> DATA -> CHART -> WRITEUP
st.header("Visualization 1: Distribution of Friend Circle Connection Counts")

# INTERACTIVITY: a slider returns the number the viewer selects.
# Changing a control makes Streamlit run this file again with the new value.
# Choose the histogram's maximum number of bins, from 5 to 1,000.
number_of_bins = st.slider("Number of Bins Presented", min_value = 5, max_value = 1000, value = 1000)

# PLOTTING: the three steps connecting the control to the chart.
# 1. The degrees are ALREADY COUNTED by groupby('node').size() in graph_data.py.
# 2. Call the function in plot_1.py. It returns an Altair chart object.
# CONNECTION COUNTS [4]: pass that entire table into plot_1.py as its 'data'.
distribution_bar = plot_distribution(nodes, bins=number_of_bins).interactive()
# 3. Tell Streamlit to DISPLAY that chart on this page.
st.altair_chart(distribution_bar, width="stretch")
st.caption("Each bar is one number of connections. Move the slider to change how many top-ranked people appear; hover for values.")

# WRITEUP: edit the text between the triple quotes below.
# Triple quotes allow one string to span multiple lines.
# st.markdown displays formatted text; **text** makes text bold.
st.subheader("Writeup for Distribution of Connection Counts (Degrees)")
st.markdown("""
This visualization demonstrates the distribution of number of connections of the users in Facebook, even though it might not represent the real life connections and closeness.
However, this can still be representative on how many people users would like to add a connection when using social medias such as Facebook. Thus it's still meaningful for looking at the social pattern of modern people.

The data visualization choosed here is the bar chart without bin spacing, so the linearly presented areas can be used for comparison, so that the difference in the distribution of the number of connections can be easily observed.

In the future, some other data may be included in this visualization, such as the amount of followings or other type of connections in Facebook.
And this can be presented using binned bars in the visualization, so a more throughout visualization on connection behavior can be depicted.
""")


st.divider()

# 4. VISUALIZATION 2: THE SAME FOUR PARTS
st.header("Visualization 2: Most Common Friend Circle Connection Counts")

# This chart starts from ALL people, independently of chart 1's top-N slider.
# A range slider returns two values: the selected minimum and maximum.
minimum_degree = int(nodes["degree"].min())
maximum_degree = int(nodes["degree"].max())
degree_range = st.slider(
    "Include people with this connection-count range",
    minimum_degree, maximum_degree, (minimum_degree, maximum_degree),
)

# Keep rows whose full-network degrees fall inside the chosen range.
# Filtering people does NOT remove edges or recalculate anyone's degree.
selected_nodes = nodes[nodes["degree"].between(degree_range[0], degree_range[1])]

# Group people with the same degree, then count the rows in each group.
# For example, if 12 people have degree 5, this table has a row: degree=5,
# people=12. reset_index() turns the grouped result into a two-column table.
degree_counts = selected_nodes.groupby("degree").size().reset_index(name="people")

if degree_counts.empty:
    st.info("No people have degrees in this range. Widen the range to see the chart.")
else:
    # plot_2.py receives the frequency table and the dropdown's selected scale.
    chart_2 = connection_num_max(degree_counts).interactive()
    st.altair_chart(chart_2, width="stretch")

st.write("People included in this range:", len(selected_nodes), "out of", len(nodes))

# WRITEUP: replace these prompts with your own explanation.
st.subheader("Writeup for Most Common Connection Counts (Degrees)")
st.markdown("""
This visualization demonstrates the most common connection counts of the users in Facebook, even though it might not represent the real life connections and closeness.

The data visualization choosed here is the bar chart without bin spacing, so the linearly presented areas can be used for comparison, so that the difference in the distribution of the number of connections can be easily observed.
Furthermore, the max and min is allowed to be controlled by mouse, so that details can be viewed.

In the future, some other data visualization can be used, so that the aesthetic of the visualization can be improved along with the clarity of comparison.
""")


# 5. DATA SOURCE
st.divider()
st.markdown("Data source: [Stanford SNAP Facebook network](https://snap.stanford.edu/data/ego-Facebook.html)")
