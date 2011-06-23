STAGING_DEST=/web/staging.wireshark.org/docroot/ads

BANNERS=$(wildcard ad160x600-.*.jpg)
INC_FILES=\
	$(BANNERS)		\
	tnt-random160x600.inc	\
	tnt-random728x90.inc	\
	stop-hopping160x600.inc	\
	stop-hopping728x90.inc	\
	training160x600.inc	\
	training728x90.inc	\
	why-mca160x600.inc	\
	why-mca728x90.inc	\
	tntnames.js		\
	mca-small-trans.gif	\
	index.html


all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync $(INC_FILES) $(STAGING_DEST)/

