WML=/usr/local/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/mhonarc/

.SUFFIXES: .wml .mrc
.wml.mrc: $(@@:.mrc=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.mrc

PAGES=\
	archive.mrc	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
	@ list='$(PAGES)'; for fil in $$list; do \
		chgrp wsweb $(STAGING_DEST)/$$fil ; \
		chmod g+w $(STAGING_DEST)/$$fil ; \
	done;

