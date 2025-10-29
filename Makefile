all: build

clean:
	rm -rf dist .pytest_cache a13x33v.egg-info .mypy_cache .tox
	find . -type d -name __pycache__ -exec rm -rf {} +

uninstall:
	python3 -m pip uninstall -y a13x33v || true

build:
	python3 -c 'import build' || python3 -m pip install build
	python3 -m build

install: tox uninstall build
	python3 -m pip install dist/a13x33v-*-py3-none-any.whl

tox:
	python3 -m tox
