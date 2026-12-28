TRAINERS = UV_PROJECT_ENVIRONMENT="$(or $(UV_PROJECT_ENVIRONMENT),.venv)-trainers" uv run --locked --python 3.12 --extra trainers

.PHONY: test-trainers setup format lint types scan test check

setup:
	uv sync --locked

format:
	uv run --locked ruff check --fix .
	uv run --locked ruff format .

lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .

types:
	$(TRAINERS) pyrefly check --search-path . --search-path python

scan:
	SKYLOS_NO_TELEMETRY=1 uv run --locked skylos . -a --gate --no-upload --no-clipboard --format concise

test:
	uv run --locked python -m compileall -q dqn_agent.py model.py python workspace_utils.py
	uv run --locked python -m unittest discover -s tests

	uv run --locked python -m pytest -q python/tests/test_unityagents.py

test-trainers:
	$(TRAINERS) python -m pytest -q python/tests/test_bc.py python/tests/test_ppo.py python/tests/test_unitytrainers.py

check: lint types scan test test-trainers
