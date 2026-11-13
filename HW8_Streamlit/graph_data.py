"""Read the Facebook edge list and count connections using pandas.

Each input row is one undirected connection between two people.
A person can appear in EITHER column, so we must count both columns.

Tiny example:
    source   target
         0        1
         2        0

Person 0 appears twice (once in each column), so their degree is 2.
People 1 and 2 each appear once, so each has degree 1.

The provided Facebook file lists each undirected connection once and has
no self-connections. For this file, the number of times an ID appears across
both columns equals that person's number of neighbors.

This file uses pandas tables, not a NetworkX Graph. It prepares the numbers;
app.py selects rows, and plot_1.py / plot_2.py draw them.
"""

import pandas as pd


def load_network(data_path):
    # 1. Read the text file as a table, one row per connection.
    # There is no header row in the file, so we supply the column names.
    # sep=" " splits each line at the space; dtype=int converts text to integers.
    # source/target are just endpoint labels: the connections have no direction.
    edges = pd.read_csv(
        data_path,
        sep=" ",
        header=None,
        names=["source", "target"],
        dtype=int,
    )

    # 2. Stack BOTH columns into one long list of person IDs.
    # pd.concat puts the source column first, then the target column.
    # For the tiny example: source=[0, 2], target=[1, 0],
    # so all endpoint appearances are [0, 2, 1, 0].
    # The txt is undirected, or there is no [1 0] corresponding to [0 1]
    # But the connection is bidirectional
    # So if the two nodes in a connection is listed in two entries in the concat,
    # The number of entries will be double, turning back to two directions
    endpoints = pd.concat([edges["source"], edges["target"]], ignore_index=True).to_frame(name = "node")

    # 3. THIS IS WHERE EACH PERSON'S CONNECTIONS ARE COUNTED.
    # groupby("node") puts appearances of the same ID into the same group.
    # size() counts how many rows are in each group:
    #     ID 0 -> 2 rows; ID 1 -> 1 row; ID 2 -> 1 row.
    # CONNECTION COUNTS [1]: actual counting, before any ranking or plotting.
    # Don't need to devide by 2, because connections here are friends, not counting followings.

    counts = endpoints.groupby("node").size()

    # 4. Turn the grouped counts into an ordinary two-column table.
    # reset_index() moves the grouped IDs into the 'node' column.
    # name="degree" gives the calculated counts their column name.
    #     node   degree
    #        0        2
    #        1        1
    #        2        1
    nodes = counts.reset_index(name="degree")

    # Return TWO pandas DataFrames. app.py receives them as edges, nodes.
    # len(edges) counts connections; len(nodes) counts distinct people.
    return edges, nodes
