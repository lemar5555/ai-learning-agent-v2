.PHONY: format lint test

format:
	black app scripts tests
	ruff check --fix app scripts tests

lint:
	ruff check app scripts tests
	black --check app scripts tests

test:
	pytest

