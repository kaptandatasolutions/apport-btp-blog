# Blog Apport BTP — commandes locales
#   make serve   installe les gems puis lance Jekyll (http://localhost:4000/apport-btp.github.io/)
#   make build   construit le site dans _site/
#   make docker  même chose que serve, sans Ruby installé (Docker requis)
#   make clean   supprime _site et le cache
.DEFAULT_GOAL := serve
BUNDLE ?= bundle
JEKYLL ?= $(BUNDLE) exec jekyll

.PHONY: deps serve build docker clean

deps:
	$(BUNDLE) install

serve: deps
	$(JEKYLL) serve --livereload

build: deps
	JEKYLL_ENV=production $(JEKYLL) build

docker:
	docker run --rm -it -p 4000:4000 -v "$(PWD)":/site -w /site ruby:3.3 \
	  bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"

clean:
	rm -rf _site .jekyll-cache
