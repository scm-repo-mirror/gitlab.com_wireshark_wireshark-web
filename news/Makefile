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

PAGES=\
	index.html

$(PAGES): ../include/pageparts.wml . ../make-news.py

ARTICLES=\
	20060607.html	\
	20060621.html	\
	20060704.html	\


$(ARTICLES): ../include/pageparts.wml ../make-news.py

all: $(PAGES) $(ARTICLES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
