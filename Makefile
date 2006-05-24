WML=/usr/bin/wml
WMLFLAGS=-I ./include

STAGING_DEST=staging.wireshark.org:/web/staging.wireshark.org/docs/

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

SUBDIRS=\
	css	\
	image	\

PAGES=\
	index.html	\
	index2.html	\

$(PAGES): include/pageparts.wml

EXTRA_FILES=\
	favicon.ico	\

all: $(PAGES)
	@ echo Local site ready for review

stage: all
	rsync $(PAGES) $(EXTRA_FILES) $(STAGING_DEST)
	list='$(SUBDIRS)'; for dir in $$list; do \
		echo "Making $@ in $$dir"; \
		(cd $$dir && $(MAKE) $@) || exit; \
	done;
	@ echo Local site ready for review

