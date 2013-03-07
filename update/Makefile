WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/update

.SUFFIXES: .wml .xml
.wml.html: $(@@:.xml=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	development.xml	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
