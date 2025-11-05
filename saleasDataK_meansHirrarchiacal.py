import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster
import kagglehub

path = kagglehub.dataset_download("kyanyoga/sample-sales-data")
DATA_PATH = f"{path}/sales_data_sample.csv"

df = pd.read_csv(DATA_PATH, encoding='ISO-8859-1')
print("Dataset loaded successfully!")
print("Shape:", df.shape)
print(df.head())

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
X = df[numeric_cols]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Numeric columns used for clustering:", numeric_cols)

wcss = []
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(6, 4))
plt.plot(range(1, 11), wcss, marker='o')
plt.title('Elbow Method For Optimal k')
plt.xlabel('Number of clusters')
plt.ylabel('WCSS')
plt.show()

optimal_k = 4
kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42)
kmeans_labels = kmeans.fit_predict(X_scaled)

df['KMeans_Cluster'] = kmeans_labels
print("K-Means clustering done. Sample results:")
print(df.head())

plt.figure(figsize=(6, 4))
sns.scatterplot(x=X_scaled[:, 0], y=X_scaled[:, 1], hue=kmeans_labels, palette='Set2')
plt.title(f'K-Means Clusters (k={optimal_k})')
plt.xlabel(numeric_cols[0])
plt.ylabel(numeric_cols[1])
plt.show()

linked = linkage(X_scaled, method='ward')

plt.figure(figsize=(10, 5))
dendrogram(linked, orientation='top', distance_sort='descending', show_leaf_counts=False)
plt.title('Hierarchical Clustering Dendrogram')
plt.xlabel('Samples')
plt.ylabel('Euclidean Distance')
plt.show()

hc_labels = fcluster(linked, t=optimal_k, criterion='maxclust')
df['Hierarchical_Cluster'] = hc_labels - 1
print("Hierarchical clustering done. Sample results:")
print(df.head())

df.to_csv("sales_data_clusters.csv", index=False)
print("Clustered data saved as 'sales_data_clusters.csv'")
