WML=/usr/bin/wml
WMLFLAGS=-I ./include

STAGING_HOST=gurgle.wireshark.org
STAGING_SITE=/web/staging.wireshark.org
STAGING_DEST=$(STAGING_SITE)/docroot/
LIVE_SITE=/web/www.wireshark.org
LIVE_DEST=$(LIVE_SITE)/docroot/
FAQ_URL=http://anonsvn.wireshark.org/wireshark/trunk/help/faq.py

.NOTPARALLEL:

.SUFFIXES: .wml .html .rss .xml
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html
.wml.rss: $(@@:.rss=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.rss
.wml.xml: $(@@:.xml=.wml)
	@ echo making $@
	@ rm -f $@
	# 3082 = 2048 + 1024 + 8 + 2
	$(WML) $(WMLFLAGS) -W2,-X3082 $*.wml | sed -e 's/@/ [at] /g' > $*.xml

fetch_faq:
	rm faq.py
	wget -nc $(FAQ_URL) || curl -O $(FAQ_URL)
	chmod 755 faq.py

SLOW_SUBDIRS=\
	docs		\
	docs/man-pages	\
	docs/relnotes	\
	lists		\
	news		\
	security
#SLOW_SUBDIRS=

SUBDIRS=\
	ads		\
	css		\
	image		\
	js		\
	tools		\
	templates	\
	university	\
	update		\
	$(SLOW_SUBDIRS)


RSYNC_DIRS=\
	docroot		\
	templates	\

# WLKQXEhlcAzqk0fBsQ5Pw1KUgYk.html : Alexa
PAGES=\
	404.html		\
	about.html		\
	aifooter.html		\
	bibliography.html	\
	develop.html		\
	dl404.html		\
	download.html		\
	export.html		\
	faq.html		\
	faq_plain.html		\
	google793ba3072197916a.html \
	index.html		\
	LiveSearchSiteAuth.xml	\
	migration.html		\
	mirror.html		\
	news.rss		\
	sitemap.xml.gz		\
	wireshark-pad.xml	\
	WLKQXEhlcAzqk0fBsQ5Pw1KUgYk.html \
	y_key_0c22289b6bee39f0.html \

$(PAGES): include/pageparts.wml
about.html: authors.txt getauthors.py
faq.html: fetch_faq
index.html: get-blog-entries.py FORCE
index.html news.rss include/pageparts.wml: make-news.py news
index.html include/pageparts.wml wireshark-pad.xml: include/versions.wml
download.html dl404.html: include/versions.wml include/cur-version
index.html download.html: include/ipv6test.wml

EXTRA_FILES=\
	favicon.ico	\
	robots.txt

all: $(PAGES)
	@ echo Local site ready for review

stage:
	svn commit && \
	ssh $(STAGING_HOST) /web/staging.wireshark.org/stage-build

stage-build: all
	@ rsync $(PAGES) $(EXTRA_FILES) $(STAGING_DEST)
	list='$(SUBDIRS)'; for dir in $$list; do \
		echo "Making $@ in $$dir"; \
		(cd $$dir && $(MAKE) $@) || exit; \
	done;
	@ chgrp -R wsweb $(STAGING_DEST)/*
	@ chmod -R g+w $(STAGING_DEST)/*
	@ echo Staging site ready for review

dfref:
	ssh $(STAGING_HOST) /web/staging.wireshark.org/dfref-build

dfref-build: docs/dfref
	@ rsync $(PAGES) $(EXTRA_FILES) $(STAGING_DEST)
	cd $< && $(MAKE) stage-build
	@ chgrp -R wsweb $(STAGING_DEST)/$<
	@ chmod -R g+w $(STAGING_DEST)/$<
	rsync -rlpgoD $(STAGING_DEST)/$</ $(LIVE_DEST)/$</
	@ echo Display filter reference now live

live:
	ssh $(STAGING_HOST) /web/staging.wireshark.org/live-build

live-build: all
	list='$(RSYNC_DIRS)'; for dir in $$list; do \
		echo "Making $@ in $$dir"; \
		rsync -rlpgoD $(STAGING_SITE)/$$dir/ $(LIVE_SITE)/$$dir/; \
	done;

FORCE:
