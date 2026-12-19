MAIN = generative-abundance

pdf:
	python3 scripts/build_registry.py
	latexmk $(MAIN).tex

clean:
	latexmk -C $(MAIN).tex

status:
	@sh scripts/status.sh
