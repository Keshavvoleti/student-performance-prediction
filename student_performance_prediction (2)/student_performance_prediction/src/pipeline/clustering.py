# RMBN + Louvain clustering
import networkx as nx
import community as community_louvain
import numpy as np


def build_graph(features, threshold=0.8):
    """
    Constructs an undirected graph where nodes are students and edges are added
    between nodes with cosine similarity above a threshold.
    """
    from sklearn.metrics.pairwise import cosine_similarity

    sim_matrix = cosine_similarity(features)
    np.fill_diagonal(sim_matrix, 0)

    G = nx.Graph()
    for i in range(len(features)):
        for j in range(i + 1, len(features)):
            if sim_matrix[i][j] >= threshold:
                G.add_edge(i, j, weight=sim_matrix[i][j])
    return G


def apply_louvain_clustering(G):
    """
    Applies Louvain clustering to graph G.
    Returns a dictionary mapping node -> cluster.
    """
    partition = community_louvain.best_partition(G)
    return partition
