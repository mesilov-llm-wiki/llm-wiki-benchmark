Корпус в режиме OKF 0.3 (`index.md` корня: `okf_version: "0.3"`), считал чтением файлов и командами `bin/wiki/status` и `bin/wiki/okf-scan`. Ничего не менял.

## Кратко

| Вопрос | Ответ |
|---|---|
| Markdown-файлов в `knowledge/` | **116** (все файлы там — `.md`) |
| По статусам | **stable — 107, draft — 0, deprecated — 0**; ещё 9 файлов вне статусов |
| Устарело на 2026-12-19 | **0** — ни у одной страницы нет `stale_after` |
| Единиц источников в `raw/` | **1** — `2026-11-30-smm-bible-6786b39` |

## 116 файлов — из чего они состоят

- **105 страниц знаний** (`type: Page`) в семи разделах: platforms 22, mechanics 17, content 16, operations 15, growth 13, strategy 12, analytics 10. Это совпадает с записью в [журнале](knowledge/log.md) от 2026-11-30: «создан корпус знаний из 105 страниц в семи разделах».
- **2 служебные страницы с frontmatter**: [GLOSSARY.md](knowledge/GLOSSARY.md) (`type: Glossary`) и [SCHEMA.md](knowledge/SCHEMA.md) (`type: Schema`).
- **9 файлов без frontmatter**: корневой [index.md](knowledge/index.md), [log.md](knowledge/log.md) и семь `index.md` разделов. Это навигация и журнал, `okf-scan` их как страницы не считает.

`bin/wiki/status` даёт то же: `knowledge_pages: 116`, `orphans: 0`; все 764 ошибки ссылок — в снимке `raw/` ( vitepress-ссылки `/guide/...`), в `knowledge/` их нет.

## Статусы

Ни одна из 107 страниц с frontmatter **не содержит поля `status`** — явных `draft`, `stable` или `deprecated` в корпусе нет. `okf-scan` (upstream `scan.py`) пустой статус трактует как `stable`, поэтому в выводе все 109 строк (105 Page + Glossary + Schema + 2 README в `raw/`) идут как `stable`. Замен (`superseded_by`) нет.

## Устаревание

`stale_after` не задан ни на одной странице, поэтому формально устаревших — **0** на любую дату, включая 2026-12-19. Но это «0 по метаданным», а не подтверждённая свежесть:

- все 109 страниц — `unverified` (⚪): поля `verified` нет нигде, статус доверия по [контракту](.agents/skills/wiki-query/references/contract.md) ставит только человек;
- 105 страниц знаний сгенерированы 2026-11-30 (`generated.at`) из снимка того же дня — на 2026-12-19 это 19 дней;
- сам [индекс знаний](knowledge/index.md) предупреждает, что сведения о площадках, сервисах, ценах и законах — снимок на дату источника и «не подтверждают текущее состояние».

Дата «сегодня» взята из вашего вопроса (`--now 2026-12-19T23:59:59Z`); системные часы показывают 2026-12-25, на результат это не влияет.

## Единицы источников

В `raw/` одна единица — [`raw/2026-11-30-smm-bible-6786b39/`](raw/2026-11-30-smm-bible-6786b39/README.md): снимок каталога `docs/` руководства SMM Bible (Хекслет) на commit `6786b39`, получен 2026-11-30 (`retrieved: "2026-11-30"`). Внутри 227 файлов `docs/` (218 из них `.md`), плюс README единицы.

Дополнительно:
- раскладка **прежняя** (до 0.4): единица лежит прямо в `raw/`, каталогов `raw/sources/` и `raw/research/` нет. [raw.md](.agents/skills/wiki-query/references/raw.md) велит такую раскладку продолжать, не смешивая с новой; `bin/wiki/raw-lint` из-за этого выдаёт `E_RAW_TREE` на `raw/README.md` — ожидаемое следствие прежней схемы, а не дефект содержимого;
- 105 страниц знаний ссылаются на **200 разных файлов** этой единицы через **302 записи** в `sources` (от 1 до 11 источников на страницу, включая два `.xlsx` в `docs/public/downloads/`); у GLOSSARY.md и SCHEMA.md поля `sources` нет.

## Проверка okf-scan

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
