# Skill: /qa [url]

1. If URL provided: fetch page, check HTTP 200, page title exists, no error headers
2. Run `bun test` — report all failures
3. Run `bun run build` if build script exists
4. Report: PASS / WARN / FAIL with specifics

If no URL: run steps 2-3 only.
