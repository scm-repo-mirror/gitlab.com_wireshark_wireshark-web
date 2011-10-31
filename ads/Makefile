STAGING_DEST=/web/staging.wireshark.org/docroot/ads

BANNERS=$(wildcard ad160x600-*.jpg)
INC_FILES=\
	$(BANNERS)		\
	index.html


all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync $(INC_FILES) $(STAGING_DEST)/

