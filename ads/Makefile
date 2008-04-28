STAGING_DEST=/web/staging.wireshark.org/docroot/ads

INC_FILES=\
	airpcap-qa160x600.inc	\
	airpcap-qa728x90.inc	\
	banner.v01.png		\
	banner.v02.png		\
	banner.v03.png		\
	banner.v04.png		\
	banner.v05.png		\
	banner.v06.png		\
	banner.v07.png		\
	banner.fp01.png		\
	banner.fp02.png		\
	banner.fp03.png		\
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

