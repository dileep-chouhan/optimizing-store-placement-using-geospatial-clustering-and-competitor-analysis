import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import KMeans
# --- 1. Synthetic Data Generation ---
# Generate synthetic customer data with latitude and longitude
np.random.seed(42)  # for reproducibility
num_customers = 500
customer_data = {
    'customer_id': range(num_customers),
    'latitude': np.random.uniform(37, 38, num_customers),
    'longitude': np.random.uniform(-122, -121, num_customers)
}
customer_df = pd.DataFrame(customer_data)
# Generate synthetic competitor data
num_competitors = 50
competitor_data = {
    'competitor_id': range(num_competitors),
    'latitude': np.random.uniform(37, 38, num_competitors),
    'longitude': np.random.uniform(-122, -121, num_competitors)
}
competitor_df = pd.DataFrame(competitor_data)
# --- 2. Data Cleaning and Preprocessing ---
# Create geospatial dataframes
customer_gdf = gpd.GeoDataFrame(customer_df, geometry=gpd.points_from_xy(customer_df.longitude, customer_df.latitude))
competitor_gdf = gpd.GeoDataFrame(competitor_df, geometry=gpd.points_from_xy(competitor_df.longitude, competitor_df.latitude))
# --- 3. Geospatial Clustering ---
# Perform KMeans clustering on customer data
kmeans = KMeans(n_clusters=5, random_state=42) # Adjust n_clusters as needed
customer_gdf['cluster'] = kmeans.fit_predict(customer_gdf[['latitude', 'longitude']])
# --- 4. Competitor Analysis ---
# Calculate distances between clusters and competitors
# (Simplified -  a more robust approach would involve buffer zones and density analysis)
cluster_centers = customer_gdf.groupby('cluster').geometry.centroid
distances = cluster_centers.distance(competitor_gdf.geometry)
#distances.to_csv('distances.csv')
# --- 5. Visualization ---
# Plot customer clusters and competitors
plt.figure(figsize=(10, 8))
customer_gdf.plot(column='cluster', cmap='viridis', legend=True, alpha=0.7, ax=plt.gca())
competitor_gdf.plot(color='red', markersize=50, ax=plt.gca(), label='Competitors')
plt.title('Customer Clusters and Competitor Locations')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.legend()
# Save the plot to a file
output_filename = 'customer_clusters_competitors.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 6. Optimal Location Identification (Illustrative) ---
#  This section is a simplified example.  A more sophisticated approach would involve
#  more detailed analysis of cluster characteristics, competitor proximity, and market potential.
# Find cluster with the most customers and furthest from competitors
best_cluster = customer_gdf['cluster'].value_counts().idxmax()
mean_distance_to_competitors = distances.loc[best_cluster].mean()
print(f"Cluster {best_cluster} has the most customers and an average distance to competitors of {mean_distance_to_competitors:.2f}")
#Plot Dendrogram (Hierarchical Clustering)
linked = linkage(customer_gdf[['latitude', 'longitude']], 'ward')
plt.figure(figsize=(12, 8))
dendrogram(linked, orientation='top', distance_sort='descending', show_leaf_counts=True)
plt.title("Dendrogram")
output_filename = 'dendrogram.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")