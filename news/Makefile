WML=/usr/local/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/docroot/news/

.SUFFIXES: .py .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

.py.html: $(@@:.html=.py)
	@ echo making $@
	@ rm -f $@
	../make-news.py -f apg $*.py | $(WML) $(WMLFLAGS) > $*.html

# Requires BSD make (pmake)
ARTICLES!=ls *.py

PAGES=$(ARTICLES:.py=.html) index.html

index.html: .

$(PAGES): ../include/pageparts.wml ../make-news.py

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
