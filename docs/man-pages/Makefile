WML=/usr/bin/wml
WMLFLAGS=-I ../../include

STAGING_DEST=/web/staging.wireshark.org/docroot/docs/man-pages/

.SUFFIXES: .wml .html
.wml.html: $(@@:.html=.wml)
	@ echo making $@
	@ rm -f $@
	$(WML) $(WMLFLAGS) $*.wml > $*.html

PAGES=\
	capinfos.html	\
	dftest.html	\
	dumpcap.html	\
	editcap.html	\
	idl2wrs.html	\
	mergecap.html	\
	randpkt.html	\
	rawshark.html	\
	text2pcap.html	\
	tshark.html	\
	wireshark-filter.html	\
	wireshark.html	\
	ws.css		\
	packet-filter.html \
	index.html

index.html: .

index.html: ../../include/pageparts.wml make-man-page-list.py

all: $(PAGES)
	@ echo Local site ready for review

stage-build: all
	@ rsync $(PAGES) $(STAGING_DEST)
