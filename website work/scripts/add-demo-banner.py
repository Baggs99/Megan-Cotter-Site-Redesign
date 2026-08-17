from pathlib import Path

html_files = [
    Path("index.html"),
    Path("meet-megan.html"),
    Path("issues.html"),
    Path("get-involved.html"),
    Path("vote.html"),
    Path("community.html"),
]

banner_css = """    .demo-banner {
      background-color: #fff7df;
      color: #1b386f;
      border-bottom: 1px solid rgba(41, 80, 150, 0.2);
      font-size: 13px;
      font-weight: 600;
      line-height: 1.4;
      padding: 9px 20px;
      text-align: center;
    }

    .demo-banner a {
      color: var(--wix-blue);
      text-decoration: underline;
      text-underline-offset: 2px;
    }

"""

banner_html = """<div class="demo-banner">
  Demo redesign concept for portfolio/example use. This is not the official campaign website.
  <a href="https://megancotterri.com" target="_blank" rel="noopener">Visit the official site</a>.
</div>

"""

for path in html_files:
    html = path.read_text(encoding="utf-8")

    if ".demo-banner" not in html:
        html = html.replace(
            "    /* ===================================================================\n       HEADER / NAV",
            banner_css + "    /* ===================================================================\n       HEADER / NAV",
            1,
        )

    if '<div class="demo-banner">' not in html:
        html = html.replace("<body>\n", "<body>\n" + banner_html, 1)

    path.write_text(html, encoding="utf-8")
    print(f"updated {path}")
