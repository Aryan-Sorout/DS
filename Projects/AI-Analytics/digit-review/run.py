from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
import numpy as np

X, y = load_digits(return_X_y=True)
train, test, labels, truth = train_test_split(
    X / 16, y, stratify=y, random_state=42, test_size=.25)
fit, valid, target, check = train_test_split(
    train, labels, stratify=labels, random_state=42)
baseline = LogisticRegression(max_iter=500).fit(fit, target)
model = SVC(probability=True, random_state=42).fit(fit, target)


def score(data, actual, cutoff):
    probabilities = model.predict_proba(data)
    accept = probabilities.max(axis=1) >= cutoff
    correct = model.classes_[probabilities.argmax(axis=1)] == actual
    return accept.sum(), correct[accept].mean() if accept.any() else 0


# Select maximum validation coverage meeting the precision target.
threshold = next(t for t in np.arange(0, 1, .01)
                 if score(valid, check, t)[1] >= .995)
count, accuracy = score(test, truth, threshold)
assert 0 < count <= len(test)
print(f"Logistic accuracy {baseline.score(test, truth):.2%}")
print(f"SVM probability argmax accuracy {score(test, truth, 0)[1]:.2%}")
print(f"Threshold {threshold:.2f} | accepted {count}/{len(test)} | accuracy {accuracy:.2%}")
for t in [0, .5, .7, .9, .95, .99]:
    n, acc = score(test, truth, t)
    print(f"{t:.2f} | coverage {n/len(test):.2%} | accuracy {acc:.2%}")
