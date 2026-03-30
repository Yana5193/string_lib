.PHONY: test clean

test:
	pytest test/ -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true