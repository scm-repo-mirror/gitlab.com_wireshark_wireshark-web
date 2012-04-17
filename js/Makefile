WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/js

.SUFFIXES: .wml .js
.wml.js: $(@@:.js=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.js

SCRIPTS=\
	adrotate.js			\
	common.js			\
	downloads.js			\
	ipv6wwwtest.js			\
	jq1.3.2+sf+hi.js		\
	jquery-1.3.2.min.js		\
	jquery-ui-1.7.2.all.min.js	\
	jquery.cycle.lite.js		\
	jquery.pngFix.js 		\
	news.js				\
	shareNice.js			\
	superfish+hoverintent.js	\
	v46status.js			\
	webtuna.js

adrotate.js: jquery.cycle.lite.js ad-options.js
	cat $^ > $@

superfish+hoverintent.js: jquery.hoverIntent.minified.js superfish.js
	cat $^ > $@

jq1.3.2+sf+hi.js: jquery-1.3.2.min.js jquery.hoverIntent.minified.js superfish.js
	cat $^ > $@

# Requires GNU make
CUR_VERSION=$(shell ../include/cur-version)

downloads.js: downloads.wml ../include/versions.wml
news.js: news.wml ../make-news.py

all: $(SCRIPTS)

stage-build: all
	@ for script in $(SCRIPTS) ; do \
		./jsmin.py < $$script > $(STAGING_DEST)/$$script ; \
	done
	rm -f $(STAGING_DEST)/downloads-$(CUR_VERSION).js
	cp $(STAGING_DEST)/downloads.js \
		$(STAGING_DEST)/downloads-$(CUR_VERSION).js
