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
	20060607.html	\
	20060621.html	\
	20060704.html	\
	20060714.html	\
	20060717.html	\
	20060823.html	\
	20060918.html	\
	20061023.html	\
	20061031.html	\
	20061114.html	\
	index.html

index.html: .

$(PAGES): ../include/pageparts.wml ../make-news.py

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
