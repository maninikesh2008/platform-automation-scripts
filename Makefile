.RECIPEPREFIX := >
.PHONY: test lint validate deploy rollback cleanup

test:
>pytest -q

lint:
>python -m py_compile scripts/*.py

validate:
>python -m py_compile scripts/*.py
>pytest -q

deploy:
>@echo "Scripts are executed on demand"

rollback:
>@echo "Rollback by restoring previous script revision from git"

cleanup:
>@echo "No persistent resources to clean"
