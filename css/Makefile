STAGING_DEST=/web/staging.wireshark.org/docroot/css

CSS_FILES=\
	ws-1.css

all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync $(CSS_FILES) $(STAGING_DEST)/
	@ list='$(CSS_FILES)'; for fil in $$list; do \
		chgrp wsweb $(STAGING_DEST)/$$fil ; \
		chmod g+w $(STAGING_DEST)/$$fil ; \
	done;

