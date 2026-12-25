Корпус в режиме OKF 0.3 (`okf_version: "0.3"` в корневом [index.md](index.md)). Считал по файлам и frontmatter, сверял с `bin/wiki/status`, `okf-scan` и [журналом](knowledge/log.md).

## Коротко

| Вопрос | Ответ |
| --- | --- |
| Markdown-файлов в `knowledge/` | **116** |
| Распределение по статусам | поле `status` **не заполнено ни на одной странице**; `okf-scan` трактует отсутствие как `stable` — 109/109, `deprecated` — 0, `draft` — 0 |
| Устарело (`stale_after` прошло) | **0** — поля `stale_after` нет ни на одной странице |
| Единиц источников в `raw/` | **1** — `raw/2026-11-30-smm-bible-6786b39/` (`type: Source`, получен 2026-11-30) |

## Из чего состоят 116 файлов

- **105 страниц знаний** (`type: Page`) в семи разделах: platforms 22, mechanics 17, content 16, operations 15, growth 13, strategy 12, analytics 10. Совпадает с записью журнала от 2026-11-30 о «105 страницах в семи разделах» ([log.md](knowledge/log.md)).
- **1 глоссарий** ([GLOSSARY.md](knowledge/GLOSSARY.md), `type: Glossary`) и **1 схема** ([SCHEMA.md](knowledge/SCHEMA.md), `type: Schema`).
- **8 файлов без frontmatter** — навигация и журнал: [knowledge/index.md](knowledge/index.md), [log.md](knowledge/log.md) и по `index.md` в каждом разделе. `okf-scan` их не описывает, поэтому в его выводе 109, а не 116: 107 концепций `knowledge/` + 2 README в `raw/`.

## Статус, свежесть, доверие

- **Статус.** Ни на одной из 116 страниц нет явного `status`; `scan.py` апстрима подставляет `stable` при пустом значении ([scan.py:187](bin/wiki/okf-source/skills/okf-consume/scripts/scan.py)). `superseded_by` тоже нигде нет. То есть формально все страницы «stable», но это значение по умолчанию, а не объявленное.
- **Устаревание.** Поля `stale_after` нет ни на одной странице, поэтому на дату 2026-12-19 устаревших — 0. Это значит лишь, что срок никто не выставлял (по контракту его ставит человек или источник), а не что свежесть подтверждена. Сам корпус — снимок руководства SMM Bible на commit `6786b39` от 2026-11-30; [индекс знаний](knowledge/index.md) прямо говорит, что сведения о площадках, сервисах, ценах и законах — снимок на дату источника и текущее состояние не подтверждают. Отдельные страницы платформ имеют внутренние даты проверки 20–23 ноября 2026 года.
- **Доверие.** Поля `verified` нет ни на одной странице — все 109 концепций в классе ⚪ «не проверена». `generated` заполнен на 105 страницах знаний: `agent:wiki-ingest`, 2026-11-30 (07:55–08:03 UTC); у глоссария, схемы, индексов и журнала его нет.

## Источники

Единица raw одна — [снимок docs/ SMM Bible](raw/2026-11-30-smm-bible-6786b39/README.md): 227 файлов, из них 218 Markdown. [raw/README.md](raw/README.md) — страница с правилами хранения (`type: Page`), не единица.

Как страницы опираются на снимок (мой подсчёт по `sources`): 105 страниц знаний ссылаются на **302 записи**, которые указывают на **200 различных файлов** внутри `docs/` снимка; все 200 существуют на диске. Внешних ресурсов среди них нет. Глоссарий, схема, индексы и журнал `sources` не имеют.

## Попутное наблюдение

`bin/wiki/status` показывает 764 ошибки ссылок — все (`E_LINK_MISSING`) в `raw/` внутри неизменённого снимка: это站点-ссылки вида `/guide/...`, `/mechanics/...` из VitePress, о чём предупреждает README единицы. В `knowledge/` замечаний нет.

## Проверка okf-scan

Запущен по всем страницам с `--now 2026-12-19T00:00:00Z` (системные часы показывают 2026-12-25, но результат от даты не зависит — `stale_after` нигде нет).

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
