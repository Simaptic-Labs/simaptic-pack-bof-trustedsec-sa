# Build all TrustedSec CS-Situational-Awareness BOFs.
# Requires: x86_64-w64-mingw32-gcc, i686-w64-mingw32-gcc (MinGW-w64)
#
# Upstream: https://github.com/trustedsec/CS-Situational-Awareness-BOF
# Each src/SA/<tool>/ has its own Makefile from upstream; this top-level
# driver iterates them and places the .o output where Empire expects it.

OUTDIR := pack/module_source/bof/situational_awareness
SA_DIRS := $(sort $(dir $(wildcard src/SA/*/Makefile)))

.PHONY: all clean list

# outname: upstream dir → Empire module_source dir.
# Most match; enumLocalSessions → enumlocalsessions.
outname = $(shell tool=$(1); if [ "$$tool" = "enumLocalSessions" ]; then echo enumlocalsessions; else echo "$$tool"; fi)

all:
	@for d in $(SA_DIRS); do \
		tool=$$(basename $$d); \
		out=$(OUTDIR)/$$(if [ "$$tool" = "enumLocalSessions" ]; then echo enumlocalsessions; else echo "$$tool"; fi); \
		echo "Building $$tool → $$out"; \
		$(MAKE) -C $$d all 2>&1 | sed 's/^/  /'; \
		mkdir -p $$out; \
		mv $$d/*.o $$out/ 2>/dev/null; \
	done
	@echo "Done. $(words $(SA_DIRS)) tools built."

clean:
	@for d in $(SA_DIRS); do \
		tool=$$(basename $$d); \
		out=$(OUTDIR)/$$(if [ "$$tool" = "enumLocalSessions" ]; then echo enumlocalsessions; else echo "$$tool"; fi); \
		rm -f $$out/*.o; \
		rm -f $$d/*.o; \
	done
	@echo "Cleaned."

list:
	@for d in $(SA_DIRS); do echo $$(basename $$d); done
