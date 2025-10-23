# Analysis of the Spotify Artist Collaboration Network

[cite_start]This project is an analysis of a large-scale artist collaboration network derived from Spotify data[cite: 363, 377]. [cite_start]Originally submitted for the COMP0123 Complex Networks and the Web course at University College London[cite: 356, 357], this project explores the structural properties of the network and investigates the role of artist popularity in shaping collaboration patterns.

The network dataset (as of 2018) consists of **~918,000 artists (nodes)** and **~3.77 million collaborations (edges)**. [cite_start]It was constructed using a Breadth-First Search (BFS) from a seed artist (Kanye West) to find the largest connected component[cite: 433, 435].

## Key Research Questions

This analysis seeks to answer:
1.  [cite_start]How do mixing patterns (assortativity) differ between artists with varying levels of popularity? [cite: 388]
2.  [cite_start]Is there a correlation between an artist's popularity and their number of collaborations (degree)? [cite: 388]
3.  [cite_start]Can a **Personalised PageRank** algorithm, biased by popularity, be used to identify influential artists more effectively than standard PageRank? [cite: 389, 366]

## Analysis & Key Findings

The project uses **Python** with libraries such as **NetworkX**, **iGraph**, and **MatPlotLib** to perform the network analysis.

### 1. Mixing, Collaborations, and Popularity
* [cite_start]**Assortativity (Mixing Patterns):** While the network's overall assortativity is near-zero (-0.016) [cite: 449] [cite_start](likely due to classical artists being "linked" to many modern orchestras [cite: 455, 456]), the analysis found a **strong positive correlation between popularity and assortativity**[cite: 365, 462]. [cite_start]As artists become more popular, they are more likely to collaborate with other popular and well-connected artists[cite: 289].
* [cite_start]**Popularity vs. Degree:** A positive correlation was found between popularity and the number of collaborations[cite: 295]. [cite_start]However, the most famous artists at the very top of the popularity scale tend to be more selective, having fewer collaborations than mid-level popular artists[cite: 296, 297].

### 2. Ranking Artists with Personalised PageRank
* A standard PageRank algorithm run on the network was found to be heavily biased towards classical artists (e.g., Robert Schumann) [snippet_1].
* A **popularity-based Personalised PageRank** was developed to create a more relevant ranking of *contemporary* influential artists.
* The analysis shows that simply biasing PageRank by popularity is not enough to shift the balance from classical artists. [cite_start]A significant shift is only seen when a **lower bound on popularity** is introduced *before* running the algorithm[cite: 366].

### 3. Other Analyses
The notebook also includes code for:
* Plotting the degree distribution (linear, log-log, and CCDF) [snippet_1].
* Calculating the **Rich Club Coefficient** [snippet_1].
* Performing **Louvain Community Detection** on a subgraph of the network [snippet_1].

## Files in this Repository

* [cite_start]`spotify project.pdf`: The full academic report detailing the methodology, literature survey, and findings[cite: 1].
* [cite_start]`spotify_project_code.ipynb`: The Jupyter Notebook containing all Python code used for the data loading, processing, analysis, and visualization[cite: 2].
