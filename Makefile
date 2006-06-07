WML=/usr/local/bin/wml
WMLFLAGS=-I ./include

STAGING_DEST=/web/staging.wireshark.org/docroot/
LIVE_DEST=/web/www.wireshark.org/docroot-test/

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

SUBDIRS=\
	css		\
	docs		\
	download	\
	image		\
	lists		\
	mhonarc		\

PAGES=\
	about.html	\
	develop.html	\
	faq.html	\
	faq_plain.html	\
	index.html	\
	news.html	\

$(PAGES): include/pageparts.wml
faq.html: faq.py

EXTRA_FILES=\
	favicon.ico	\

all: $(PAGES)
	@ echo Local site ready for review

stage:
	svn commit && \
	ssh staging.wireshark.org /web/staging.wireshark.org/stage-build

stage-build: all
	@ rsync $(PAGES) $(EXTRA_FILES) $(STAGING_DEST)
	list='$(SUBDIRS)'; for dir in $$list; do \
		echo "Making $@ in $$dir"; \
		(cd $$dir && $(MAKE) $@) || exit; \
	done;
	@ chgrp -R wsweb $(STAGING_DEST)
	@ chmod -R g+w $(STAGING_DEST)
	@ echo Staging site ready for review

live:
	ssh staging.wireshark.org /web/staging.wireshark.org/live-build

live-build: all
	@ rsync -rlpgoD $(STAGING_DEST)/ $(LIVE_DEST)/
