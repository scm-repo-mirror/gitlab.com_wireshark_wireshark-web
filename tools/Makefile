WML=/usr/local/bin/wml
WMLFLAGS=-I ../include -W 2,-X3242

STAGING_DEST=/web/staging.wireshark.org/docroot/tools/

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	index.html	\
	helpdesk.html	\
	oui-lookup.html	\
	wpa-psk.html

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
