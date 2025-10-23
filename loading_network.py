
import pickle
import networkx as nx import igraph as ig 

with open('artist_data.pickle' ,'rb') as handle:
    artist_data = pickle.load(handle)
    data_art_pop = artist_data[0]  # Popularity Data from 0 to 100
    data_art_genre = artist_data[1]  # List of genres of artist
    data_art_name = artist_data[2]  # Name of artist
    data_art_type = artist_data[3]  # Type of artist
    data_art_followers = artist_data[4]  # Number of followers

with open('collaboration_network_edge_list.pickle','rb') as handle:
    edge_list = pickle.load(handle)  # Edge List of Network


with open('network_all_artists.pickle','rb') as handle:
    g_nx = nx.read_gpickle(handle) 
