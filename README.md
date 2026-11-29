<!-- TEMPLATE NOTE: delete from here to the END TEMPLATE NOTE line after creating your repo. -->
# ml-project-template

**A reusable starting point for reproducible ML projects:** dependency locking with uv, linting with ruff, type checks with mypy, tests with pytest, secret scanning with gitleaks, pre-commit hooks and GitHub Actions CI, plus Docker and a data card and model card.

**Use it:** click **Use this template → Create a new repository**, then replace every placeholder below (the title, the one-line summary, the results table) with your project's details.

Licensed under MIT (see [LICENSE](LICENSE)).

---
<!-- END TEMPLATE NOTE -->

# Project name

![ci](https://github.com/Zach-Tedd/ml-project-template/actions/workflows/ci.yml/badge.svg)

One sentence: what problem, what approach, what result.

## Results

| Metric | Value | Split | Hardware | Run log |
|---|---|---|---|---|
| PR-AUC | 0.00 | held-out test (touched once) | Intel i7-8665U, CPU | [link]() |

Why this metric: _one line on the cost of each error type_.
Threshold: _how the operating point was chosen, on which split_.

## Reproduce

```bash
git clone https://github.com/Zach-Tedd/REPO && cd REPO
make setup
make reproduce   # writes results/results.json
# or, with nothing installed but Docker:
make docker
```

## Data

Source, licence, size, and how train / validation / test were split (deduplicated first; grouped by _source_ where rows share one). See [DATA_CARD.md](docs/DATA_CARD.md).

## Approach

Baseline → main model → what changed and why. Link the experiment log.

## Limitations

Where it fails, on which inputs, and why. What I would do next.

## Model card

[docs/MODEL_CARD.md](docs/MODEL_CARD.md)
