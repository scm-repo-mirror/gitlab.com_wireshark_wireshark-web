WML=wml
WMLFLAGS=-I../../include

STAGING_DEST=/web/staging.wireshark.org/docroot/docs/dfref

.SUFFIXES: .pyinc .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) -o $*.html $*.wml

include Makefile.dfilter


PAGES=index.html $(DFILTER_PAGES)

all: $(PAGES)
	@ echo Local site ready for review

$(PAGES): ../../include/pageparts.wml pagetemplate.py

stage-build: all
	@ rsync -R $(PAGES) $(STAGING_DEST)/

clean:
	rm -f $(PAGES)
