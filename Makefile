.PHONY: textbook workbook slides docs docker-image video-image video test clean all level-1 level-1-textbook level-1-workbook

DOCKER_IMG = cahaya-tauhid-build
DOCKER_RUN = docker run --rm -v "$(CURDIR):/data" $(DOCKER_IMG)

PANDOC_FLAGS = \
	--pdf-engine=xelatex \
	--include-in-header=_build/header.tex \
	-V papersize=b5 \
	-V geometry:margin=2cm \
	-V mainfont="TeX Gyre Pagella" \
	-V lang=id \
	--metadata=author="Cahaya Tauhid" \
	--metadata=subject="Bahasa Arab klasik untuk Muslim Indonesia dewasa" \
	--metadata=keywords="bahasa arab,nahwu,shorf,al-jurumiyyah,quran,hadits,kitab klasik,cahaya tauhid"

# Per-pelajaran preview build (artikel)
TEXTBOOK_SRCS = $(wildcard textbook/pelajaran-*/index.md)
TEXTBOOK_PDFS = $(TEXTBOOK_SRCS:.md=.pdf)

WORKBOOK_SRCS = $(wildcard workbook/pelajaran-*/index.md)
WORKBOOK_PDFS = $(WORKBOOK_SRCS:.md=.pdf)

textbook: $(TEXTBOOK_PDFS)
workbook: $(WORKBOOK_PDFS)

textbook/%/index.pdf: textbook/%/index.md _build/header.tex
	$(DOCKER_RUN) pandoc $(PANDOC_FLAGS) $< -o $@

workbook/%/index.pdf: workbook/%/index.md _build/header.tex
	$(DOCKER_RUN) pandoc $(PANDOC_FLAGS) $< -o $@

slides:
	@echo "Slides are HTML — open slides/pelajaran-NN/index.html in a browser"

docker-image:
	docker build -t $(DOCKER_IMG) .

VIDEO_IMG = cahaya-tauhid-video

video-image:
	docker build -t $(VIDEO_IMG) _build/video

VIDEO_RUN = docker run --rm -v "$(CURDIR):/data" $(VIDEO_IMG)
VIDEO_CODE = $(wildcard video/_template/*.py)

# Video per pelajaran, dari suara dan jam adegan yang tersimpan di suara/.
# Semua hasil terkumpul di video/hasil/, bernama sesuai kode videonya.
video: $(patsubst video/%/index.py,video/hasil/%.mp4,$(wildcard video/[0-9]*/index.py))

video/hasil/%.mp4: video/%/index.py video/%/suara/narr.flac video/%/suara/maps.json $(VIDEO_CODE)
	$(VIDEO_RUN) python video/_template/render.py video/$* video

# Buat ulang suara narasi; hasilnya berbeda di setiap pembuatan.
# Contoh: make suara-06a-irab
suara-%:
	$(VIDEO_RUN) python video/_template/suara.py video/$*

test: docker-image textbook/pelajaran-01/index.pdf
	@echo "Test build complete: textbook/pelajaran-01/index.pdf"

# Buku komplit per level (book class, dengan ToC dan chapter)
LEVEL1_TEXTBOOK_SRCS := $(sort $(wildcard textbook/pelajaran-*/index.md))
LEVEL1_WORKBOOK_SRCS := $(sort $(wildcard workbook/pelajaran-*/index.md))

level-1-textbook: textbook/level-1.pdf
level-1-workbook: workbook/level-1.pdf
level-1: level-1-textbook

textbook/level-1.pdf: $(LEVEL1_TEXTBOOK_SRCS) _build/header.tex _build/level-1-frontmatter.md _build/level-1-references.md
	@mkdir -p _build/cache
	@cat _build/level-1-frontmatter.md > _build/cache/level-1-textbook.md
	@for f in $(LEVEL1_TEXTBOOK_SRCS); do \
		echo "" >> _build/cache/level-1-textbook.md; \
		awk 'state==0 && /^---$$/ {state=1; next} state==1 && /^---$$/ {state=2; next} state==1 {next} {print}' $$f >> _build/cache/level-1-textbook.md; \
		echo "" >> _build/cache/level-1-textbook.md; \
	done
	@cat _build/level-1-references.md >> _build/cache/level-1-textbook.md
	$(DOCKER_RUN) pandoc \
		--pdf-engine=xelatex \
		--include-in-header=_build/header.tex \
		--toc \
		_build/cache/level-1-textbook.md \
		-o $@

workbook/level-1.pdf: $(LEVEL1_WORKBOOK_SRCS) _build/header.tex _build/level-1-frontmatter.md _build/level-1-references.md
	@mkdir -p _build/cache
	@cat _build/level-1-frontmatter.md > _build/cache/level-1-workbook.md
	@for f in $(LEVEL1_WORKBOOK_SRCS); do \
		echo "" >> _build/cache/level-1-workbook.md; \
		awk 'state==0 && /^---$$/ {state=1; next} state==1 && /^---$$/ {state=2; next} state==1 {next} {print}' $$f >> _build/cache/level-1-workbook.md; \
		echo "" >> _build/cache/level-1-workbook.md; \
	done
	@cat _build/level-1-references.md >> _build/cache/level-1-workbook.md
	$(DOCKER_RUN) pandoc \
		--pdf-engine=xelatex \
		--include-in-header=_build/header.tex \
		--toc \
		_build/cache/level-1-workbook.md \
		-o $@

# Docs PDFs (desain kurikulum, silabus) -- A4, article
DOCS_PDFS = docs/desain-kurikulum.pdf docs/silabus.pdf

docs: $(DOCS_PDFS)

DOCS_PANDOC_FLAGS = \
	--pdf-engine=xelatex \
	--include-in-header=_build/header.tex \
	--toc

docs/desain-kurikulum.pdf: docs/desain-kurikulum.md _build/desain-kurikulum-frontmatter.md _build/header.tex
	@mkdir -p _build/cache
	@cat _build/desain-kurikulum-frontmatter.md > _build/cache/desain-kurikulum.md
	@echo "" >> _build/cache/desain-kurikulum.md
	@cat docs/desain-kurikulum.md >> _build/cache/desain-kurikulum.md
	$(DOCKER_RUN) pandoc $(DOCS_PANDOC_FLAGS) \
		_build/cache/desain-kurikulum.md -o $@

docs/silabus.pdf: docs/silabus.md _build/silabus-frontmatter.md _build/header.tex
	@mkdir -p _build/cache
	@cat _build/silabus-frontmatter.md > _build/cache/silabus.md
	@echo "" >> _build/cache/silabus.md
	@cat docs/silabus.md >> _build/cache/silabus.md
	$(DOCKER_RUN) pandoc $(DOCS_PANDOC_FLAGS) \
		_build/cache/silabus.md -o $@

clean:
	find textbook -name "*.pdf" -delete 2>/dev/null || true
	find workbook -name "*.pdf" -delete 2>/dev/null || true
	find docs -name "*.pdf" -delete 2>/dev/null || true
	rm -rf _build/cache

all: docker-image textbook workbook docs
