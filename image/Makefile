STAGING_DEST=/web/staging.wireshark.org/docroot/image

IMAGE_FILES=\
	160x600.gif		\
	468x60.gif		\
	728x90.gif		\
	cacelogo.gif		\
	candygram.png		\
	candygram150.png	\
	candygram113.png	\
	candygram119.png	\
	candygram_fade150.png	\
	candygram_fade100.png	\
	cg_fade_bg.png		\
	front_screen.png	\
	front_screen_full.png	\
	logo_banner_bg.png	\
	stripes.png		\
	stripes_blue.png	\
	top_navbar_bg.png	\
	wslogoblue100.png	\
	wslogomedblue100.png	\
	wslogomedblue113.png	\
	wslogomedblue119.png	\
	wslogomedblue150.png	\
	wslogowhite100.png	\

all:
	@ echo Nothing to be done for all.

stage-build:
	@ rsync $(IMAGE_FILES) $(STAGING_DEST)/
        @ list='$(IMAGE_FILES)'; for fil in $$list; do \
                chgrp wsweb $(STAGING_DEST)/$$fil ; \
                chmod g+w $(STAGING_DEST)/$$fil ; \
	done;
