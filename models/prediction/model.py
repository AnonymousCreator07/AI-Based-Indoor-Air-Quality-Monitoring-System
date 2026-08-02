# =====================================================
# 2. Run DBSCAN Clustering on full data
# =====================================================

dbscan = DBSCAN(eps=0.5, min_samples=3)
clusters = dbscan.fit_predict(X_scaled)

df['DBSCAN_Cluster'] = clusters

print(f"Execution time for DBSCAN clustering: {execution_time_dbscan:.6f} seconds")

display(df.head())
display(df['DBSCAN_Cluster'].value_counts())

if len(set(clusters)) > 1 and len(clusters) > 1:
    silhouette_avg = silhouette_score(X_scaled, clusters)
    print(f"The Silhouette Score for DBSCAN clustering is: {silhouette_avg}")
else:
    print("Cannot calculate Silhouette Score: Need at least 2 clusters and more than 1 data point.")

# =====================================================
# 3. Density Regression Prediction (Cluster-Aware, DBSCAN-Dependent)
# =====================================================
def density_regression_predict_clustered(query_point, X_data, y_data, clusters, eps=0.5, sigma=0.5):
    """
    Predict IAQ value for a new query point using density regression,
    restricted to the same DBSCAN cluster as the query point.
    """
    # Step 1: Assign query_point to the nearest cluster
    cluster_model = NearestNeighbors(n_neighbors=1).fit(X_data)
    nearest_idx = cluster_model.kneighbors([query_point], return_distance=False)[0][0]
    query_cluster = clusters[nearest_idx]

    if query_cluster == -1:  # -1 = noise in DBSCAN
        return np.mean(y_data)

    # Step 2: Keep only the cluster data
    mask = (clusters == query_cluster)
    X_cluster = X_data[mask]
    y_cluster = y_data[mask]

    # Step 3: Search neighbors within eps inside this cluster
    nbrs = NearestNeighbors(radius=eps).fit(X_cluster)
    neighbor_indices = nbrs.radius_neighbors([query_point], return_distance=False)[0]

    if len(neighbor_indices) == 0:
        return np.mean(y_cluster)

    neighbor_points = X_cluster[neighbor_indices]
    distances = np.linalg.norm(neighbor_points - query_point, axis=1)
    weights = np.exp(- (distances ** 2) / (2 * sigma ** 2))

    neighbor_values = y_cluster[neighbor_indices]
    prediction = np.sum(weights * neighbor_values) / np.sum(weights)

    return prediction
