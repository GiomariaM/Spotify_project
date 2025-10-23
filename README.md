# Analysis of the Spotify Artist Collaboration Network

This project is an analysis of a large-scale artist collaboration network derived from Spotify data. Originally submitted for the COMP0123 Complex Networks and the Web course at University College London, this project explores the structural properties of the network and investigates the role of artist popularity in shaping collaboration patterns.

The network dataset (as of 2018) consists of **~918,000 artists (nodes)** and **~3.77 million collaborations (edges)**. It was constructed using a Breadth-First Search (BFS) from a seed artist (Kanye West) to find the largest connected component.

## Key Research Questions

This analysis seeks to answer:
1.  How do mixing patterns (assortativity) differ between artists with varying levels of popularity?
2.  Is there a correlation between an artist's popularity and their number of collaborations (degree)?
3.  Can a **Personalised PageRank** algorithm, biased by popularity, be used to identify influential artists more effectively than standard PageRank?

## Analysis & Key Findings

The project uses **Python** with libraries such as **NetworkX**, **iGraph**, and **MatPlotLib** to perform the network analysis.

### 1. Mixing, Collaborations, and Popularity
* **Assortativity (Mixing Patterns):** While the network's overall assortativity is near-zero (-0.016) (likely due to classical artists being "linked" to many modern orchestras), the analysis found a **strong positive correlation between popularity and assortativity**. As artists become more popular, they are more likely to collaborate with other popular and well-connected artists.
* **Popularity vs. Degree:** A positive correlation was found between popularity and the number of collaborations. However, the most famous artists at the very top of the popularity scale tend to be more selective, having fewer collaborations than mid-level popular artists.

### 2. Ranking Artists with Personalised PageRank
* A standard PageRank algorithm run on the network was found to be heavily biased towards classical artists (e.g., Robert Schumann).
* A **popularity-based Personalised PageRank** was developed to create a more relevant ranking of *contemporary* influential artists.
* The analysis shows that simply biasing PageRank by popularity is not enough to shift the balance from classical artists. A significant shift is only seen when a **lower bound on popularity** is introduced *before* running the algorithm.

### 3. Other Analyses
The notebook also includes code for:
* Plotting the degree distribution (linear, log-log, and CCDF).
* Calculating the **Rich Club Coefficient**.
* Performing **Louvain Community Detection** on a subgraph of the network.

## Files in this Repository

* `spotify project.pdf`: The full academic report detailing the methodology, literature survey, and findings.
* `spotify_project_code.ipynb`: The Jupyter Notebook containing all Python code used for the data loading, processing, analysis, and visualization.
