from pathlib import Path

html_files = [
    Path("index.html"),
    Path("meet-megan.html"),
    Path("issues.html"),
    Path("get-involved.html"),
    Path("vote.html"),
    Path("community.html"),
]

marker = """    /* ===================================================================
       MOBILE OPTIMIZATIONS
       =================================================================== */"""

responsive_css = """
    /* ===================================================================
       RESPONSIVE OPTIMIZATIONS
       =================================================================== */
    @media (max-width: 1024px) and (min-width: 769px) {
      body {
        overflow-x: hidden;
      }

      .container {
        padding: 0 24px;
      }

      .header-inner {
        max-width: 100%;
        padding: 0 24px;
      }

      .logo-box img {
        height: 88px;
      }

      .nav-menu {
        gap: 16px;
        font-size: 13px;
      }

      .nav-donate {
        padding: 8px 17px;
      }

      .hero {
        height: 430px;
        background-position: 58% center;
      }

      .hero-content {
        padding: 0 34px;
      }

      .hero h1 {
        font-size: clamp(42px, 5vw, 52px);
      }

      .hero p {
        width: min(50vw, 500px);
      }

      .action-grid,
      .deliver-grid {
        gap: 18px;
      }

      .action-card,
      .deliver-card,
      .news-card {
        padding: 26px 18px;
      }

      .prio-grid {
        gap: 18px;
      }

      .prio-card {
        padding: 22px 13px;
      }

      .meet-grid {
        gap: 34px;
      }

      .meet-sidebar {
        width: 280px;
      }

      .quote-grid {
        gap: 24px;
      }
    }

    @media (max-width: 768px) {
      body {
        font-size: 14px;
        overflow-x: hidden;
      }

      .container {
        padding: 0 18px;
      }

      .demo-banner {
        font-size: 12px;
        padding: 7px 14px;
      }

      header {
        padding: 5px 0;
      }

      .header-inner {
        max-width: 100%;
        padding: 0 18px;
        position: relative;
      }

      .logo-box img {
        height: 76px;
      }

      .nav-toggle {
        width: 34px;
        height: 26px;
      }

      .nav-menu {
        gap: 0;
      }

      .nav-menu.active {
        gap: 14px;
      }

      .nav-menu a {
        display: inline-block;
        padding: 6px 0;
      }

      .nav-menu .active {
        padding: 8px 16px;
      }

      .hero {
        height: auto;
        display: block;
        background-color: #ffffff;
        background-size: auto 430px;
        background-position: 70% top;
        background-repeat: no-repeat;
        padding-top: 430px;
      }

      .hero::before {
        height: 430px;
        bottom: auto;
        background: linear-gradient(
          90deg,
          rgba(12, 30, 68, 0.46) 0%,
          rgba(12, 30, 68, 0.22) 38%,
          rgba(12, 30, 68, 0) 70%
        );
      }

      .hero-content {
        background-color: #ffffff;
        box-shadow: 0 -8px 18px rgba(0,0,0,0.06);
        padding: 26px 22px 34px;
      }

      .hero h1 {
        font-size: clamp(34px, 7vw, 44px);
        color: var(--wix-blue);
        max-width: none;
        line-height: 1.05;
        text-shadow: none;
      }

      .hero p {
        width: 100%;
        max-width: 520px;
        background-color: rgba(246, 246, 246, 0.95);
        padding: 14px 18px;
        font-size: 14px;
        line-height: 1.45;
      }

      .section-title,
      .page-title {
        font-size: 34px;
        line-height: 1.15;
        margin-bottom: 32px;
      }

      .about,
      .delivering,
      .priorities,
      .news,
      .endorsements,
      .cta-band {
        padding: 42px 0;
      }

      .about-box {
        padding: 26px 20px;
      }

      .action-grid,
      .deliver-grid,
      .news-grid,
      .logo-grid,
      .action-grid-3,
      .town-boxes {
        grid-template-columns: 1fr;
      }

      .action-grid,
      .deliver-grid,
      .news-grid,
      .logo-grid {
        gap: 20px;
      }

      .action-card,
      .deliver-card,
      .news-card,
      .vote-card-large,
      .vote-card-blue,
      .town-box,
      .action-card-large {
        padding: 24px 20px;
      }

      .prio-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 18px;
      }

      .prio-card {
        width: auto;
        margin-left: 0 !important;
        margin-right: 0 !important;
        padding: 20px 12px;
      }

      .prio-img {
        width: 104px;
        height: 104px;
      }

      .logo-item {
        height: auto;
        min-height: 105px;
      }

      .cta-form {
        width: 100%;
      }

      .cta-form input,
      .btn-solid-white {
        width: 100%;
      }

      .meet-megan-page,
      .issues-page,
      .get-involved-page,
      .vote-page,
      .community-page {
        padding: 42px 20px 55px;
      }

      .meet-grid {
        gap: 28px;
      }

      .sidebar-photo {
        max-height: 560px;
        object-fit: cover;
      }

      .vote-card-large,
      .vote-card-blue {
        width: 100%;
      }

      .quote-grid {
        grid-template-columns: 1fr;
        gap: 22px;
      }

      .quote-card {
        min-height: auto;
        padding: 28px 24px;
      }

      .footer-nav {
        flex-wrap: wrap;
        gap: 12px 18px;
        padding: 0 20px;
      }

      .footer-bottom {
        padding: 0 16px;
      }

      .contact-bubble {
        right: 16px;
        bottom: 14px;
        padding: 11px 18px;
        font-size: 14px;
      }
    }

    @media (max-width: 520px) {
      .demo-banner {
        font-size: 11px;
      }

      .header-inner {
        padding: 0 14px;
      }

      .logo-box img {
        height: 68px;
      }

      .hero {
        background-size: auto 405px;
        background-position: 72% top;
        padding-top: 405px;
      }

      .hero::before {
        height: 405px;
      }

      .hero-content {
        padding: 24px 20px 32px;
      }

      .hero h1 {
        font-size: 34px;
        max-width: none;
        margin-bottom: 12px;
      }

      .hero p {
        width: 100%;
        max-width: none;
        padding: 12px 16px;
        font-size: 13px;
      }

      .section-title,
      .page-title {
        font-size: 30px;
      }

      .prio-grid {
        grid-template-columns: 1fr;
      }

      .social-icons,
      .footer-social {
        gap: 12px;
      }

      .contact-bubble {
        right: 12px;
        bottom: 12px;
      }
    }
"""

for path in html_files:
    html = path.read_text(encoding="utf-8")
    start = html.find(marker)
    if start == -1:
        print(f"marker missing: {path}")
        continue

    end = html.find("</style>", start)
    if end == -1:
        print(f"style close missing: {path}")
        continue

    html = html[:start] + responsive_css + "\n" + html[end:]
    path.write_text(html, encoding="utf-8")
    print(f"updated {path}")
