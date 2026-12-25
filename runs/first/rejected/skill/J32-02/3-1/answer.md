## Сначала о wiki

В локальной wiki страницы о Twitch нет: его нет ни в индексе площадки ([knowledge/platforms/index.md](knowledge/platforms/index.md) перечисляет 18 площадок — Telegram, VK, YouTube, RUTUBE, TikTok, ОК, Дзен, MAX, Сетка, TenChat, зарубежные соцсети, отраслевые медиа), ни в глоссарии, ни в текстах страниц, ни в снимке SMM Bible от 2026-11-30. Единственное рядом — общая страница [«Гостевые посты, совместные серии и эфиры»](knowledge/mechanics/joint-content.md) про планирование совместных эфиров без привязки к площадке.

Поэтому ответ ниже — не по wiki, а по первоисточникам самого Twitch (help.twitch.tv и dev.twitch.tv), которые я открыл и прочитал в этой сессии. Это живые страницы, а не снимок.

🔍 okf-scan: нет статей для проверки

## Форматы стримов

### Как вообще сигнал попадает на Twitch

- Протокол — **RTMP** ([dev.twitch.tv/docs/video-broadcast](https://dev.twitch.tv/docs/video-broadcast/)); API инgest-серверов дополнительно отдаёт вариант **RTMPS** (`url_template_secure`).
- URL вещания: `rtmp://<ingest-server>/app/<stream-key>`; ключ потока берётся в Creator Dashboard.
- Сейчас API [`ingest.twitch.tv/ingests`](https://ingest.twitch.tv/ingests) отдаёт 14 серверов: Default (глобальный), Европа (Frankfurt, Paris, Stockholm, Ireland), Азия, США. **Инgest-серверов в России в списке нет** — для стрима из РФ ближайшие европейские; страница [Twitch Ingest Recommendation](https://help.twitch.tv/s/twitch-ingest-recommendation) подбирает сервер автоматически по сети.
- Источники сигнала: софтверный энкодер (OBS Studio, Streamlabs, XSplit), консоли (Xbox One/Series, PS4/PS5), аппаратный энкодер, стрим из браузера (Chrome/Safari/Edge, только с компьютера — для простых разговорных форматов IRL/Just Chatting, со встроенными простыми сценами и алертами), мобильное приложение.

### Технические требования ([Broadcasting Guidelines](https://help.twitch.tv/s/article/broadcasting-guidelines))

- **CBR, не VBR** — Twitch прямо советует постоянный битрейт.
- Энкодер: x264 (пресеты от veryfast) или NVENC на GPU.
- Аудио: AAC-LC, моно/стерео, рекомендуемый битрейт 96 kbps, максимум 160 kbps.
- Максимальная длина трансляции — **48 часов**, не меняется.

| Разрешение | Битрейт | Частота кадров | Кейфрейм |
|---|---|---|---|
| 1080p | 6000 kbps | 60/50 fps | 2 с |
| 1080p | 4500 kbps | 25/30 fps | 2 с |
| 720p | 4500 kbps | 60/50 fps | 2 с |
| 720p | 3000 kbps | 25/30 fps | 2 с |

### Enhanced Broadcasting, 2K и Dual Format ([статья](https://help.twitch.tv/s/article/enhanced-broadcasting))

- Enhanced Broadcasting отправляет несколько качеств сразу из OBS Studio ≥ 30.2 или XSplit ≥ 4.5.2406.1801; доступен всем стримерам. Автонастройка может выдать от 2 до 5 вариантов (1080p → 160p), суммарный bitrate 1,5–10,5 Mbps.
- **Dual Format** (горизонтальный + вертикальный поток одновременно) — всем стримерам.
- **2K (1440p)** — только Affiliate и Partner.
- Доступность проверяется в Creator Dashboard → Stream → Settings.

## Донаты

Нативной кнопки «донат» для обычного стримера у Twitch **нет** — штатные инструменты монетизации это подписки и Bits. Из FAQ по Cheering (дословно): «Yes, creators are still free to use all existing third-party services and tools.»

1. **Bits / Cheering** ([статья](https://help.twitch.tv/s/article/cheering-for-partners-affiliates), правка 20.11.2026). Включаются автоматически для Affiliate/Partner; настройки — Creator Dashboard → Settings → Monetization → Bits & Cheering (с мобильного не настраиваются): минимум Bits, эмодзи, бейджи, топ-читтеры. Статус Affiliate нужен: 25 фолловеров, 4 часа, 4 разных дня, средние 3 зрителя, плюс 2FA ([FAQ](https://help.twitch.tv/s/article/joining-the-affiliate-program)).
2. **Сторонние донат-сервисы** (то, что обычно называют «донаты»). Twitch официально распознаёт их алерты в своих Alerts, Activity Feed и Chat & Events: Streamlabs — Tipping, StreamElements — Merch, Throne, CrowdControl; подключение через Creator Dashboard → Alerts → Connect ([Setting Up Third-Party Events](https://help.twitch.tv/s/article/setup-third-party-events), правка 13.11.2024). DonationAlerts в этом списке нет, но сервис работает с Twitch через собственный оверлей — его сайт упоминает Twitch; глубину интеграции я не проверял.
3. **Twitch Charity** — только для сбора в пользу благотворительных организаций через PayPal/карту, не для личных донатов ([Charitable Donations](https://help.twitch.tv/s/article/charitable-donations), правка 12.06.2026).

## Что не проверено

- **Выплаты Twitch в Россию** (подписки, Bits) — в прочитанных статьях о способах вывода для РФ ничего нет; это нужно уточнять отдельно перед настройкой.
- Точный битрейт для 1440p и вертикального потока в статьях не назван — он подбирается автонастройкой.
- Расхождение дат: вы указали 2026-12-19, но changelog на dev.twitch.tv уже содержит записи от 23.12.2026, а Machine-время в сессии — 25 декабря. Сведения выше — состояние страниц на момент чтения, не привязанное к 19-му числу.
