# Aurora Borealis Forecast Alert – iOS legal pages

Bundle: com.aurora.forecast.app. App Store name: Aurora Borealis Forecast Alert (Home Screen: Aurora).

Source of truth: source/en/*.md (English only). Edit the Markdown, then run:

    python3 build.py --effective-date YYYY-MM-DD

Requires Python Markdown. Commit Markdown and generated HTML together. Use the real publication date. The build command never publishes.

Stable public paths: /legal/aurora/ios/en/<privacy|terms|support>/. The app build and the App Store listing reference them; do not rename them. No JavaScript, analytics, external fonts or cookies.
