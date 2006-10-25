WML=/usr/local/bin/wml
WMLFLAGS=-I ../../include

STAGING_DEST=/web/staging.wireshark.org/docroot/docs/relnotes

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	wireshark-0.99.4.html \
	wireshark-0.99.3.html \
	wireshark-0.99.2.html \
	index.html	\

$(PAGES): ../../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
