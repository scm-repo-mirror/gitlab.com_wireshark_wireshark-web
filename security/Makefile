WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/security

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

# Requires GNU make
NOTES=$(wildcard wnpa-sec-*.wml)

PAGES=$(NOTES:.wml=.html) index.html

index.html: $(NOTES) list-advisories

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
