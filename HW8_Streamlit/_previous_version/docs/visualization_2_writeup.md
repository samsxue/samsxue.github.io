## Visualization 2 draft: A person's neighborhood

**Question.** How are the direct neighbors of a selected person connected to
each other within the supplied Facebook network?

**Data and preparation.** I use the same undirected, anonymized
[SNAP Facebook edge list](https://snap.stanford.edu/data/ego-Facebook.html).
The viewer chooses a focal node. The app retains that node and up to the selected
cap (5–80) of its direct neighbors, then includes every original edge between
retained nodes. If fewer neighbors exist than the cap, all are shown. If the cap
is exceeded, the viewer chooses either a reproducible random sample (seed 42)
or the neighbors with the highest full-network degree (ties broken by ID).

**Visual design.** Circles represent people and line segments represent
friendship connections. Orange identifies the focal person and blue identifies
neighbors. Circle area encodes full-network degree on a fixed scale, supporting
comparison across focal-person choices. Hover provides the anonymized ID,
full-network degree, and degree within the displayed subgraph. A spring layout
with seed 42 arranges the retained graph. Positions are drawing coordinates,
not geographic locations or measurements of social distance.

**Interactivity.** The focal-person selector changes the neighborhood; the cap
controls visual complexity; and the sampling choice exposes different subsets.
Hover supports exact inspection, while zoom and pan help inspect dense areas.
The caption reports both displayed and total neighbor counts, and an expandable
table makes the two degree definitions explicit. Together these controls let a
viewer explore local connection patterns without drawing all 88,234 edges.

**Starting interpretation.** A focal person with more neighbors than the cap
has a partial neighborhood drawing. For example, node 107 has 1,045 neighbors,
so a cap of 30 retains 30 neighbors plus the focal node. Lines among those
neighbors show observed connections within the chosen subset. The number and
arrangement of these lines can change when the sampling method changes.

**Add your own observation before submission.** Compare two focal IDs, or
compare the two sampling methods for the same ID and cap. Record the IDs, cap,
method, and displayed edge counts. Describe a specific visible difference and
explain how selection could contribute to it. A visually dense group is not,
by itself, a verified social circle or a community-detection result.

**Limitations.** Capping excludes neighbors and their relationships. Highest
degree selection is biased toward well-connected neighbors; the fixed random
sample is reproducible but only one subset. Layout changes can move the same
node between views, and proximity alone does not establish a relationship—an
edge does. All displayed neighbors necessarily connect to the focal person by
construction. The combined edge list lacks circle labels and demographic data,
so the drawing cannot identify real-world friendship groups or their causes.

**Source citation.** J. McAuley and J. Leskovec, *Learning to Discover Social
Circles in Ego Networks*, NIPS, 2012; dataset distributed by Stanford SNAP.
