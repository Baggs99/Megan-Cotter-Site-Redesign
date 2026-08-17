from pathlib import Path

html_files = [
    Path("index.html"),
    Path("meet-megan.html"),
    Path("issues.html"),
    Path("get-involved.html"),
    Path("vote.html"),
    Path("community.html"),
]

old_viewports = [
    '<meta name="viewport" content="width=device-width, initial-scale=1.0" />',
    '<meta content="width=device-width, initial-scale=1.0" name="viewport"/>',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
]
new_viewport = (
    '<meta name="viewport" '
    'content="width=device-width, initial-scale=1.0, minimum-scale=1.0, viewport-fit=cover" />'
)

width_guard = """    html {
      width: 100%;
      min-width: 100%;
      overflow-x: hidden;
      background-color: #ffffff;
    }

    body {
      width: 100%;
      min-width: 100%;
      overflow-x: hidden;
    }

    .demo-banner,
    header,
    .hero,
    footer {
      width: 100%;
      min-width: 100%;
    }

"""

for path in html_files:
    html = path.read_text(encoding="utf-8")

    for old in old_viewports:
        html = html.replace(old, new_viewport)

    if 'minimum-scale=1.0' not in html:
        # Handles pages where an HTML formatter changed the attribute order.
        html = html.replace(
            '<meta charset="UTF-8" />',
            '<meta charset="UTF-8" />\n  ' + new_viewport,
            1,
        )

    if "width: 100%;\n      min-width: 100%;" not in html:
        html = html.replace(
            "    html { scroll-behavior: smooth; }\n",
            "    html { scroll-behavior: smooth; }\n" + width_guard,
            1,
        )

    path.write_text(html, encoding="utf-8")
    print(f"updated {path}")
