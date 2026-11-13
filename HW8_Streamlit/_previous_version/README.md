# Facebook Network Explorer — Streamlit starter

A working, commented starting point for two interactive visualizations and
their writeups. The project is in your existing homework folder; the writeup
documents are in `docs/`. No separate `server.py` or HTML template is needed.

## Run it on Windows

Open a PowerShell terminal in this folder and run:

```powershell
python -m streamlit run app.py
```

Open the local URL printed in the terminal (normally `http://localhost:8501`).
Leave the terminal running while using the page. Press **Ctrl+C** in that
terminal to stop the server. After editing a Python file, save it and let
Streamlit rerun. The VS Code **Run Python File** button does not start the
Streamlit server correctly.

The required packages were already installed in the checked Python environment.
If another environment reports a missing package, install them with:

```powershell
python -m pip install -r requirements.txt
```

Use the same Python interpreter for installation and running. `python --version`
and `python -m pip --version` help identify it. The checked interpreter is Python
3.14.7. If the usual port is busy, use
`python -m streamlit run app.py --server.port 8502` instead.

## How Streamlit works

Your browser displays the interface. A local Python process reads the data,
calculates results, and sends the interface to that browser. That process is
the **Streamlit server**. `st.title()` draws a title; `st.slider()` draws a slider
and returns its value; `st.altair_chart()` displays an Altair chart.

Changing a Streamlit widget normally reruns the script from top to bottom.
`@st.cache_data` lets the app reuse graph and layout results when their inputs
are unchanged. Chart hover, pan, and zoom run in the browser. See the
[Streamlit concepts guide](https://docs.streamlit.io/get-started/fundamentals/main-concepts)
and [Altair chart documentation](https://docs.streamlit.io/develop/api-reference/charts/st.altair_chart).

## Files and what you should edit

```text
HW8_Streamlit/
├── app.py                         # Navigation, widgets, page text
├── graph_data.py                  # Read edges, calculate degrees, select neighbors
├── visualizations.py              # Chart marks, axes, colors, sizes, tooltips
├── facebook_combined.txt          # Original input: one undirected edge per line
├── requirements.txt               # Packages needed to run the app
├── README.md                      # Setup and project guide
├── docs/
│   ├── visualization_1_writeup.md  # Degree-distribution writeup draft
│   └── visualization_2_writeup.md  # Neighborhood-network writeup draft
└── .gitignore                     # Exclude generated/private files from Git
```

`tempCodeRunnerFile.py` is an existing editor scratch file, unused by this app.
Its CSV filename is not the input used here; you can ignore it.

- **app.py:** Read this first. Follow `main()` from top to bottom. Change the
  introduction, research questions, and labels here. Sidebar navigation selects
  one of four sections. Each chart section collects widget values, prepares
  data, displays a chart, and loads the corresponding writeup Markdown file.
- **graph_data.py:** Read this next to understand the edge list. `load_network()`
  creates an undirected NetworkX graph and a table of node degrees.
  `neighborhood_tables()` selects direct neighbors and retains all original
  edges between selected nodes. Keep full-network calculations distinct from
  calculations on the displayed subset. Input file modification time invalidates
  caches when you replace the dataset.
- **visualizations.py:** Change visual design here. `degree_chart()` maps degree
  to x and frequency to y. `neighborhood_chart()` layers edges and nodes.
  `encode()` connects table columns to chart properties. Size uses the same
  full-network degree scale across views. Neither layout distance nor ID order
  is a measured social variable.
- **docs/*.md:** These plain Markdown documents also appear in the app. Each
  draft explains the question, preparation, encodings, interaction, and
  limitations. Replace observation prompts with your own findings and add
  anything required by the rubric. They are drafts, not a verified submission.
- **requirements.txt:** Records the package versions used here so another
  machine or hosting service knows which packages to install.

## Dataset and visualization choices

The [SNAP dataset page](https://snap.stanford.edu/data/ego-Facebook.html) describes
the combined ego-network edge list. The local file has **4,039 nodes and 88,234
edges**, matching the published totals. Each line has `source target`; these
columns do not imply direction. IDs are anonymized labels, not numerical scores.
The combined text file does not include the profile features or circle labels
available in the separate full archive.

1. **Degree distribution:** Inspect connection counts, filter a degree range,
   switch linear/logarithmic axes, and hover or zoom. Degrees are calculated
   before filtering and do not change with it.
2. **Neighborhood network:** Pick a person, choose a neighbor cap and selection
   method, and inspect relationships among the retained people. The cap keeps
   the drawing readable and responsive. This is a subset of the full network.

Dataset citation: J. McAuley and J. Leskovec, *Learning to Discover Social Circles
in Ego Networks*, NIPS, 2012 (linked from the SNAP page).

## Do I need Jekyll?

**Streamlit does not require Jekyll.** [Jekyll](https://jekyllrb.com/docs/) creates
static websites. Streamlit runs a Python server and produces this interactive
app directly. If the rubric separately asks for a Jekyll/GitHub Pages portfolio
post, use that post for your writeup and a link to a hosted Streamlit app.
GitHub Pages cannot run the Streamlit Python server itself. The assignment
instructions were not provided, so a separate course-specific Jekyll requirement
has not been ruled out.

## Before submitting

Read the exact assignment rubric, explore both views, write down observations
with the settings used, and revise both drafts in your own words. Check whether
the instructor wants a live app URL, source files, screenshots, a portfolio post,
or a particular writeup length. Running locally does not publish a public URL.
