import os
from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        readme_path = os.path.abspath("README.md")
        image_path = os.path.abspath("zigzag_rolling.jpg")

        with open(readme_path, 'r') as f:
            content = f.read()

        # Slightly better mock rendering
        html_content = f"""
        <html>
        <head>
            <style>
                body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; padding: 45px; max-width: 880px; margin: auto; line-height: 1.5; }}
                img {{ max-width: 100%; height: auto; display: block; margin-bottom: 16px; }}
                h1, h2 {{ border-bottom: 1px solid #eaecef; padding-bottom: .3em; }}
                table {{ border-spacing: 0; border-collapse: collapse; width: 100%; margin-bottom: 16px; }}
                th, td {{ border: 1px solid #dfe2e5; padding: 6px 13px; }}
                pre {{ background-color: #f6f8fa; padding: 16px; border-radius: 3px; overflow: auto; }}
            </style>
        </head>
        <body>
            {content.replace('# ', '<h1>').replace('## ', '<h2>').replace('### ', '<h3>').replace('<img src="zigzag_rolling.jpg"', f'<img src="file://{image_path}"')}
        </body>
        </html>
        """

        with open("verification/preview.html", "w") as f:
            f.write(html_content)

        page.goto(f"file://{os.path.abspath('verification/preview.html')}")
        page.screenshot(path="verification/readme_preview_v2.png", full_page=True)
        browser.close()

if __name__ == "__main__":
    verify()
