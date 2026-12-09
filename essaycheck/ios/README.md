# EssayCheck – iOS legal pages

Bundle: com.essaycheck.ai.app. App Store name: EssayCheck.

Source of truth: source/en/*.md (English only for now). Edit the Markdown, then run:

    python3 build.py --effective-date YYYY-MM-DD

Requires Python Markdown. Commit Markdown and generated HTML together. Use the real publication date. The build command never publishes.

Stable public paths: /legal/essaycheck/ios/en/<privacy|terms|support>/. Do not rename them after an app release references them. No JavaScript, analytics, external fonts or cookies.

Every factual statement is checked against the client and server code; the claim-by-claim evidence lives with the project notes: Plagiarism_AI_Detector_2026-11-24/step14/FACTCHECK_2026-12-09.md (section B – evidence, section A – the 24 problems found and fixed on 09.12.2026).
