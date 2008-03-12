WML=/usr/local/bin/wml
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

downloads.js: downloads.wml ../include/versions.wml

all: $(SCRIPTS)

stage-build: all
	@ for script in $(SCRIPTS) ; do \
		./jsmin.py < $$script > $(STAGING_DEST)/$$script ; \
	done

