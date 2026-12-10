from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

X, y = make_moons(
    n_samples=1000,
    noise=0.2,
    random_state=42
)

y = y.reshape(-1, 1)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y.ravel()
)

plt.scatter(
    X_train[:, 0],
    X_train[:, 1],
    c=y_train.ravel(),
    cmap="coolwarm"
)

plt.show()