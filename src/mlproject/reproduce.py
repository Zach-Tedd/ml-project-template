"""Entry point for `make reproduce`: regenerate the headline numbers and write results.json.

Replace the demo body with your project's pipeline. Keep the contract:
fixed seed in, a results file out, nothing depending on local state.
"""

from __future__ import annotations

import json
import platform
from pathlib import Path

import numpy as np
import sklearn
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score

from mlproject.seed import set_seed

RESULTS_PATH = Path("results/results.json")


def main(seed: int = 42) -> dict[str, object]:
    set_seed(seed)
    x, y = make_classification(n_samples=2000, n_features=20, weights=[0.9, 0.1], random_state=seed)
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y))
    cut = int(0.8 * len(y))
    train, test = idx[:cut], idx[cut:]
    model = LogisticRegression(max_iter=1000).fit(x[train], y[train])
    scores = model.predict_proba(x[test])[:, 1]
    results: dict[str, object] = {
        "metric": "pr_auc",
        "value": round(float(average_precision_score(y[test], scores)), 4),
        "split": "held-out 20%",
        "seed": seed,
        "python": platform.python_version(),
        "sklearn": sklearn.__version__,
    }
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))
    return results


if __name__ == "__main__":
    main()
