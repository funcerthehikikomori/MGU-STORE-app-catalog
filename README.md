# BMW iDrive 7 · Приложения для MGU Store

Карты на приборке, предупреждения о камерах, темы, диагностика и мультимедиа для BMW с головным устройством MGU. У каждого проекта есть ссылка на GitHub и пометка о способе установки.

<!-- notice -->
> Каталог носит справочный характер. При использовании приложений соблюдайте законодательство РФ. Просим не размещать здесь инструкции по обходу ограничений доступа, рекламу соответствующих средств и ссылки на такие материалы. Чтобы сообщить о спорной записи, укажите её название без повторной публикации ссылки.
<!-- /notice -->

[Как добавить источник](#install) · [Предложить проект](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml) · [Сообщить об изменениях](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml)

<a name="contents"></a>

## Содержание

<!-- index -->

**Репозиториев — 90** · **Разделов — 10** · Редакция от 07.12.2026

| Раздел | Репозиториев |
| --- | ---: |
| [📦 Магазин и сборники приложений](#store) | 11 |
| [🗺️ Карты и навигация](#maps) | 10 |
| [📷 Камеры, ограничения скорости и АЗС](#cameras) | 8 |
| [🎨 Темы приборной панели](#themes) | 12 |
| [📊 Показания приборки и проекция HUD](#hud) | 10 |
| [🔧 Диагностика и телеметрия](#diagnostics) | 13 |
| [🎬 Музыка, видео и браузер](#media) | 9 |
| [🖥️ Система и виджеты MGU](#network) | 4 |
| [💡 Комфорт, звук и умный дом](#comfort) | 7 |
| [🎮 Игры](#games) | 6 |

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
| `Пакет` | Открыть Releases и сверить формат готового пакета с инструкцией автора. |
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

- **iDrive 7 на русском и английском** · `Releases`<br>
  Поворотники на проекции с настройкой цвета и положения, Cockpit Plus для подключаемых гибридов и переводы других приложений. Язык зависит от настроек iDrive.<br>
  [shakhid/idrive7-ru](https://github.com/shakhid/idrive7-ru)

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

- **MGU Yandex Navigation** · `main`<br>
  Экспериментальные Яндекс Карты на центральном экране без CarPlay. Есть дневная и ночная темы, поиск и построение маршрута. Нужны свои ключи API Яндекса. В версии 0.2.2 отсутствуют подсказки поворотов, вывод на приборку и HUD.<br>
  [arenaren999/mgu-yandex-navigation](https://github.com/arenaren999/mgu-yandex-navigation)

- **BMW Navigation HUD** · `Releases`<br>
  Манёвры, расстояние и время прибытия на штатной проекции через CarPlay. Для Amap предусмотрены подсказки по полосам и схемы развязок. Для карты перекрёстка нужна изменённая версия Maps on Cluster. Поддержка Яндекса не подтверждена.<br>
  [Uiisland/bmw-navigation-hud](https://github.com/Uiisland/bmw-navigation-hud)

[К разделам ↑](#contents)

<a name="cameras"></a>

## 📷 Камеры, ограничения скорости и АЗС

> **Откуда берётся ограничение скорости.** SpeedCAM берёт лимит из базы камер и показывает при приближении. Speed Shift читает текущее ограничение у автомобиля, если BMW передаёт его в MGU. Две версии Speed Limit используют карты Грузии и Румынии. Покрытие России для них не заявлено. Сверяйтесь с дорожными знаками. Для предупреждений о камерах также есть [«Маяк»](https://github.com/istt1899/x3).

- **SpeedCAM** · `Releases`<br>
  Выводит предупреждения о камерах на приборку, проекцию и центральный экран. Показывает расстояние, тип контроля и известный лимит у камеры. Есть русский голос и офлайн-база для России.<br>
  [skalitov-bit/bmwcaminfo](https://github.com/skalitov-bit/bmwcaminfo)

- **Speed Shift** · `Пакет`<br>
  Рисует знак ограничения на приборке поверх карты BMW или Waze. Лимит поступает от автомобиля. В версии 1.5.6 без этих данных знак скрывается. Есть индикация переключения передач. Файлы .mgu и .tgz лежат в Releases. В ветке main исходники приложения отсутствуют.<br>
  [AnudeepPamidi1/speed-shift](https://github.com/AnudeepPamidi1/speed-shift)

- **Speed Cameras и GPS Probe** · `main`<br>
  Выводит на HUD расстояние до камеры и ограничение у неё. Встроенная офлайн-база OpenStreetMap охватывает Санкт-Петербург и Ленинградскую область. GPS Probe позволяет проверить, получает ли MGU координаты.<br>
  [sashkosanta-web/bmw-cameras](https://github.com/sashkosanta-web/bmw-cameras)

- **Speed Limit România** · `main`<br>
  Версия Speed Limit с офлайн-картой Румынии. По GPS определяет ограничение на текущей дороге и показывает его на приборке или проекции. Покрытия России нет.<br>
  [metil31/idrive7-speed-limit-romania](https://github.com/metil31/idrive7-speed-limit-romania)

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

- **F-Series Cluster** · `main`<br>
  Аналоговые шкалы в стиле BMW F10, F15 и F25 с оранжевой подсветкой на цифровой приборке. Автор проверял оформление только на стенде.<br>
  [p0nyque/mgu-custom-obd-indicators](https://github.com/p0nyque/mgu-custom-obd-indicators)

- **Bleach Cluster** · `main`<br>
  Две темы по мотивам Bleach с показаниями автомобиля. Требуется cluster-render. Автор проверил сборку локально, работа на машине пока не подтверждена.<br>
  [gladiator175/bleach-mgu-gauges](https://github.com/gladiator175/bleach-mgu-gauges)

- **KurdBimmer Themes** · `main`<br>
  18 полноэкранных тем для iDrive 7. Автор проверял их на G20. Интерфейс на курдском языке (сорани).<br>
  [FDX100/KB](https://github.com/FDX100/KB)

- **Roiteam Cluster Themes** · `main`<br>
  24 темы с переключением по режиму езды. В отдельных темах доступны карта BMW или телефона, подсказки манёвров и предупреждения о стационарных камерах по данным OpenStreetMap.<br>
  [onurciner/roi-cluster](https://github.com/onurciner/roi-cluster)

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

- **GearHUD** · `main`<br>
  Показывает выбранную передачу в режимах D, S и M на приборке, проекции или сразу на обоих экранах. Можно выбрать цвета и ночную яркость.<br>
  [rubenrios/gearhud](https://github.com/rubenrios/gearhud)

- **barin-fuel** · `main`<br>
  Добавляет к штатным шкалам средний расход, остаток топлива в литрах и температуру масла при прогреве. Подходит тем, кто хочет сохранить заводское оформление.<br>
  [barinOdUa/bmwcluster](https://github.com/barinOdUa/bmwcluster)

- **Roiteam Cluster Media** · `main`<br>
  Добавляет обложку и текст песни к штатной приборке. Можно включить предупреждение о стационарной камере впереди. Для него нужны данные GPS и сведения о камерах.<br>
  [onurciner/roi-cluster-assistant](https://github.com/onurciner/roi-cluster-assistant)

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
  Таймер круга, диагностика, запись видео и виджеты HUD.<br>
  [WoodyCode23/woody-apps](https://github.com/WoodyCode23/woody-apps)

- **Engine Care и Hybrid Cost** · `Releases`<br>
  Контроль параметров двигателя и расходов подключаемого гибрида. Есть управление подогревом руля, AirPlay и ТВ. Проверьте поддержку своей силовой установки.<br>
  [aurelmarius/bmw-apps](https://github.com/aurelmarius/bmw-apps)

- **OBD Bridge** · `main`<br>
  Подключает диагностику BM3 через точку доступа автомобиля. Перед установкой выберите в сборнике именно OBD Bridge.<br>
  [Noahbg/mgu-apps](https://github.com/Noahbg/mgu-apps)

- **Sideways** · `Исходники`<br>
  Телеметрия дрифта для трека. Здесь сохранена копия исходного кода. Готовых пакетов в этой копии нет.<br>
  [jaimeen77-cmyk/sideways](https://github.com/jaimeen77-cmyk/sideways)

- **DPF Monitor** · `main`<br>
  Показывает загрузку сажевого фильтра, статус и историю регенераций дизеля. Есть уведомления на приборке. Автор проверял приложение на X5 G05 25d.<br>
  [sas46/idrive7_dpf_app](https://github.com/sas46/idrive7_dpf_app)

- **VMGauge** · `main`<br>
  Выводит на центральный экран наддув, температуры, давление масла и другие параметры двигателя и трансмиссии. Набор доступных показаний зависит от блоков автомобиля.<br>
  [daniloz095/vmgauge](https://github.com/daniloz095/vmgauge)

- **Main Data** · `main`<br>
  Сводит на одном экране запас топлива и температуры двигателя и АКПП. Сравнивает VIN из двух блоков, если оба ответили. Интерфейс на русском.<br>
  [leks1107/main-data-mgu](https://github.com/leks1107/main-data-mgu)

- **Cockpit** · `main`<br>
  Показания двигателя, замеры разгона, журнал поездок, настройки сидений и подсветки. Автор проверял приложение на G26 M440i xDrive.<br>
  [snorkmitzumi/idrive-apps](https://github.com/snorkmitzumi/idrive-apps)

- **Terrain Monitor · xDrive Offroad Pro** · `Releases`<br>
  Показывает крен, тангаж, пробуксовку колёс и параметры полного привода. Есть русский интерфейс. Доступность показаний и камер зависит от комплектации.<br>
  [usbkrapal/xdrive-offroad-pro](https://github.com/usbkrapal/xdrive-offroad-pro)

- **Track Day Mode** · `main`<br>
  Сводка для трека на одном экране. Показывает давление и температуру шин, параметры масла, коробки и наддува. Автор ориентировался на M240i G42 с B58.<br>
  [juaneteavilan-spec/track-day-mode](https://github.com/juaneteavilan-spec/track-day-mode)

- **Пробег и расход** · `main`<br>
  Рассчитывает пройденное расстояние по скорости и времени, показывает статистику поездок и расход топлива. Поддерживает русский язык.<br>
  [kruglofed/kf-bmw-apps](https://github.com/kruglofed/kf-bmw-apps)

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
  Транслирует игры и рабочий стол компьютера на экран BMW. Для запуска понадобятся дополнительные компоненты из инструкции автора.<br>
  [JustAnotherPU/moonride](https://github.com/JustAnotherPU/moonride)

- **Cast to Cluster** · `Releases`<br>
  Трансляция изображения на центральный экран, приборку или проекцию.<br>
  [Vizualyse/idrive-apps](https://github.com/Vizualyse/idrive-apps)

- **Drive-In для Plex** · `main`<br>
  Клиент для собственной медиатеки Plex на центральном экране. Есть поиск и продолжение просмотра. Автор проверял приложение в эмуляторе.<br>
  [clucraft/plex-idrive](https://github.com/clucraft/plex-idrive)

[К разделам ↑](#contents)

<a name="network"></a>

## 🖥️ Система и виджеты MGU

> Здесь собраны инструменты для главного экрана и проверки состояния головного устройства.

- **CarPlay WAN Monitor** · `main`<br>
  Показывает состояние соединения CarPlay, сетевых интерфейсов и объём трафика. Настройки сети остаются без изменений.<br>
  [Resul9704/MGU-CarPlay-WAN-Monitor](https://github.com/Resul9704/MGU-CarPlay-WAN-Monitor)

- **System Monitor** · `main`<br>
  Загрузка процессора и расход оперативной памяти головного устройства.<br>
  [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor)

- **MGU Storage Monitor** · `USB`<br>
  Показывает свободное, занятое и зарезервированное место в файловой системе MGU. Работает только на чтение. Для установки автор рекомендует USB-архив из релиза.<br>
  [BMWEnthusiastUK/mgu-storage-monitor](https://github.com/BMWEnthusiastUK/mgu-storage-monitor)

- **MGU Widget App** · `Releases`<br>
  Запускает установленные приложения из виджетов главного экрана iDrive. Каждому виджету можно назначить своё приложение. Тестовую версию проверяли на G01. Есть ограничения по прошивке.<br>
  [dorindumitras/mgu-widget-app](https://github.com/dorindumitras/mgu-widget-app)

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

- **Engine Sound** · `main`<br>
  Воспроизводит через динамики салона синтезированный звук двигателя. Звук зависит от оборотов, нагрузки и передачи. Автор разрабатывал приложение для G20 320d.<br>
  [loenne007/idrive-enginesound](https://github.com/loenne007/idrive-enginesound)

- **BMW Weather Bridge** · `main`<br>
  Экспериментальный проект для штатного виджета погоды. Загружает прогноз, обновляет локальные данные и показывает диагностику. Вывод прогноза в штатном интерфейсе на машине пока не подтверждён.<br>
  [andrug05/bmwweather](https://github.com/andrug05/bmwweather)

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

- **Flappy Bird и Chrome Dino** · `main`<br>
  Две отдельные аркады для iDrive 7 и 8 в одном источнике MGU Store. Игры можно устанавливать по отдельности.<br>
  [arudmin/mguapps](https://github.com/arudmin/mguapps)

- **Doodle Jump** · `Releases`<br>
  Версия Doodle Jump для iDrive 7 с темами и звуками.<br>
  [kxrxh/doodle-jump-mgu](https://github.com/kxrxh/doodle-jump-mgu)

[К разделам ↑](#contents)

<!-- /projects -->

## Как дополнить каталог

Нашли новый проект? [Пришлите ссылку и короткое описание](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml). Если уже ставили приложение, [поделитесь результатом](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml). Особенно полезны кузов, версия ПО, комплектация и версия приложения. Перед публикацией фото закройте личные данные.

[Как внести правку и подготовить список для чата](CONTRIBUTING.md) · [История изменений](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/commits/main/README.md) · [К разделам ↑](#contents)

Это независимая подборка сообщества владельцев BMW. Условия использования и инструкции по установке смотрите в репозиториях авторов.
