STAGING_DEST=/web/staging.wireshark.org/docroot/css

CSS_FILES=\
	aistyle.css	\
	jqui		\
	ws-2.css	\
	ws-2010-01.css	\
	ws-2010-12.css	\
	ws-2011-10.css	\
	ws-wiki-2010-07.css \
	ws-wiki-print-2011-02.css

compress-css: screen.css superfish.css
	cat $^ | java -jar ../wsweb-tools/yuicompressor-2.4.2.jar --type css --line-break 75 > ws-2011-10.css
#	cat $^ > $@

all: $(CSS_FILES)
	@ echo Ready.

stage-build: all
	@ rsync -a $(CSS_FILES) $(STAGING_DEST)/

