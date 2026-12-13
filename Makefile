include config.mk
.PHONY: all check clean
all: check
	$(PYTHON) scripts/assemble.py "$(REPO)"
check:
	$(PYTHON) scripts/check.py "$(REPO)" "$(FORMAT)"
clean:
	$(PYTHON) -c "import shutil; shutil.rmtree('build',ignore_errors=True); shutil.rmtree('dist',ignore_errors=True)"
