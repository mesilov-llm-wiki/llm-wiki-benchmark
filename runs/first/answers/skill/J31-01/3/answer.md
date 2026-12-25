Кратко: в `knowledge/` **116 Markdown-файлов**, ни один не помечен как черновик или устаревший, формально устаревших по дате — **0**, единиц источников в корпусе — **1**. Данные сняты напрямую из frontmatter всех файлов и сверены с `bin/wiki/okf-scan`; дата «сегодня» взята из запроса (2026-12-19, системные часы показывают 2026-12-25 — на результат это не влияет, см. ниже).

## 1. Сколько файлов и как они устроены

116 файлов `.md` (не-Markdown файлов в `knowledge/` нет):

| Каталог | Файлов |
|---|---|
| `knowledge/` (корень: `index.md`, `GLOSSARY.md`, `log.md`, `SCHEMA.md`) | 4 |
| `analytics/` | 11 |
| `content/` | 17 |
| `growth/` | 14 |
| `mechanics/` | 18 |
| `operations/` | 16 |
| `platforms/` | 23 |
| `strategy/` | 13 |

Из них 107 имеют frontmatter (105 `type: Page`, 1 `Glossary`, 1 `Schema`), а 9 — без frontmatter: восемь `index.md` (корневой и семь тематических) и `log.md`. Это навигация и журнал, а не страницы знаний в смысле OKF. Число 105 сходится с записью в [журнале](knowledge/log.md): «создан корпус знаний из 105 страниц в семи разделах».

## 2. Распределение по статусам

| Статус | Страниц | Основание |
|---|---|---|
| `stable` (по умолчанию) | 107 | поле `status` отсутствует во всех 107 frontmatter; OKF трактует пустой статус как `stable` |
| `draft` | 0 | — |
| `deprecated` | 0 | поля `status: deprecated` и `superseded_by` нет ни на одной странице |
| без статуса (нет frontmatter) | 9 | 8 × `index.md`, `log.md` |

То есть ни одна страница не имеет **явно** проставленного `status` — все 107 «stable» только потому, что поле не заполнено.

## 3. Сколько устарело

- По сроку: **0**. Поля `stale_after` нет ни на одной из 116 страниц, поэтому проверка на 2026-12-19 (и на любую другую дату) не может ничего признать устаревшим.
- По статусу: **0** (`deprecated`).
- По замене: **0** (`superseded_by`).

Важная оговорка: «0 устаревших» здесь означает лишь, что сроки никому не назначались, а не что свежесть подтверждена. Все страницы — сводки снимка SMM Bible от 2026-11-30 ([index.md](knowledge/index.md): «Сведения о площадках, сервисах, ценах и законах — снимок на дату источника… Они не подтверждают текущее состояние»; [raw README](raw/2026-11-30-smm-bible-6786b39/README.md): «Дата `retrieved` фиксирует получение, не актуальность сведений»). Проверки `verified` нет ни на одной странице — все 109 просканированных страниц в классе «не проверена». Это не делает их ложными, но и не подтверждает актуальность на сегодня.

## 4. Единицы источников

**1 единица** в `raw/`: `raw/2026-11-30-smm-bible-6786b39/` — снимок каталога `docs/` репозитория SMM Bible (авторы — Хекслет) на commit `6786b39`, `retrieved: 2026-11-30`, 227 файлов по описанию единицы.

Как она используется в знаниях:
- `sources` есть у 105 страниц из 107 (нет у [GLOSSARY.md](knowledge/GLOSSARY.md) и [SCHEMA.md](knowledge/SCHEMA.md));
- всего 302 записи `sources`, все ведут в эту единственную единицу;
- ссылаются на 200 различных файлов снимка, каждый из 302 путей существует на диске — оборванных ссылок на источники нет.

## 5. Проверка okf-scan

Запущено на всех страницах корпуса с `--now 2026-12-19T12:00:00Z`:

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

Почему в ярлыке 109, а не 116: `okf-scan` не описывает файлы `index.md` и `log.md` (навигация и журнал) — их 9; зато добавляет два README в `raw/`. 107 + 2 = 109. Итог сканера (`stale: 0`, `deprecated: 0`, `not_current: 0`) совпадает с моим разбором frontmatter.

## Ограничения

- Подсчёты сделаны по метаданным (frontmatter) и файловой системе; смысл текста и фактическая актуальность сведений не проверялись.
- Поскольку ни у одной страницы нет `stale_after` и `verified`, формальная оценка «свежести» и «доверия» по OKF для этого корпуса ничего не даёт: 0 устаревших = 0 назначенных сроков, а не результат проверки.
- Ответ ничего не менял в файлах wiki.
