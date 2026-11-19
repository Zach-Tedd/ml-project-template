.PHONY: setup lint typecheck test check reproduce docker clean

setup:            ## install pinned env + git hooks
	uv sync
	uv run pre-commit install

lint:
	uv run ruff check .
	uv run ruff format --check .

typecheck:
	uv run mypy src

test:
	uv run pytest

check: lint typecheck test   ## everything CI runs

reproduce:        ## regenerate the headline number into results/results.json
	uv run python -m mlproject.reproduce

docker:           ## reproduce inside a clean container
	docker build -t mlproject .
	docker run --rm -v "$(PWD)/results:/app/results" mlproject

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache results .coverage
