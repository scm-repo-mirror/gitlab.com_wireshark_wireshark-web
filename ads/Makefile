STAGING_DEST=/web/staging.wireshark.org/docroot/ads

BANNERS=$(wildcard banner.*.png)
INC_FILES=\
	airpcap-qa160x600.inc	\
	airpcap-qa728x90.inc	\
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

