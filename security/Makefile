WML=/usr/local/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/security

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	wnpa-sec-2006-01.html \
	wnpa-sec-2006-02.html \
	wnpa-sec-2006-03.html \
	index.html	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
