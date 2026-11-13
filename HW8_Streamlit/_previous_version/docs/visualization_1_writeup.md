## Visualization 1 draft: Distribution of connections

**Question.** How unevenly are friendship connections distributed among people
in the supplied Facebook network?

**Data and preparation.** I use the combined, anonymized Facebook edge list from
[Stanford SNAP](https://snap.stanford.edu/data/ego-Facebook.html). Each row records
an undirected connection. The local graph contains 4,039 nodes and 88,234 edges.
I calculate each node's degree, meaning the number of its direct neighbors,
then count how many nodes have each observed degree. Range filtering happens
after degree calculation, so it does not change any person's full-network degree.

**Visual design.** Each dot represents one observed degree value. Its horizontal
position shows degree, and its vertical position shows the number of people with
that exact degree. This frequency plot summarizes all people without drawing
every edge. Fixed color avoids implying that an unavailable demographic category
was measured. Degrees with no people are omitted; no lines interpolate between
the dots. The log option applies to both axes and is valid because the plotted
degrees and counts are positive.

**Interactivity.** A range slider isolates parts of the degree distribution.
A linear/logarithmic control lets viewers compare raw numerical spacing with
the low-degree region and long tail. Hover reveals exact degrees and counts;
zoom and pan support closer inspection. The caption reports how many people
remain in the selected range, and the expandable table provides their IDs and
degrees. A range with no people produces an explanatory message.

**Verified starting observation.** The mean degree is approximately 43.69,
while the maximum is 1,045 (node 107). Thus some nodes have substantially more
connections than the average in this supplied network. This comparison alone
does not establish a power-law distribution or identify social influence.

**Add your own observation before submission.** Record a degree range and axis
setting you explored, describe a pattern visible in the chart, and support it
with hover values or table counts. Explain how the interaction helped answer
the question. Add a screenshot if the rubric requests one.

**Limitations.** This network combines survey participants' ego networks and is
not a representative sample of all Facebook users. Degrees describe connections
in this file, not necessarily a person's complete Facebook friend count. The
edge list provides no friendship strength, timestamps, names, or demographic
labels. Frequency aggregation hides individual relationships, and log axes
compress absolute differences.

**Source citation.** J. McAuley and J. Leskovec, *Learning to Discover Social
Circles in Ego Networks*, NIPS, 2012; dataset distributed by Stanford SNAP.
