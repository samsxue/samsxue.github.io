# Facebook visualizations with Streamlit and Altair

Both charts use **facebook_combined.txt**. The project keeps the data reading,
Streamlit page, and Altair charts in small separate files.

Read [PROJECT_FLOW.txt](PROJECT_FLOW.txt) for the waterfall and interaction loop.

## Run the page

Open a terminal in this folder:

```powershell
python -m streamlit run app.py
```

Open the local URL printed in the terminal. Keep the terminal running; press
Ctrl+C there to stop the app. Save edited files and let Streamlit rerun.
If packages are missing:

```powershell
python -m pip install -r requirements.txt
```

## Files and responsibilities

- **facebook_combined.txt:** original edge list, two connected IDs per line.
- **graph_data.py:** `load_network(data_path)` reads an edge table, stacks both
  endpoint columns, and counts appearances with `groupby("node").size()`.
  Returns two pandas tables: `edges` (source/target) and `nodes` (node/degree).
- **app.py:** page text, controls, sorting/filtering/grouping, and writeups.
  Calls the loader and chart functions, then displays the returned charts.
- **plot_1.py:** `make_plot_1(data)` builds the top-connected people's bar chart.
  Its input columns are `node` and `degree`.
- **plot_2.py:** `make_plot_2(data, axis_scale)` builds the degree-frequency
  scatter plot. Its input columns are `degree` and `people`.
- **requirements.txt:** package versions for installation.
- **_previous_version/:** older source files, unused by the current page.
  Its graph_data.py preserves the longer graph notes and neighborhood code.

Run only app.py. It calls the imported functions for you.

## Data and controls

```text
facebook_combined.txt
        |
        v
graph_data.py: read both endpoint columns and count with pandas groupby
        |
        v
app.py: use control values to prepare tables
        |
        +--> plot_1.py builds bars --> app.py displays chart 1
        |
        +--> plot_2.py builds dots --> app.py displays chart 2
```

Chart 1's slider chooses how many top-ranked people appear.
Chart 2's range slider filters degrees, and its dropdown changes axis scales.
The controls are independent. Degrees refer to the full input edge list; filtering
does not recalculate them. Hover shows values; chart 2 also supports zoom/pan.

Changing a Streamlit control reruns app.py, including reading the file and
calculating degrees again. There is no caching or file-change tracking.
Altair hover and zoom/pan happen in the browser without a Python rerun.

## Where the numbers are counted

In graph_data.py, `counts = endpoints.groupby("node").size()` calculates each
person's connection count. `reset_index(name="degree")` makes the node/degree
table. Sorting in app.py only ranks these already-calculated counts.
See [pandas groupby documentation](https://pandas.pydata.org/docs/user_guide/groupby.html).

## Where to work next

Edit the chart designs in plot_1.py and plot_2.py. Edit controls, page text,
chart input preparation, and writeups in app.py. Altair column names must
match the input tables. Complete the observation prompts with your findings.
Check the rubric for chart types, writeup length, and submission instructions.

The dataset has 4,039 nodes and 88,234 edges. Each connection contributes one
appearance per endpoint; counting IDs across both columns gives each person's
degree. This supplied file has no repeated undirected edges or self-connections.
The current page uses pandas rather than NetworkX for these calculations. Degrees count connections in
this sample, not necessarily complete Facebook friend lists.
Dataset: [Stanford SNAP Facebook network](https://snap.stanford.edu/data/ego-Facebook.html).
Citation: J. McAuley and J. Leskovec, *Learning to Discover Social Circles in
Ego Networks*, NIPS, 2012 (linked on the dataset page).

## Optional later: caching

If repeated file reading becomes slow, add `import streamlit as st` in
graph_data.py and put `@st.cache_data` immediately above `def load_network(...)`.
The app.py call and chart files can stay the same. With that simple cache,
restart the app or clear its cache after changing the data file.

This is an optional improvement, not part of the current code.
