import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_wine
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.preprocessing import StandardScaler

data = load_wine()
X = StandardScaler().fit_transform(data.data)
candidates = {}
for k in range(2, 8):
    groups = KMeans(k, n_init=20, random_state=42).fit_predict(X)
    quality = silhouette_score(X, groups)
    candidates[quality] = groups
    stability = []
    for seed in range(20):
        sample = np.random.default_rng(seed).choice(len(X), len(X))
        refit = KMeans(k, n_init=5, random_state=seed).fit(X[sample])
        stability.append(adjusted_rand_score(groups, refit.predict(X)))
    print(f"k={k} | silhouette {quality:.3f} | median bootstrap ARI {np.median(stability):.3f}")

best = candidates[max(candidates)]
assert len(best) == len(data.target)
print(f"External cultivar agreement (ARI) {adjusted_rand_score(data.target, best):.3f}")
for label in np.unique(best):
    rows = X[best == label]
    center = rows.mean(axis=0)
    features = np.argsort(abs(center))[::-1][:3]
    print(len(rows), 'samples |', ', '.join(
        f'{data.feature_names[i]} {center[i]:+.2f} SD' for i in features))
