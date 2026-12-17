.PHONY: test setup preflight

test: setup
	.venv/bin/python -m unittest discover -s tests -v

setup: .venv/bin/python

.venv/bin/python:
	python3 -m venv .venv

# Read-only AWS call. Run separately after authorization.
preflight:
	@bash scripts/preflight.sh
