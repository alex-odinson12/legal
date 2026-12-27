# ASVAB Prep & Practice Test – iOS legal pages

Bundle: com.enlistprep.app. App Store name: ASVAB Prep & Practice Test (Home Screen: ASVAB Prep).

Source of truth: source/en/*.md (English only). Edit the Markdown, then run:

    python3 build.py --effective-date YYYY-MM-DD

Requires Python Markdown. Commit Markdown and generated HTML together. Use the real publication date. The build command never publishes.

Stable public paths: /legal/enlistprep/ios/en/<privacy|terms|support>/. The app build and the App Store listing reference them; do not rename them. No JavaScript, analytics, external fonts or cookies.

Every factual statement is checked against the app code; the evidence lives with the project notes: ASVAB_Prep_2026-12-24/stage6_store/legal/EVIDENCE_legal_2026-12-27.md and stage6_store/FACTS_code_2026-12-27.md.
