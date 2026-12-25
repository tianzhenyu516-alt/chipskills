# Publishing checklist (discoverability pack)

Goal: be findable. On GitHub, search ranking = name keywords + description +
topics + README keywords + stars/activity. A pretty name alone does not bring
stars; the pack below is what makes a repo searchable.

## 1. ChipSkills (upgrade the existing repo, don't start from zero)

- Rename `ai-agent-skills-toolkit` -> `chipskills`
  (Settings -> Repository name -> Rename; old URL redirects automatically,
  stars/forks/history are kept).
- Push this repo's contents; move non-embedded skills (code-review,
  data-science, workflow) under `extras/` or keep them in a separate repo.
- Description (copy-paste):
  `Teach your AI coding agent embedded development — 18 skills for STM32, ESP32-S3, MSPM0, K230, OpenMV, FreeRTOS, Keil, PlatformIO. One-click installer for Claude Code / Kilo / Codex.`
- Topics (copy-paste, space separated in the UI):
  `claude-code codex ai-agent agent-skills embedded-systems stm32 esp32 esp32-s3 freertos platformio keil openmv k230 mspm0 rt-thread embedded-linux firmware microcontroller`
- Pin the repo on the profile. Add a social preview image
  (Settings -> Social preview) — a simple banner with the tagline.
- Cut a Release `v0.2.0` with `chipskills.zip` attached so people can
  download without git.
- README first screen already carries the search keywords; keep the
  "STM32 / ESP32-S3 / MSPM0 / K230 / OpenMV" line near the top.

## 2. Projects repo (rename to a mass-market, searchable name)

Current: `embedded-systems-and-engineering-projects` (too long, no brand needed)

Candidates (no personal name, built from words people actually search):
- `awesome-embedded-projects` — `awesome-` is GitHub's best-known prefix for
  collections; highest click/search recognition. Note: it usually implies a
  curated list, so the README should frame it as a project collection.
- `embedded-projects-hub` — short, generic, clearly a collection.
- `stm32-embedded-projects` — STM32 is the single most-searched embedded
  keyword; narrower, but matches the bulk of the content.

- Description (copy-paste):
  `Embedded systems projects: STM32, ESP32, MSPM0, K230/OpenMV vision, robotics, control and IoT — source code, schematics notes and write-ups.`
- Topics:
  `embedded-systems stm32 esp32 mspm0 k230 openmv robotics computer-vision pid-control iot freertos microcontroller electronic-design`
- README: add an English title + one-paragraph English intro at the top
  (keep the Chinese body below), so search engines and non-Chinese visitors
  land on keywords they understand.
- Pin it next to ChipSkills on the profile.

## 3. After publishing

- Share the ChipSkills link where embedded + AI users gather (forums,
  Discord/Telegram groups, Bilibili/Zhihu posts with a demo GIF).
- Reply to issues fast in the first weeks; activity feeds trending.
- Each new chip skill = a release note; releases bring returning visitors.
