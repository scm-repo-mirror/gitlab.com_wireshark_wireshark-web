WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/js

.SUFFIXES: .wml .js
.wml.js: $(@@:.js=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.js

SCRIPTS=\
	common.js			\
	downloads.js			\
	jquery-1.2.6.min.js		\
	jquery-ui-core+tabs+accordion-1.6r4.js	\
	jquery-ui-core+tabs-1.6r4.js	\
	jquery.pngFix.js 		\
	news.js				\
        jquery.hoverIntent.minified.js  \
        superfish.js                    \


# Requires GNU make
CUR_WIN32_VERSION=$(shell ../include/cur-version win32)

downloads.js: downloads.wml ../include/versions.wml
news.js: news.wml ../make-news.py

all: $(SCRIPTS)

stage-build: all
	@ for script in $(SCRIPTS) ; do \
		./jsmin.py < $$script > $(STAGING_DEST)/$$script ; \
	done
	rm -f $(STAGING_DEST)/downloads-$(CUR_WIN32_VERSION).js
	cp $(STAGING_DEST)/downloads.js \
		$(STAGING_DEST)/downloads-$(CUR_WIN32_VERSION).js
