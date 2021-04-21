
# Requires GNU make

OUTDIR=..

TMPLFILE=$(OUTDIR)/../../templates/filter-page-template.html

YAMLDIRS=$(wildcard ?)

PROTOS=$(basename $(wildcard ?/*.yml))

HTMLDIRS=$(addprefix $(OUTDIR)/, $(YAMLDIRS))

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
define YAML_TO_HTML_template
$$(OUTDIR)/$(1)/%.html: $(1)/%.yml create-filter-page.py
	./create-filter-page.py $$< $$(TMPLFILE) > $$@ || ( rm -f $$@ ; exit 1 )
endef

$(foreach dfdir,$(YAMLDIRS),$(eval $(call YAML_TO_HTML_template,$(dfdir))))
