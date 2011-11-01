STAGING_DEST=/web/staging.wireshark.org/docroot/css

WS_CSS_FILES=$(wildcard ws-20??-??.css)
WIKI_CSS_FILES=$(wildcard ws-wiki-20??-??.css)
CSS_FILES=\
	$(WS_CSS_FILES)	\
	$(WIKI_CSS_FILES)	\
	aistyle.css	\
	jqui		\
	ws-2.css	\
	ws-wiki-print-2011-02.css

compress-css: screen.css superfish.css
	cat $^ | java -jar ../wsweb-tools/yuicompressor-2.4.2.jar --type css --line-break 75 > ws-2011-10.css
#	cat $^ > $@

compress-jqui: jqui/jquery-ui-1.7.2.custom.css
	cat $^ | java -jar ../wsweb-tools/yuicompressor-2.4.2.jar --type css --line-break 75 > jqui/jqui-1.7.2.custom.css
#	cat $^ > $@

all: $(CSS_FILES)
	@ echo Ready.

stage-build: all
	@ rsync -a --exclude \"*.svn*\" $(CSS_FILES) $(STAGING_DEST)/

