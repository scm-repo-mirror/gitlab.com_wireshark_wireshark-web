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

LIBS=\
	pbkdf2.js	\
	sha1.js

$(PAGES): ../include/pageparts.wml

all: $(PAGES) $(LIBS)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(LIBS) $(STAGING_DEST)
