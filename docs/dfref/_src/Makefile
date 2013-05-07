
# Requires GNU make

OUTDIR=..

TMPLFILE=$(OUTDIR)/../../templates/filter-page-template.html

JSONDIRS=$(wildcard ?)

PROTOS=$(basename $(wildcard ?/*.json))

HTMLDIRS=$(addprefix $(OUTDIR)/, $(JSONDIRS))

HTMLFILES=$(addprefix $(OUTDIR)/, $(addsuffix .html, $(PROTOS)))

# Rules

#all-disable:
#	@echo Temporarily disabled.

all: $(HTMLFILES)
	echo $(PROTOS)
	#echo $(HTMLFILES)

.NOTPARALLEL: $(HTMLFILES)

$(HTMLDIRS):
	mkdir -p $(HTMLDIRS)

$(HTMLFILES): $(TMPLFILE) | $(HTMLDIRS)

clean:
	rm -rf $(HTMLDIRS)

# for char in 0 1 2 3 4 5 6 7 8 9 a b c d e f g h i j k l m n o p q r s t u v w x y z ; do printf "../%s/%%.html: %s/%%.yml\n\tmustache \$< \$(TMPLFILE) > \$@ || ( rm -f \$@ ; exit 1 )\n" $char $char; done
define JSON_TO_HTML_template
$$(OUTDIR)/$(1)/%.html: $(1)/%.json create-filter-page.py
	./create-filter-page.py $$< $$(TMPLFILE) > $$@ || ( rm -f $$@ ; exit 1 )
endef

$(foreach dfdir,$(JSONDIRS),$(eval $(call JSON_TO_HTML_template,$(dfdir))))
