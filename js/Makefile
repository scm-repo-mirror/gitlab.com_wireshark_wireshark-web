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

downloads.js: downloads.wml

all: $(SCRIPTS)
	@ echo Nothing to be done for all.

stage-build: all
	@ rsync $(SCRIPTS) $(STAGING_DEST)/

