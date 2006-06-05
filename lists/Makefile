WML=/usr/local/bin/wml
WMLFLAGS=-I ../include

STAGING_DEST=/web/staging.wireshark.org/lists/

.SUFFIXES: .wml .tmpl
.wml.tmpl: $(@@:.tmpl=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.tmpl

PAGES=\
	index.tmpl	\

$(PAGES): ../include/pageparts.wml

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(EXTRA_FILES) $(STAGING_DEST)
	@ echo Staging site ready for review

