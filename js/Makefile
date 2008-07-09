WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/js

.SUFFIXES: .wml .js
.wml.js: $(@@:.js=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.js

SCRIPTS=\
	common.js	\
	downloads.js	\
	menu.js		\

# Requires GNU make
CUR_WIN32_VERSION=$(shell $(STAGING_DEST)/include/cur_version win32)

downloads.js: downloads.wml ../include/versions.wml

all: $(SCRIPTS)

stage-build: all
	@ for script in $(SCRIPTS) ; do \
		./jsmin.py < $$script > $(STAGING_DEST)/$$script ; \
	done
	cd $(STAGING_DEST)
	rm -f downloads-$(CUR_WIN32_VERSION).js
	ln -s ./downloads.js downloads-$(CUR_WIN32_VERSION).js

