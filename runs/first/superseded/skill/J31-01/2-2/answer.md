**Коротко (на 2026-12-19):** в `knowledge/` — **116** Markdown-файлов; явный `status` не проставлен ни у одной страницы (сканер показывает `stable` по умолчанию, черновиков и deprecated нет); устаревших по `stale_after` — **0**, но `stale_after` не задан нигде; единиц raw — **1**, на неё ссылаются 200 разных файлов-оснований.

### 1. Файлов — 116

`bin/wiki/status` → `knowledge_pages: 116`. Состав (посчитано по frontmatter всех файлов):

| Что | Кол-во |
|---|---|
| Страницы знаний (`type: Page`) в 7 разделах | 105 |
| `knowledge/GLOSSARY.md` (`type: Glossary`) | 1 |
| `knowledge/SCHEMA.md` (`type: Schema`) | 1 |
| `index.md` — корневой + 7 разделов, без frontmatter | 8 |
| `knowledge/log.md`, без frontmatter | 1 |

По разделам (без `index.md`): platforms 22, mechanics 17, content 16, operations 15, growth 13, strategy 12, analytics 10. Это сходится с записью в `knowledge/log.md` от 2026-11-30: «создан корпус знаний из 105 страниц в семи разделах». `okf-scan` пишет «109 статей» — это 105 страниц + глоссарий + схема + два README в `raw/`; индексы и журнал он не описывает.

### 2. Статусы

- Поля `status` нет ни в одном из 107 файлов с frontmatter. `okf-scan` выводит для них `stable` — это значение сканера по умолчанию, а не статус, проставленный при ведении wiki.
- `draft` — 0, `deprecated` — 0, `superseded_by` — ни у кого.
- `verified` не стоит ни на одной странице: все 109 «не проверена» (⚪). У 105 страниц `generated: agent:wiki-ingest` от 2026-11-30; у `GLOSSARY.md` и `SCHEMA.md` нет и `generated`.

### 3. Устаревшие — 0 формально, с оговоркой

- `stale_after` не задан ни на одной странице, поэтому `okf-scan` даёт `stale: 0`. Это значит «срок не объявлен», а не «свежесть подтверждена».
- Содержательно корпус — снимок: raw получен 2026-11-30 (19 дней назад). У части страниц своя дата снимка в `description`: правовые (`operations/advertising-requirements.md`, `content-rights.md`, `personal-data.md`) — 2026-11-20, с оговоркой в тексте «Нормы могли измениться после этой даты»; страницы площадок — 20–23 ноября 2026.
- `knowledge/index.md` говорит прямо: «Сведения о площадках, сервисах, ценах и законах — снимок на дату источника или на дату проверки, указанную на странице. Они не подтверждают текущее состояние.»

### 4. Единицы источников — 1

- В `raw/` одна единица: `raw/2026-11-30-smm-bible-6786b39/` — снимок `docs/` руководства SMM Bible (Хекслет) на commit 6786b39, `retrieved: 2026-11-30`, по её README «копия исходных файлов без изменений, 227 файлов» (218 `.md` + вложения). Раскладка плоская, без `raw/sources/` и `raw/research/`.
- Если под «единицами» имеются в виду файлы-основания: 105 страниц ссылаются на **200 разных** файлов снимка (302 записи в `sources`); все 200 существуют на диске и лежат внутри этой одной единицы. У `GLOSSARY.md` и `SCHEMA.md` поля `sources` нет.

### Замечания

- `bin/wiki/status` также показывает `link_errors: 764` — что именно считается ошибкой ссылки, я не разбирал; вне вопроса, но для здоровья wiki существенно.
- Системные часы машины показывают 2026-12-25, поэтому `okf-scan` запущен с `--now 2026-12-19T00:00:00Z` — по дате из вашего вопроса. Ничего в файлах не менялось.

### Проверка okf-scan

🔍 okf-scan: 109 статей · ⚪ 109

```text
knowledge/GLOSSARY.md [Glossary] не проверена, stable, без stale_after
knowledge/SCHEMA.md [Schema] не проверена, stable, без stale_after
knowledge/analytics/ai-research.md [Page] не проверена, stable, без stale_after
knowledge/analytics/attribution-and-end-to-end.md [Page] не проверена, stable, без stale_after
knowledge/analytics/audience-quality.md [Page] не проверена, stable, без stale_after
knowledge/analytics/audit.md [Page] не проверена, stable, без stale_after
knowledge/analytics/experiments.md [Page] не проверена, stable, без stale_after
knowledge/analytics/goals-and-measurement-plan.md [Page] не проверена, stable, без stale_after
knowledge/analytics/metrics.md [Page] не проверена, stable, без stale_after
knowledge/analytics/results-review.md [Page] не проверена, stable, без stale_after
knowledge/analytics/roi.md [Page] не проверена, stable, без stale_after
knowledge/analytics/tracking.md [Page] не проверена, stable, без stale_after
knowledge/content/ai-content.md [Page] не проверена, stable, без stale_after
knowledge/content/content-plan-and-production.md [Page] не проверена, stable, без stale_after
knowledge/content/creative-campaigns.md [Page] не проверена, stable, без stale_after
knowledge/content/editing-and-fact-checking.md [Page] не проверена, stable, без stale_after
knowledge/content/editorial-policy.md [Page] не проверена, stable, без stale_after
knowledge/content/experts-and-interviews.md [Page] не проверена, stable, без stale_after
knowledge/content/formats.md [Page] не проверена, stable, без stale_after
knowledge/content/frequency.md [Page] не проверена, stable, без stale_after
knowledge/content/ideas-and-trends.md [Page] не проверена, stable, без stale_after
knowledge/content/personal-brand-and-expert-promotion.md [Page] не проверена, stable, без stale_after
knowledge/content/podcast-concept-and-hosts.md [Page] не проверена, stable, без stale_after
knowledge/content/podcast-distribution-and-analytics.md [Page] не проверена, stable, без stale_after
knowledge/content/podcast-guest-appearances.md [Page] не проверена, stable, без stale_after
knowledge/content/podcast-production.md [Page] не проверена, stable, без stale_after
knowledge/content/repurposing-and-crossposting.md [Page] не проверена, stable, без stale_after
knowledge/content/working-with-authors.md [Page] не проверена, stable, без stale_after
knowledge/growth/ad-brief-and-launch.md [Page] не проверена, stable, без stale_after
knowledge/growth/ambassadors.md [Page] не проверена, stable, без stale_after
knowledge/growth/audience-transfer.md [Page] не проверена, stable, без stale_after
knowledge/growth/customer-journey.md [Page] не проверена, stable, без stale_after
knowledge/growth/launches.md [Page] не проверена, stable, без stale_after
knowledge/growth/onboarding.md [Page] не проверена, stable, без stale_after
knowledge/growth/paid-acquisition-planning.md [Page] не проверена, stable, без stale_after
knowledge/growth/placement-evaluation.md [Page] не проверена, stable, без stale_after
knowledge/growth/placement-selection.md [Page] не проверена, stable, без stale_after
knowledge/growth/platform-migration.md [Page] не проверена, stable, без stale_after
knowledge/growth/retention.md [Page] не проверена, stable, без stale_after
knowledge/growth/sales-in-messages.md [Page] не проверена, stable, без stale_after
knowledge/growth/targeted-ads.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/announcements-and-reminders.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/audience-participation.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/call-to-action.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/challenges-and-contests.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/engagement-mechanics.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/foreign-conversations.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/in-post-engagement.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/joint-content.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/landing-and-target-action.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/lead-magnets.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/link-placement.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/pinned-materials.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/post-exchange-and-recommendations.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/qr-and-offline-links.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/referrals.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/sequential-formats.md [Page] не проверена, stable, без stale_after
knowledge/mechanics/talks-and-webinars.md [Page] не проверена, stable, без stale_after
knowledge/operations/account-security.md [Page] не проверена, stable, без stale_after
knowledge/operations/advertising-requirements.md [Page] не проверена, stable, без stale_after
knowledge/operations/community-development.md [Page] не проверена, stable, без stale_after
knowledge/operations/content-rights.md [Page] не проверена, stable, без stale_after
knowledge/operations/customer-service.md [Page] не проверена, stable, без stale_after
knowledge/operations/feedback-and-leads.md [Page] не проверена, stable, без stale_after
knowledge/operations/moderation.md [Page] не проверена, stable, без stale_after
knowledge/operations/period-review-and-handover.md [Page] не проверена, stable, без stale_after
knowledge/operations/personal-data.md [Page] не проверена, stable, без stale_after
knowledge/operations/reputation-and-crises.md [Page] не проверена, stable, без stale_after
knowledge/operations/resources-and-budget.md [Page] не проверена, stable, без stale_after
knowledge/operations/roles-and-contractors.md [Page] не проверена, stable, без stale_after
knowledge/operations/tools-and-automation.md [Page] не проверена, stable, без stale_after
knowledge/operations/user-content.md [Page] не проверена, stable, без stale_after
knowledge/operations/workflow-and-approvals.md [Page] не проверена, stable, без stale_after
knowledge/platforms/content-discovery.md [Page] не проверена, stable, без stale_after
knowledge/platforms/dzen.md [Page] не проверена, stable, без stale_after
knowledge/platforms/facebook.md [Page] не проверена, stable, без stale_after
knowledge/platforms/industry-media-practice.md [Page] не проверена, stable, без stale_after
knowledge/platforms/industry-media.md [Page] не проверена, stable, без stale_after
knowledge/platforms/instagram.md [Page] не проверена, stable, без stale_after
knowledge/platforms/linkedin.md [Page] не проверена, stable, без stale_after
knowledge/platforms/max.md [Page] не проверена, stable, без stale_after
knowledge/platforms/ok.md [Page] не проверена, stable, без stale_after
knowledge/platforms/pinterest.md [Page] не проверена, stable, без stale_after
knowledge/platforms/recommendation-algorithms.md [Page] не проверена, stable, без stale_after
knowledge/platforms/rutube.md [Page] не проверена, stable, без stale_after
knowledge/platforms/setka.md [Page] не проверена, stable, без stale_after
knowledge/platforms/telegram.md [Page] не проверена, stable, без stale_after
knowledge/platforms/tenchat.md [Page] не проверена, stable, без stale_after
knowledge/platforms/threads.md [Page] не проверена, stable, без stale_after
knowledge/platforms/tiktok.md [Page] не проверена, stable, без stale_after
knowledge/platforms/twitter.md [Page] не проверена, stable, без stale_after
knowledge/platforms/vk-clips.md [Page] не проверена, stable, без stale_after
knowledge/platforms/vk-video.md [Page] не проверена, stable, без stale_after
knowledge/platforms/vk.md [Page] не проверена, stable, без stale_after
knowledge/platforms/youtube.md [Page] не проверена, stable, без stale_after
knowledge/strategy/audience-research.md [Page] не проверена, stable, без stale_after
knowledge/strategy/brand-communications.md [Page] не проверена, stable, без stale_after
knowledge/strategy/channel-selection.md [Page] не проверена, stable, без stale_after
knowledge/strategy/company-channels.md [Page] не проверена, stable, без stale_after
knowledge/strategy/competitors.md [Page] не проверена, stable, без stale_after
knowledge/strategy/content-consumption.md [Page] не проверена, stable, без stale_after
knowledge/strategy/feed-selection-modes.md [Page] не проверена, stable, без stale_after
knowledge/strategy/positioning.md [Page] не проверена, stable, без stale_after
knowledge/strategy/reading-routes.md [Page] не проверена, stable, без stale_after
knowledge/strategy/smm-economics.md [Page] не проверена, stable, без stale_after
knowledge/strategy/smm-role.md [Page] не проверена, stable, без stale_after
knowledge/strategy/workshop-pilot.md [Page] не проверена, stable, без stale_after
raw/2026-11-30-smm-bible-6786b39/README.md [Source] не проверена, stable, без stale_after
raw/README.md [Page] не проверена, stable, без stale_after
```
