# SPDX-FileCopyrightText: 2023-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# GNU make entry point and staged site-artifact install contract (C3.L3).
# Delegates all build, lint, fuzz, complexity, test, and audit targets to
# Makefile, and adds standard DESTDIR / PREFIX staging for the built site/
# directory so packaging and CI smoke checks can stage a clean FHS tree.

include Makefile

PREFIX ?= /usr/local
DATADIR ?= $(PREFIX)/share/pain001-site

.PHONY: install uninstall

install:
	@test -f site/index.html || $(MAKE) -f Makefile build
	install -d "$(DESTDIR)$(DATADIR)"
	cp -R site/. "$(DESTDIR)$(DATADIR)/"

uninstall:
	rm -rf "$(DESTDIR)$(DATADIR)"
