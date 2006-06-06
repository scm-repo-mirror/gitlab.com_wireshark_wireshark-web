WML=/usr/local/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/download

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	index.html	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
	@ list='$(PAGES)'; for fil in $$list; do \
		chgrp wsweb $(STAGING_DEST)/$$fil ; \
		chmod g+w $(STAGING_DEST)/$$fil ; \
	done;
