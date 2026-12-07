# BMW iDrive 7 · Приложения для MGU Store

Карты на приборке, предупреждения о камерах, темы, диагностика и мультимедиа для BMW с головным устройством MGU. У каждого проекта есть ссылка на GitHub и пометка о способе установки.

[Как добавить источник](#install) · [Предложить проект](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml) · [Сообщить об изменениях](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml)

<a name="contents"></a>

## Содержание

<!-- index -->

**Репозиториев — 69** · **Разделов — 10** · Редакция от 07.12.2026

| Раздел | Репозиториев |
| --- | ---: |
| [📦 Магазин и сборники приложений](#store) | 10 |
| [🗺️ Карты и навигация](#maps) | 8 |
| [📷 Камеры, ограничения скорости и АЗС](#cameras) | 5 |
| [🎨 Темы приборной панели](#themes) | 8 |
| [📊 Показания приборки и проекция HUD](#hud) | 7 |
| [🔧 Диагностика и телеметрия](#diagnostics) | 7 |
| [🎬 Музыка, видео и браузер](#media) | 8 |
| [🌐 VPN и сеть](#network) | 7 |
| [💡 Комфорт, звук и умный дом](#comfort) | 5 |
| [🎮 Игры](#games) | 4 |

<!-- /index -->

<a name="install"></a>

## Как добавить источник в MGU Store

1. Найдите приложение ниже и откройте ссылку под описанием. Сверьте прошивку, тип приборки и необходимые компоненты с инструкцией автора.
2. В установленном [MGU Store](https://github.com/robertnisipeanu/mgu-store#sources) откройте **Settings → Add source**. В некоторых версиях кнопка находится в разделе **Sources**. Если источник уже есть, откройте его.
3. Введите короткий адрес, например `robertnisipeanu/idrive-apps`, или вставьте полную ссылку GitHub. Выберите канал, указанный рядом с названием проекта.
4. Найдите нужное приложение в магазине. Если в нескольких источниках есть один и тот же пакет, выберите, откуда будете получать обновления.

| Пометка | Что выбрать |
| --- | --- |
| `main` | В меню Branch выбрать ветку `main`. |
| `Releases` | Получать пакеты из опубликованных релизов. |
| `Tags` | Следить за версиями, отмеченными тегами. |
| `USB` | Скачать архив по инструкции автора и подготовить флешку. |
| `Исходники` | Здесь лежит код. Смотрите описание сборки или ссылку на готовый пакет. |
| `Справка` | Открыть документацию или подборку в браузере. |
| `Уточнить` | Способ установки пока не подтверждён. Проверьте инструкцию автора. |

> В машину добавляйте адрес конкретного проекта. Этот каталог служит справочником. Приложения сторонние, а сведения о совместимости основаны на описаниях авторов. Устанавливайте и проверяйте их на стоянке.

[К разделам ↑](#contents)

<!-- projects -->

<a name="store"></a>

## 📦 Магазин и сборники приложений

> Если магазин ещё не установлен, начните с инструкции MGU Store. Для поиска по скриншотам есть [отдельный каталог на русском](https://maestromikael.github.io/mgu-apps-catalog/).

- **MGU Store** · `Справка`<br>
  Магазин для установки и обновления приложений на MGU. Автор объясняет, как впервые установить магазин, подключить источники и управлять им с телефона.<br>
  [robertnisipeanu/mgu-store](https://github.com/robertnisipeanu/mgu-store)

- **Каталог приложений на русском** · `Releases`<br>
  Поиск приложений по функциям, скриншотам и совместимости с iDrive 7 и 8. В релизе catalog собраны готовые пакеты. У остальных приложений указан источник автора.<br>
  [MaestroMikael/mgu-apps-catalog](https://github.com/MaestroMikael/mgu-apps-catalog)

- **Awesome BMW MGU** · `Справка`<br>
  Подборка приложений, инструментов и материалов для разработчиков с пометками о совместимости.<br>
  [FidelisClayton/awesome-bmw-mgu](https://github.com/FidelisClayton/awesome-bmw-mgu)

- **AQ MGU** · `Releases`<br>
  Большой сборник для iDrive 7 и 8. Готовые пакеты доступны через Releases. Для iDrive 7 также есть ветка main, для игр — games.<br>
  [tiraUnderCode23/AQ_MGU](https://github.com/tiraUnderCode23/AQ_MGU)

- **Приложения на русском** · `main`<br>
  Русские версии тем, виджетов, диагностических утилит и приложений для управления подсветкой и сиденьями.<br>
  [DarkMuse1/idrive7-apps-ru](https://github.com/DarkMuse1/idrive7-apps-ru)

- **Яндекс Стрелка с интерфейсом «Маяк» и мультимедиа** · `Releases`<br>
  Предупреждения о камерах с офлайн-базой, Bimmer Code, RideTube, VK Видео и RUTUBE.<br>
  [istt1899/x3](https://github.com/istt1899/x3)

- **Приложения для BMW 3-й серии** · `main`<br>
  Анимированные заставки на главном экране, тексты песен Spotify на приборке, управление подсветкой и подогревом.<br>
  [NamelsMissing/mgu-apps](https://github.com/NamelsMissing/mgu-apps)

- **iDrive Custom Apps** · `main`<br>
  M Vitals, Redline, замеры разгона и диагностика. Здесь же лежат движок отрисовки и инструменты, которые нужны некоторым сторонним приложениям.<br>
  [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps)

- **DimonPrograms** · `main`<br>
  Показывает параметры двигателя в реальном времени, читает ошибки, измеряет разгон и время круга.<br>
  [DimonPrograms/dimonprograms-apps](https://github.com/DimonPrograms/dimonprograms-apps)

- **IterioDev** · `Tags`<br>
  Drive Recorder, вывод камеры при повороте и трансляция экрана. Поддержка iDrive 7 зависит от конкретного приложения и версии. Часть пакетов доступна только для iDrive 8.<br>
  [IterioDev/car-apps](https://github.com/IterioDev/car-apps)

[К разделам ↑](#contents)

<a name="maps"></a>

## 🗺️ Карты и навигация

> Для **Яндекс Карт на приборке** начните с Maps on Cluster. Если значок машины смещён, проверьте версию службы `waze-on-cluster` перед установкой исправлений. Если карта видна, но стрелок нет, откройте настройку карточки манёвра и нажмите «Показать пример». Так можно проверить, видна ли сама карточка. Для подсказок на маршруте нужны данные о манёврах. [Настройки и совместимость](https://github.com/robertnisipeanu/idrive-apps/blob/main/apps/robertn_waze_cluster/README.md).

- **Maps on Cluster** · `Releases`<br>
  Выводит на приборку Яндекс Карты, Waze, Apple Maps и Google Maps через CarPlay. Через Android Auto поддерживаются Google Maps. Есть карточка поворота с расстоянием и экспериментальный вывод на HUD.<br>
  [robertnisipeanu/idrive-apps](https://github.com/robertnisipeanu/idrive-apps)

- **Cluster Nav Card** · `main`<br>
  Показывает поверх карты стрелку, расстояние, улицу и полосы. Требует Maps on Cluster. Автор описывает работу с Apple Maps и Google Maps. Поддержку Яндекса уточняйте отдельно.<br>
  [SPRNV4/mgu-apps](https://github.com/SPRNV4/mgu-apps)

- **CarsMoto Maps** · `main`<br>
  Версия Maps on Cluster с профилем Яндекса и ручным сдвигом карты по горизонтали с шагом в один пиксель. Ставится вместо оригинальной версии. Есть русский интерфейс.<br>
  [Carsmoto/MGU-Apps](https://github.com/Carsmoto/MGU-Apps)

- **Cockpit+** · `Releases`<br>
  Для приборки KOMBI4. Показывает карту в центре или на весь экран, добавляет боковые виджеты, подсказки манёвров и время прибытия.<br>
  [Hyperionism/idrive7-cockpit-plus](https://github.com/Hyperionism/idrive7-cockpit-plus)

- **CarPlay Map Cluster** · `main`<br>
  Вырезает область карты из CarPlay Dashboard и выводит её на приборку. Положение карты зависит от раскладки Dashboard.<br>
  [Brusk-eng/carplay-map-cluster](https://github.com/Brusk-eng/carplay-map-cluster)

- **Waze HUD** · `Releases`<br>
  Выводит карту Waze на приборку. Считывает подсказку с изображения CarPlay, чтобы показать стрелку и расстояние на штатной проекции BMW.<br>
  [JustAnotherPU/waze-hud](https://github.com/JustAnotherPU/waze-hud)

- **Yandex Map Fix** · `main`<br>
  Настраивает центрирование Яндекса в старых версиях waze-on-cluster. По данным автора, начиная с 0.15.0 отдельное исправление обычно не требуется.<br>
  [CEBEP-SPB/MGUAPPS](https://github.com/CEBEP-SPB/MGUAPPS)

- **Yandex Safe Area** · `main`<br>
  Сдвигает область подсказок CarPlay для Яндекса. Изменение может затронуть другие навигаторы. Перед установкой сверьте версию waze-on-cluster с инструкцией.<br>
  [Dimanqe/cluster-yandex-safearea-fix](https://github.com/Dimanqe/cluster-yandex-safearea-fix)

[К разделам ↑](#contents)

<a name="cameras"></a>

## 📷 Камеры, ограничения скорости и АЗС

> **В России** SpeedCAM показывает ограничение при приближении к камере, если лимит указан в базе. Speed Limit определяет ограничение на самой дороге, но его карта покрывает только Грузию. Сверяйтесь с дорожными знаками. Предупреждения о камерах также есть в [сборнике с приложением «Маяк»](https://github.com/istt1899/x3).

- **SpeedCAM** · `Releases`<br>
  Выводит предупреждения о камерах на приборку, проекцию и центральный экран. Показывает расстояние, тип контроля и известный лимит у камеры. Есть русский голос и офлайн-база для России.<br>
  [skalitov-bit/bmwcaminfo](https://github.com/skalitov-bit/bmwcaminfo)

- **Radar HUD** · `main`<br>
  Переносит на проекцию BMW плитку HUD Speed с камерой, лимитом и расстоянием. Нужен iPhone. Плитка должна быть видна в CarPlay Dashboard.<br>
  [leytis/HUD_Radar](https://github.com/leytis/HUD_Radar)

- **Speed Limit, Spotify и M-Copilot** · `main`<br>
  Speed Limit определяет лимит текущей дороги по GPS и офлайн-карте Грузии. Выводит знак на HUD или поверх карты на приборке. В сборнике также есть Spotify Connect и помощник M-Copilot.<br>
  [hexlay/idrive7-custom-apps](https://github.com/hexlay/idrive7-custom-apps)

- **BimmerVision** · `Releases`<br>
  Пишет видео с четырёх штатных камер на USB-накопитель. Требуется система кругового обзора Surround View.<br>
  [Hexphase/BimmerVision](https://github.com/Hexphase/BimmerVision)

- **Fuel MGU · Где бензин** · `main`<br>
  Ищет ближайшую заправку по координатам автомобиля и выводит информацию на приборку или HUD. Прототип.<br>
  [arudmin/mgugdebenz](https://github.com/arudmin/mgugdebenz)

[К разделам ↑](#contents)

<a name="themes"></a>

## 🎨 Темы приборной панели

> Перед установкой проверьте тип приборки. После смены темы убедитесь, что видны скорость, штатные предупреждения и подсказки навигации.

- **Bimmer Lab** · `main`<br>
  Темы GT3, M, Sport и Retro. Отдельное оформление для разных режимов езды и виджеты проекции.<br>
  [bimmer-lab/apps](https://github.com/bimmer-lab/apps)

- **idv7lol** · `Releases`<br>
  Редактор тем для Windows и macOS, симулятор приборки и галерея готовых вариантов. Темы можно предварительно посмотреть на компьютере.<br>
  [ALMSTRA/idv7lol](https://github.com/ALMSTRA/idv7lol)

- **Cluster Centre, Info и Layouts** · `main`<br>
  Свои страницы между шкалами, показатели поверх карты и полная замена оформления.<br>
  [eroobeeroo/idrive7-cluster-info](https://github.com/eroobeeroo/idrive7-cluster-info)

- **M340i Track** · `main`<br>
  Оформление в стиле M340i Track с двумя тахометрами. По бокам можно вывести перегрузки, давление в шинах, температуру или музыку.<br>
  [JustG20/g20-sport-plus-cluster](https://github.com/JustG20/g20-sport-plus-cluster)

- **E39 M5** · `main`<br>
  Классические шкалы M5 и анимированные стрелки на цифровой приборке.<br>
  [markoni1408/mgu-e39-m5-cluster](https://github.com/markoni1408/mgu-e39-m5-cluster)

- **Custom Cluster и Live2D** · `main`<br>
  Оформление в стиле Buick Grand National и спортивный вид со штатной картой при навигации. Для анимированного персонажа на проекции нужна модель Live2D.<br>
  [james10424/idrive7-custom](https://github.com/james10424/idrive7-custom)

- **Custom Logo** · `main`<br>
  Статичный логотип на приборке DKOMBI4. Размер и положение меняются через iDrive. Предварительная сборка.<br>
  [ovcearsasha-svg/custom-logo](https://github.com/ovcearsasha-svg/custom-logo)

- **EVAHUD** · `Исходники`<br>
  Приборка и HUD в стиле Evangelion с разным оформлением для Sport, Comfort и Eco Pro. Для сборки понадобятся шрифты и SDK.<br>
  [PenguinDukeYDAuto/idrive7-EVAHUD](https://github.com/PenguinDukeYDAuto/idrive7-EVAHUD)

[К разделам ↑](#contents)

<a name="hud"></a>

## 📊 Показания приборки и проекция HUD

> Авторы проектов называют приборную панель **cluster** или **KOMBI**. Для вывода информации на лобовое стекло нужна штатная проекция **HUD**.

- **Cluster+** · `Releases`<br>
  Добавляет к штатным шкалам показания мощности, температуры и выбранной передачи. Здесь опубликованы готовые пакеты Cluster+.<br>
  [chyiz/mgu-apps](https://github.com/chyiz/mgu-apps)

- **Разработка Cluster+** · `Исходники`<br>
  Код для самостоятельной доработки виджетов. Для установки через магазин выберите chyiz/mgu-apps из этого раздела.<br>
  [chyiz/idrive7-cluster-plus](https://github.com/chyiz/idrive7-cluster-plus)

- **M Track и Shift Lights** · `main`<br>
  Спортивное оформление приборки, подсказки переключения передач, давление наддува и температуры.<br>
  [pinguinooo/idrive7-apps](https://github.com/pinguinooo/idrive7-apps)

- **Gear on Cluster** · `main`<br>
  Отображение текущей передачи D1–D8 на приборке G20.<br>
  [sergshamiryan/mgu-gear-cluster](https://github.com/sergshamiryan/mgu-gear-cluster)

- **Сигналы поворота и слепых зон** · `Releases`<br>
  Показывает на проекции поворотники, предупреждения о слепых зонах, передачу и запас хода.<br>
  [mlurker/bmw-idrive7-apps](https://github.com/mlurker/bmw-idrive7-apps)

- **Виджеты HUD на русском** · `main`<br>
  Настраиваемые стрелки поворотников и индикатор прогрева. Меню на русском.<br>
  [asloocod/bmw-mgu-apps-public](https://github.com/asloocod/bmw-mgu-apps-public)

- **Customizer** · `main`<br>
  Индикатор режима движения с настройкой цвета, положения и размера. Есть профили водителей.<br>
  [glnulled/bmw-apps](https://github.com/glnulled/bmw-apps)

[К разделам ↑](#contents)

<a name="diagnostics"></a>

## 🔧 Диагностика и телеметрия

> В одном сборнике могут быть средства чтения и изменения настроек автомобиля. Перед сбросом ошибок сохраните коды и проверьте назначение выбранного инструмента.

- **Car Care и Drive Log** · `main`<br>
  Настраиваемые интервалы обслуживания, журнал поездок и мониторинг ошибок.<br>
  [arefahmad/idrive7-apps](https://github.com/arefahmad/idrive7-apps)

- **Paget96 Garage** · `Releases`<br>
  Параметры двигателя, состояние автомобиля, управление светом и выхлопной заслонкой.<br>
  [Paget96/Paget96-Garage](https://github.com/Paget96/Paget96-Garage)

- **Woody Apps** · `main`<br>
  Таймер круга, диагностика, запись видео, виджеты HUD и Tailscale.<br>
  [WoodyCode23/woody-apps](https://github.com/WoodyCode23/woody-apps)

- **Engine Care и Hybrid Cost** · `Releases`<br>
  Контроль параметров двигателя и расходов подключаемого гибрида. Есть управление подогревом руля, AirPlay и ТВ. Проверьте поддержку своей силовой установки.<br>
  [aurelmarius/bmw-apps](https://github.com/aurelmarius/bmw-apps)

- **OBD Bridge** · `main`<br>
  Подключает диагностику BM3 через точку доступа автомобиля. Перед установкой выберите в сборнике именно OBD Bridge.<br>
  [Noahbg/mgu-apps](https://github.com/Noahbg/mgu-apps)

- **System Monitor** · `main`<br>
  Загрузка процессора и расход оперативной памяти головного устройства.<br>
  [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor)

- **Sideways** · `Исходники`<br>
  Телеметрия дрифта для трека. Здесь сохранена копия исходного кода. Готовых пакетов в этой копии нет.<br>
  [jaimeen77-cmyk/sideways](https://github.com/jaimeen77-cmyk/sideways)

[К разделам ↑](#contents)

<a name="media"></a>

## 🎬 Музыка, видео и браузер

> Для части приложений нужен интернет на головном устройстве или собственный медиасервер. Смотрите видео на стоянке.

- **RideTube** · `Releases`<br>
  YouTube для iDrive с авторизацией, подписками, историей и плейлистами.<br>
  [JustAnotherPU/ridetube](https://github.com/JustAnotherPU/ridetube)

- **TIDAL** · `Releases`<br>
  Музыка, клипы, избранное и плейлисты TIDAL. Обложка и прогресс трека выводятся на приборку.<br>
  [cosminmocan/idrive7-tidal](https://github.com/cosminmocan/idrive7-tidal)

- **PllanaCast** · `Releases`<br>
  Экспериментальный приёмник AirPlay для iDrive 7.<br>
  [pllanaio/bmw-airplay](https://github.com/pllanaio/bmw-airplay)

- **MGU Browser** · `Releases`<br>
  Браузер с управлением через iDrive. Его движок нужен для Lampa.<br>
  [pllanaio/mgu-browser](https://github.com/pllanaio/mgu-browser)

- **Lampa** · `Releases`<br>
  Клиент для просмотра фильмов и сериалов с управлением шайбой или касанием. Понадобится движок из pllanaio/mgu-browser.<br>
  [usbkrapal/mgu-lampa](https://github.com/usbkrapal/mgu-lampa)

- **MGU Media Client для Jellyfin** · `main`<br>
  Воспроизводит видео с собственного сервера Jellyfin. На стоянке можно выбрать вывод на приборку или HUD.<br>
  [leschi/mgu-media-client](https://github.com/leschi/mgu-media-client)

- **Moonride** · `Releases`<br>
  Транслирует игры и рабочий стол компьютера на экран BMW. Дополнительные инструменты берутся из JustAnotherPU/mgu-apps.<br>
  [JustAnotherPU/moonride](https://github.com/JustAnotherPU/moonride)

- **Cast to Cluster** · `Releases`<br>
  Трансляция изображения на центральный экран, приборку или проекцию.<br>
  [Vizualyse/idrive-apps](https://github.com/Vizualyse/idrive-apps)

[К разделам ↑](#contents)

<a name="network"></a>

## 🌐 VPN и сеть

> Если доступ нужен нескольким приложениям, проверьте поддержку HTTP или SOCKS5 в каждом из них. Храните ключи и ссылки на подписки в тайне.

- **RideTube с VLESS** · `Releases`<br>
  Версия RideTube со встроенным Xray для запросов самого YouTube-клиента.<br>
  [andrug05/tubevpn](https://github.com/andrug05/tubevpn)

- **MGU Xray** · `Releases`<br>
  Экспериментальный клиент VLESS Reality с локальными HTTP- и SOCKS5-прокси.<br>
  [leshkaoo/mgu-xray](https://github.com/leshkaoo/mgu-xray)

- **Krikun** · `main`<br>
  Русскоязычный сборник с Xray, RideTube и другими приложениями для MGU.<br>
  [maxkrikoun-gif/mgu-krikun](https://github.com/maxkrikoun-gif/mgu-krikun)

- **WireGuard и iDrive Monitor** · `Releases`<br>
  Запускает локальный SOCKS5 через WireGuard. Также содержит iDrive Monitor и Node.js для других приложений.<br>
  [JustAnotherPU/mgu-apps](https://github.com/JustAnotherPU/mgu-apps)

- **CarPlay WAN Monitor** · `main`<br>
  Состояние интернет-соединения, сетевые интерфейсы, маршруты и трафик.<br>
  [Resul9704/MGU-CarPlay-WAN-Monitor](https://github.com/Resul9704/MGU-CarPlay-WAN-Monitor)

- **DriveMedia** · `Releases`<br>
  Экспериментальная фоновая служба Xray для мультимедийных приложений.<br>
  [zitalek11/drivemedia](https://github.com/zitalek11/drivemedia)

- **Набор для G30** · `USB`<br>
  Xray с импортом по QR-коду, RideTube и PS Remote Play. Архивы для установки с флешки лежат в Releases.<br>
  [sashkafff-ai/bmw-g30-idrive7-apps](https://github.com/sashkafff-ai/bmw-g30-idrive7-apps)

[К разделам ↑](#contents)

<a name="comfort"></a>

## 💡 Комфорт, звук и умный дом

- **Ambient Drive** · `main`<br>
  Меняет цвет подсветки салона при смене режима езды или переводе селектора в M/S.<br>
  [dorindumitras/ambient-drive](https://github.com/dorindumitras/ambient-drive)

- **EQ Config** · `Releases`<br>
  Профили эквалайзера, звуковая сцена и объёмный звук. Автор проверял с Harman Kardon.<br>
  [timokhin/id7-eq-config](https://github.com/timokhin/id7-eq-config)

- **Home Assistant** · `main`<br>
  Управление освещением умного дома из iDrive.<br>
  [markoni1408/mgu-homeassistant](https://github.com/markoni1408/mgu-homeassistant)

- **RideWatch** · `Releases`<br>
  Просмотр домашних камер на центральном экране. Поддерживает UniFi Protect и RTSP. Нужен сервер в домашней сети.<br>
  [JustAnotherPU/ridewatch](https://github.com/JustAnotherPU/ridewatch)

- **BMW Weather** · `main`<br>
  Прогноз погоды Open-Meteo и виджет главного экрана. Интерфейс на румынском.<br>
  [flash8523/bmw-weather-mgu](https://github.com/flash8523/bmw-weather-mgu)

[К разделам ↑](#contents)

<a name="games"></a>

## 🎮 Игры

> Запускайте игры на стоянке. Перед установкой посмотрите, поддерживает ли игра управление шайбой iDrive или требует сенсорного экрана.

- **BMW Games** · `Releases`<br>
  Гонки, пасьянс, блэкджек, змейка и другие игры с управлением через iDrive.<br>
  [aurelmarius/bmw-games](https://github.com/aurelmarius/bmw-games)

- **M Arcade** · `main`<br>
  Шесть классических игр, включая 2048, сапёра и змейку. Есть таблица рекордов.<br>
  [iAbadia/idrive-games](https://github.com/iAbadia/idrive-games)

- **Нарды и тетрис** · `main`<br>
  Две офлайн-игры для iDrive 7. Описание на русском.<br>
  [mistergahan/mgu-backgammon](https://github.com/mistergahan/mgu-backgammon)

- **Parked Games** · `main`<br>
  Восемь мини-игр с управлением шайбой iDrive или касанием.<br>
  [MaxxxFoka/IDRIVE7GAMES](https://github.com/MaxxxFoka/IDRIVE7GAMES)

[К разделам ↑](#contents)

<!-- /projects -->

## Как дополнить каталог

Нашли новый проект? [Пришлите ссылку и короткое описание](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml). Если уже ставили приложение, [поделитесь результатом](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml). Особенно полезны кузов, версия ПО, комплектация и версия приложения. Перед публикацией фото закройте личные данные.

[Как внести правку и подготовить список для чата](CONTRIBUTING.md) · [История изменений](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/commits/main/README.md) · [К разделам ↑](#contents)

Это независимая подборка сообщества владельцев BMW. Условия использования и инструкции по установке смотрите в репозиториях авторов.
