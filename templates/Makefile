WML=/usr/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/templates/

.SUFFIXES: .wml .mrc .tmpl
.wml.mrc: $(@@:.mrc=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml | \
		sed -e 's:\$$.ajax:\$$\$$.ajax:g' | \
		sed -e 's:\$$(:\$$\$$(:g' \
		> $*.mrc


.wml.tmpl: $(@@:.tmpl=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.tmpl

PAGES=\
	archive.mrc	\
	archive-old.mrc	\
	list-idx.tmpl	\
	list-idx-old.tmpl	\
	rss.mrc		\

$(PAGES): ../include/pageparts.wml Makefile

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)/

