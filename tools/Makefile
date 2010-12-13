WML=/usr/bin/wml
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
	modelines.html	\
	string-cf.html	\
	v46status.html	\
	wpa-psk.html

JSLIBS=\
	pbkdf2.js	\
	sha1.js

$(PAGES): ../include/pageparts.wml

all: $(PAGES) $(JSLIBS)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
	@ for jslib in $(JSLIBS) ; do \
		../js/jsmin.py < $$jslib > $(STAGING_DEST)/$$jslib ; \
	done

