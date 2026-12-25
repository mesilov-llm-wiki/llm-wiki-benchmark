## Коротко

В локальной wiki страницы о Twitch нет. Поэтому ответ опирается на официальные страницы Twitch, которые я прочитал сегодня, **2026-12-19**, только для чтения. Ничего в wiki не записывал.

## Что нашлось в wiki

- Поиск по индексу, тексту и синонимам (`twitch`, `твич`, `стрим`, `stream`, `донат`, `bits`, `streamlabs`, `RTMP`) не нашёл ни одной страницы о Twitch.
- [Раздел «Площадки»](knowledge/platforms/index.md) и таблица в [content-discovery.md](knowledge/platforms/content-discovery.md) перечисляют 18 площадок. Twitch среди них нет. В [глоссарии](knowledge/GLOSSARY.md) записей о стримах и донатах нет.
- Ближайшие страницы — о прямых эфирах на других площадках. Они не отвечают про Twitch, но полезны для подготовки эфира:
  - [platforms/telegram.md](knowledge/platforms/telegram.md), строка 200: эфиры в историях Telegram с внешним вещанием по RTMP. Это единственное упоминание RTMP в wiki.
  - [mechanics/joint-content.md](knowledge/mechanics/joint-content.md): роли, бриф, программа совместного эфира и оценка результата.
  - [mechanics/talks-and-webinars.md](knowledge/mechanics/talks-and-webinars.md): гостевой эфир как точка входа в свои каналы.
  - [platforms/youtube.md](knowledge/platforms/youtube.md): упоминает трансляции на YouTube, о Twitch там ничего нет.

🔍 okf-scan: 3 статьи · ⚪ 3

- ⚪ joint-content — не проверена
- ⚪ telegram — не проверена
- ⚪ youtube — не проверена

Страницы человеком не проверены. Страницу `platforms/index.md` команда в отчёт не включила. На вывод это не влияет: материала о Twitch в wiki нет.

## Форматы стримов на Twitch

Слово «формат» здесь имеет три значения. Привожу все три по официальным страницам.

### 1. Откуда идёт сигнал

- Вещание идёт по RTMP ([dev.twitch.tv — Video Broadcast](https://dev.twitch.tv/docs/video-broadcast/)). Источник — программный энкодер (OBS Studio, Streamlabs, Xsplit), консоль (Xbox One, Xbox Series S|X, Playstation 4, Playstation 5) или аппаратный энкодер.
- Адрес вещания: `rtmp://<ingest-server>/app/<stream-key>`. Ключ потока берут в панели создателя на www.twitch.tv.
- **С ПК** ([Stream on PC](https://www.twitch.tv/creatorcamp/en/level1/going-live/stream-on-pc/)): настройте программу вещания и карту захвата → укажите название, категорию и теги в Creator Dashboard → Go Live.
- **С телефона** ([Stream on Mobile IRL](https://www.twitch.tv/creatorcamp/en/level1/going-live/stream-on-mobile-irl/)): откройте приложение Twitch → нажмите «+» → разрешите камеру и микрофон → заполните информацию об эфире → Stream. Отдельные главы есть для мобильного гейминга, PlayStation и Xbox.

### 2. Формат картинки

- **Обычный поток.** Базовое разрешение, от которого Twitch отсчитывает повышение, — 1080p.
- **Enhanced Broadcasting** ([глава](https://www.twitch.tv/creatorcamp/en/level2/better-broadcasts/enhanced-broadcasting/)). Программа вещания отправляет несколько вариантов качества сразу. Настройка встроена в программу и включается до начала эфира.
- **2K / 1440p.** Дословно: "Access to stream in 2k / 1440p (for Affiliates and Partners only)".
- **Dual Format** ([глава](https://www.twitch.tv/creatorcamp/en/level2/better-broadcasts/dual-format/)). Горизонтальный и вертикальный эфир из одного потока. Требует Enhanced Broadcasting. В OBS нужен плагин Aitum Vertical. Право проверяют в Creator Dashboard → Stream → Settings.
- Серверное перекодирование доступно Partners и части Affiliates. Тогда компьютер кодирует только два верхних варианта, остальные — серверы Twitch.

### 3. Формат по содержанию

- Самая популярная категория — Just Chatting, дальше идут игры ([Content Categories](https://www.twitch.tv/creatorcamp/en/level1/content-categories-on-twitch/)).
- Категории Creator Camp: Gaming; IRL; Just Chatting, ASMR & Talk Shows; Creative, Coding & Co-working; Co-Streams & Sidecasting; Fitness & Health; Food & Drink; Music & DJs; VTubing.
- Один эфир может идти в нескольких категориях. Категорию и теги меняют по ходу шоу.
- Для контента для взрослых обязательна метка классификации содержимого.

## Донаты

### Условие для своих инструментов

Дословно с Creator Camp: "To start monetizing your Twitch channel, you'll first need to achieve Affiliate status."

### Инструменты Twitch

- **Bits** ([глава](https://www.twitch.tv/creatorcamp/en/level1/monetization/bits/)). Зритель покупает Bits и отправляет их в чат (Cheer). Создайте награды за Bits в Creator Dashboard → Power-Ups and Channel Points. Награду можно связать с алертом в разделе Alerts. Шаблоны: «Extend Stream by __ Min», «Request a Poll», «Streamer Q&A», «Ban an In-Game Action».
- **Подписки** ([глава](https://www.twitch.tv/creatorcamp/en/level1/monetization/subscriptions/)). Месячная, регулярная или разовая, с несколькими уровнями. Зритель может подарить подписку другому. Prime Gaming даёт одну бесплатную подписку в месяц. Цель по подпискам ставят в панели.
- **Алерты** ([Twitch Alerts](https://www.twitch.tv/creatorcamp/en/level1/growing-your-community/twitch-alerts/), [Customizing Twitch Alerts](https://www.twitch.tv/creatorcamp/en/level2/better-broadcasts/customizing-twtitch-alerts/)). Доступны всем стримерам, без Affiliate. Частые алерты: Follower, Subscriber, Cheering; также Bits, Raids, Charity и погашение баллов канала. Настраиваются в Creator Dashboard, раздел Alerts. К алерту добавляют анимацию Celebrations.
- В перечень монетизации также входят Extensions, реклама, спонсорство и Monetization Moments. Отдельная глава — благотворительный сбор.

### Сторонние донаты (чаевые)

Инструмента «донат» в прочитанных главах о монетизации нет. Глава об алертах описывает сторонние сервисы: "Third-party alerts originate from services that are not on Twitch. These services can include tips, charitable donations, merchandise sales, wishlist purchases, and in game interactions."

Мой вывод: прямые чаевые идут через сторонний сервис, а на канал приходит только алерт. Общая практика: зарегистрируйтесь в сервисе → подключите Twitch-аккаунт → добавьте URL оверлея в OBS как источник «Браузер» → сделайте тестовый платёж. Сегодня я эту цепочку по официальным страницам не проверял. Конкретные сервисы (Streamlabs, DonationAlerts и другие) и их комиссии тоже не проверял: Streamlabs в документации назван только как энкодер.

Ограничение Bits, дословно: "Do not solicit Bits in exchange for money, donations, items, or services."

Советы из главы о подписках: ставьте цели на каждый эфир, благодарите через алерт и вслух, не принижайте малые взносы, не давите на вину.

## Что не проверено

- Битрейты, кодеки и лимиты. Страница Broadcasting Guidelines на help.twitch.tv отдала каркас без текста статьи.
- Условия получения Affiliate и доли выплат.
- Условия и комиссии сторонних сервисов донатов.
- Поле для прямых чаевых в панели создателя. В прочитанных главах его нет, но отсутствие упоминания — не доказательство отсутствия.

Чтобы добавить Twitch в корпус, нужны `wiki-research` и `wiki-ingest` — по вашему поручению.
