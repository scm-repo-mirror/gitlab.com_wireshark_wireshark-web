STAGING_DEST=/web/staging.wireshark.org/docroot/css

CSS_FILES=\
	aistyle.css	\
	jqui		\
	ws-2.css	\
	ws-2010-01.css	\
	ws-2010-03.css	\
	ws-wiki-2010-07.css

ws-2010-03.css: screen.css superfish.css
	cat $^ > $@

all: $(CSS_FILES)
	@ echo Ready.

stage-build: all
	@ rsync -a $(CSS_FILES) $(STAGING_DEST)/

