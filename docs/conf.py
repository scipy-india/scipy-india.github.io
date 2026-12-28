import sys
import os

# Path for our custom Sphinx extensions
sys.path.insert(0, os.path.abspath("sphinxext"))


def convert_to_markdown(text):
    """Convert inline markdown to HTML for use in Jinja templates"""
    from markdown_it import MarkdownIt

    rendered = MarkdownIt().render(text).strip()
    if rendered.startswith("<p>") and rendered.endswith("</p>"):
        return rendered[3:-4]
    return rendered

project = "SciPy India"
html_title = "SciPy India"
copyright = "2026, The SciPy India team"
author = "The SciPy India team"

html_baseurl = "https://scipy.in/"

# Cloudflare Pages handling
site_baseurl = html_baseurl
_cf_url = os.environ.get("CF_PAGES_URL")
if _cf_url and os.environ.get("CF_PAGES_BRANCH") != "main":
    site_baseurl = f"{_cf_url.rstrip('/')}/"

html_theme = "pydata_sphinx_theme"

extensions = [
    "myst_parser",
    "ablog",
    "sphinx_design",
    "sphinx_copybutton",
    "sphinx_togglebutton",
    "blog_post_grid",
    "past_editions_list",
    "events_feed",
    "sphinxext.opengraph",
    "sphinx_sitemap",
]

# Link previews. Every page uses the card in _static/social, and a post can
# set its own with "og:image: _static/social/<post>.jpg" in its front matter.
ogp_site_url = site_baseurl
ogp_site_name = "SciPy India"
ogp_type = "website"
ogp_image = "_static/social/scipy-india.png"
ogp_image_alt = "SciPy India"
ogp_custom_meta_tags = ['<meta name="twitter:card" content="summary_large_image" />']

# Sitemap at /sitemap.xml. Search and index pages are not worth crawling.
sitemap_url_scheme = "{link}"
sitemap_excludes = ["search.html", "genindex.html"]

html_context = {
    "past_editions": [
        (2009, "/2009"),
        (2010, "/2010"),
        (2011, "/2011"),
        (2012, "/2012"),
        (2013, "/2013"),
        (2014, "/2014"),
        (2015, "/2015"),
        (2016, "/2016"),
        (2017, "/2017"),
        (2018, "/2018"),
        (2019, "/2019"),
        (2020, "/2020"),
        (2021, "/2021"),
    ],
    "partners": [
        {
            "url": "https://www.python.org/psf",
            "logo": "_static/partner-logos/psf.svg",
            "logo_alt": "Python Software Foundation",
            "logo_style": "width: 264px; height: 100px",
            "description": convert_to_markdown(
                "SciPy India is an [official community partner](https://www.python.org/psf/community-partners/)"
                " of the Python Software Foundation."
            ),
        },
        {
            "url": "https://fossunited.org/c/scipy-india",
            "logo_light": "_static/partner-logos/fossunited-dark.svg",
            "logo_dark": "_static/partner-logos/fossunited-light.svg",
            "logo_alt": "FOSS United Foundation",
            "logo_style": "height: 100px",
            "description": convert_to_markdown(
                "We are incubated and supported by [the FOSS United Foundation](https://fossunited.org),"
                " a Section 8 non-profit organisation that aims to promote and strengthen the Free and Open"
                " Source Software (FOSS) ecosystem in India."
            ),
        },
        {
            "full_width": True,
            "logos": [
                {
                    "src": "_static/partner-logos/fossee.svg",
                    "alt": "FOSSEE",
                    "href": "https://fossee.in",
                    "style": "width: 200px",
                },
                {
                    "src": "_static/partner-logos/iitb.svg",
                    "alt": "IIT Bombay",
                    "href": "https://www.iitb.ac.in",
                    "style": "width: 200px",
                },
            ],
            "description": convert_to_markdown(
                "The [FOSSEE project](https://fossee.in) at the Indian Institute of Technology, Bombay offers"
                " hosting for our website domain."
                " [The Indian Institute of Technology, Bombay](https://www.iitb.ac.in) previously hosted"
                " several editions of the conference from 2009 to 2021."
            ),
        },
    ],
}

html_static_path = ["_static"]
# Files in _extra/ are copied after the build and overwrite any generated files
# with the same name. _extra/blog.html replaces ABlog's "All Posts" page with a
# redirect to blog/index.html to keep a single canonical blog listing page.
# Our Cloudflare Pages redirects are also set up in _extra/_redirects, so
# be careful with modifying this.
html_extra_path = ["_extra"]
html_css_files = ["custom.css"]
html_js_files = [("team-shuffle.js", {"defer": "defer"})]
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
html_show_sourcelink = False

html_sidebars = {
    "index": [],
    "contact": [],
    "about": [],
    "past-editions": [],
    "coc": [],
    "events/index": [],
    "blog": [],
    "blog/**": [],
}

myst_enable_extensions = ["colon_fence", "deflist"]

html_logo = "_static/logo.svg"
html_favicon = "_static/logo.svg"

html_theme_options = {
    "logo": {
        "image_light": "_static/logo.svg",
        "image_dark": "_static/logo.svg",
        "alt_text": "SciPy India logo",
    },
    "announcement": (
        "<b>The SciPy India 2026 Conference</b> will be held on 19th–20th December, 2026 at the Indian Institute of Technology, Madras, in Chennai, India! <a href='/2026/'>Visit the conference website</a>"
    ),
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["navbar-icon-links", "theme-switcher"],
    "navbar_persistent": ["search-button"],
    "footer_start": ["copyright"],
    "show_prev_next": False,
    "secondary_sidebar_items": ["page-toc"],
    "icon_links": [
        {
            "name": "Email",
            "url": "mailto:info@scipy.in",
            "icon": "fa-solid fa-envelope",
            "type": "fontawesome",
        },
        {
            "name": "RSS",
            "url": "/atom.xml",
            "icon": "fa-solid fa-rss",
            "type": "fontawesome",
        },
        {
            "name": "GitHub",
            "url": "https://github.com/scipy-india",
            "icon": "fab fa-github",
            "type": "fontawesome",
        },
        {
            "name": "Zulip",
            "url": "https://zulip.scipy.in",
            "icon": "fa-brands fa-zulip",
            "type": "fontawesome",
        },
        {
            "name": "Bluesky",
            "url": "https://bsky.app/profile/scipy.in",
            "icon": "fa-brands fa-bluesky",
            "type": "fontawesome",
        },
        {
            "name": "LinkedIn",
            "url": "https://www.linkedin.com/company/scipyindia",
            "icon": "fab fa-linkedin",
            "type": "fontawesome",
        },
        {
            "name": "Mastodon",
            "url": "https://fosstodon.org/@scipyindia",
            "icon": "fab fa-mastodon",
            "type": "fontawesome",
        },
    ],
    "use_edit_page_button": False,
    "show_toc_level": 2,
    "navigation_with_keys": True,
    "back_to_top_button": True,
}

# ABlog settings
blog_path = "blog"
blog_title = "SciPy India Blog"
blog_baseurl = "https://scipy.in"
blog_feed_fulltext = True
blog_post_pattern = "blog/*.md"

# Add post descriptions to the blog post grid context, because
# ABlog doesn't do this by default.
def _add_post_descriptions(app, _pagename, _templatename, context, _doctree):
    from ablog.blog import Blog

    blog = Blog(app)
    context["post_descriptions"] = {
        post.docname: app.env.metadata.get(post.docname, {}).get("description", "")
        for post in blog.posts
    }


# Cloudflare Pages redirects /page.html to /page, so list the clean URLs in
# the sitemap instead of making crawlers follow a redirect for every page.
def _clean_sitemap_urls(app, exception):
    from pathlib import Path

    sitemap = Path(app.outdir) / app.config.sitemap_filename
    if exception or not sitemap.exists():
        return
    text = sitemap.read_text().replace("index.html</loc>", "</loc>")
    sitemap.write_text(text.replace(".html</loc>", "</loc>"))


# Our blog posts open with a byline, so a link preview built from the first
# paragraph shows the authors' names. Use the post's front matter description.
_page_description = {"text": ""}


def _remember_page_description(app, pagename, _templatename, _context, _doctree):
    _page_description["text"] = app.env.metadata.get(pagename, {}).get("description", "")


def _prefer_front_matter_description():
    import sphinxext.opengraph as opengraph

    if getattr(opengraph.get_description, "_uses_front_matter", False):
        return

    walk_the_page_body = opengraph.get_description

    def get_description(doctree, description_length, known_titles=frozenset()):
        return _page_description["text"] or walk_the_page_body(
            doctree, description_length, known_titles
        )

    get_description._uses_front_matter = True
    opengraph.get_description = get_description


def setup(app):
    app.connect("html-page-context", _add_post_descriptions)
    app.connect("html-page-context", _remember_page_description, priority=400)
    app.connect("build-finished", _clean_sitemap_urls, priority=900)
    _prefer_front_matter_description()
