STAGING_DEST=/web/staging.wireshark.org/docroot/image

IMAGE_FILES=\
	10GbE_rocket.gif	\
	3plus1_banner.png	\
	AirPcap_device.png	\
	announcement.png	\
	arrows-ffffff.png	\
	banner.png		\
	blank.gif		\
	BOSSIElogo.png		\
	bossie_logo_08.png	\
	btn_demo.gif		\
	btn_demo.png		\
	btn_learn.gif		\
	btn_learn.png		\
	btn_register.gif	\
	btn_sdms.gif		\
	btn_sdms.png		\
	btn_search.png		\
	cace-pilot-icon-72.png	\
	CACE_PILOT_screen.png	\
	CACE_PILOT_screen2.png	\
	CACE_PILOT_screens.gif	\
	cascade_shark_2U.png	\
	cascade_shark_2U.png	\
	cat-powered.gif		\
	cg_fade_bg.png		\
	clear.png		\
	clip.png		\
	cols_2_1_end.png	\
	cols_2_1_repeat.png	\
	cols_thirds_end.png	\
	cols_thirds_repeat.png	\
	col_third_break.png	\
	default.png		\
	dlarrow.png		\
	dummies_book_tmb.png	\
	enhancements_trial.png	\
	entertainment.png	\
	fc_award2.jpg 		\
	feed16.png		\
	front_screen.png	\
	front_screen_full.png	\
	header.jpg		\
	header.png		\
	help.bg.on.png		\
	help.bottom.png		\
	help.top.png		\
	h_aboutwireshark.png	\
	h_devdocs.png		\
	h_download.png		\
	h_enhancements.png	\
	h_faq.png		\
	h_getinvolved.png	\
	h_latestrelease.png	\
	h_mailinglist.png	\
	h_moreresoures.png	\
	h_newsandevents.png	\
	h_onlinetools.png	\
	h_thirdparty.png	\
	h_training.png		\
	h_userdocs.png		\
	h_videos.png		\
	h_wiresharkblog.png	\
	icons.png		\
	icon_comment_good.gif	\
	icon_trial.png		\
	im-in-ur-servr-sniffin-ur-paketz.jpg \
	info.png		\
	infrastructure.png	\
	investigate.png		\
	ipv4.gif		\
	ipv6.gif		\
	ipv6_test_results.gif	\
	LCU_logo_72x72.png	\
	left_menu_sep.png	\
	logo_banner_bg.png	\
	logo_riverbed_150.png	\
	mag_glass.png		\
	nav.bg.png		\
	nav_1.png		\
	nav_1_separator.png	\
	nav_2.png		\
	nav_icon_back.png	\
	nav_icon_left.png	\
	nav_icon_right.png	\
	nav_minitab.png		\
	pin.png			\
	practical-analysis-thumbnail.png \
	practical-analysis2-thumbnail.png \
	protocols.png		\
	rrect-bottom.png	\
	rrect-top.png		\
	rss.gif			\
	shadow.png		\
	sharkfest10site-ad1.png	\
	sharkfest10site-ad2.png \
	sharkfest11_site_banner.png	\
	sharkfest12_site_banner.png	\
	sharkfest_icon.png	\
	shark_appliance.png	\
	shark_appliance_kit.png	\
	slogan.png		\
	snapfiles_freedlbut.gif	\
	softpedia_award.gif	\
	softpedia_award_2.gif	\
	softpedia_award_3.gif	\
	softpedia_award_4.gif	\
	softpedia_award_5.gif	\
	tip.png			\
	tools.png		\
	top_navbar_bg.png	\
	turbocap_card.png	\
	video.png		\
	video1.png		\
	video2.png		\
	video_disappearing_sales_calls_90.png \
	video_DNS_balancer_90.png	\
	video_MissingDownload_264.png	\
	video_MissingDownload_90.png	\
	video_SlowNetwork_264.png	\
	video_SlowNetwork_90.png	\
	video_SlowWebServer_90.png	\
	video_Slow_iSCSI_SAN_90.png	\
	video_SolvingMysteries_264.png	\
	video_SolvingMysteries_90.png	\
	wireshark-toolkit-thumbnail.jpg \
	wireshark.png		\
	wsbadge30.png		\
	wsbadge64.png		\
	wsbadgebug64.png	\
	wsiconinst72.png	\
	wsiconinst80.png	\
	wslogoblue100.png	\
	wslogomedblue100.png	\
	wslogomedblue113.png	\
	wslogomedblue119.png	\
	wslogomedblue150.png	\
	wslogomedblue50.png	\
	wslogomedblue64.png	\
	wslogowhite100.png	\
	wsna-cover.png		\
	wsna-epg-cover.png	\
	wsna-epg-thumbnail.png	\
	wsna-thumbnail.png	\
	wsu-logo-black-72.png	\
	wsu_180x68.png		\
	wsu_logo_black_175.png	\
	wsu_logo_blue_175.png	\
	ws_share_float.png	\
	ws_share_navbar.png	\
        info.png                \
        video.png               \
        wifi-pilot-logo-120x45.png \


all:
	@ echo Nothing to be done for all.

compress-png:
	optipng -o3 -quiet *.png && \
	advpng -z -4 *.png && \
	advdef -z -4 *.png
#	pngcrush -brute *.png

stage-build:
	@ rsync $(IMAGE_FILES) $(STAGING_DEST)/
