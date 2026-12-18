.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1582 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1582 demo
grafico:
	./bin/ara1582 grafico assets/grafico.svg
serve:
	./bin/ara1582 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1582 grafico /tmp/ara1582-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1582-grafico-check.svg
	./bin/ara1582 demo > /dev/null
	./bin/ara1582 audit exemplo/bills.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules dist bin/.ara1582-bin
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
