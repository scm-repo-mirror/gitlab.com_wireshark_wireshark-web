STAGING_DEST=/web/staging.wireshark.org/docroot/css

CSS_FILES=\
	aistyle.css	\
	jqui		\
	print.css	\
	small.css	\
	superfish.css	\
	ws-2.css	\
	ws-201?-??.css

all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync -a $(CSS_FILES) $(STAGING_DEST)/

