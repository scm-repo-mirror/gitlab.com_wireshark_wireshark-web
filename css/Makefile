WML=/usr/bin/wml

STAGING_DEST=/web/staging.wireshark.org/docroot/css

.SUFFIXES: .wml .css
.wml.css: $(@@:.css=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.css

CSS_FILES=\
	aistyle.css	\
	jqui		\
	ws-2.css	\
	ws-2010-01.css	\
	ws-2010-03.css

all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync -a $(CSS_FILES) $(STAGING_DEST)/

