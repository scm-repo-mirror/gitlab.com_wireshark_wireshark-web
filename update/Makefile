WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/update

.SUFFIXES: .wml .xml
.wml.xml: $(@@:.xml=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.xml

# Requires GNU make
NOTES=$(wildcard relnotes/wireshark-*.html)

development-win32.xml: development.wml
	$(WML) $(WMLFLAGS) -D target-machine=win32 $^ > $@

development-win64.xml: development.wml
	$(WML) $(WMLFLAGS) -D target-machine=win64 $^ > $@

PAGES=\
	development-win32.xml	\
	development-win64.xml	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/
