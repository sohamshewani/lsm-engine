all: tests

.PHONY: tests

tests:
	@echo 'Running tests...'
	python -m unittest discover -s tests

.PHONY: clean

clean:
	@echo 'Cleaning up...'
	rm -rf tests/*.pyc
	find . -name '__pycache__' -exec rm -rf {} +