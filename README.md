# BMW iDrive 7 и 8 · Приложения для MGU Store

Карты на приборке, предупреждения о камерах, темы, диагностика и мультимедиа для BMW с головным устройством MGU. У каждого проекта есть ссылка на GitHub и пометка о способе установки. Под основной карточкой собраны альтернативные версии, дополнения и исходники. В описании указано, чем они отличаются.

Метки `ID7` и `ID8` показывают поколение iDrive по данным автора. В скобках указаны отдельные компоненты и версии.

<!-- notice -->
> Каталог носит справочный характер. При использовании приложений соблюдайте законодательство РФ. Просим не размещать здесь инструкции по обходу ограничений доступа, рекламу соответствующих средств и ссылки на такие материалы. Чтобы сообщить о спорной записи, укажите её название без повторной публикации ссылки.
<!-- /notice -->

[Как добавить источник](#install) · [Предложить проект](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml) · [Сообщить об изменениях](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml)

<a name="contents"></a>

## Содержание

<!-- index -->

**Всего репозиториев — 129** · **Разделов — 10** · Редакция от 24.12.2026

| Раздел | Основные | Дополнительные |
| --- | ---: | ---: |
| [📦 Магазин и сборники приложений](#store) | 10 | 1 |
| [🗺️ Карты и навигация](#maps) | 9 | 8 |
| [📷 Камеры, ограничения скорости и АЗС](#cameras) | 12 | 3 |
| [🎨 Темы приборной панели](#themes) | 16 | 2 |
| [📊 Показания приборки и проекция HUD](#hud) | 10 | 5 |
| [🔧 Диагностика и телеметрия](#diagnostics) | 17 | 2 |
| [🎬 Музыка, видео и браузер](#media) | 12 | 1 |
| [🖥️ Система и виджеты MGU](#network) | 6 | 0 |
| [💡 Комфорт, звук и умный дом](#comfort) | 9 | 0 |
| [🎮 Игры](#games) | 6 | 0 |
| **Итого** | **107** | **22** |

<!-- /index -->

<a name="install"></a>

## Как добавить источник в MGU Store

1. Найдите приложение ниже и откройте ссылку под описанием. Сверьте прошивку, тип приборки и необходимые компоненты с инструкцией автора.
2. В [MGU Store](https://github.com/robertnisipeanu/mgu-store#sources) откройте **Sources → Add source**. В более ранних версиях ищите **Add source** в разделе **Settings**. Если источник уже подключён, откройте его.
3. Введите короткий адрес, например `robertnisipeanu/idrive-apps`, или вставьте полную ссылку GitHub. Выберите канал, указанный рядом с названием проекта.
4. Найдите нужное приложение в магазине. Если один пакет есть в нескольких источниках, выберите, откуда получать обновления. На iDrive 8 установка и удаление вступают в силу после перезапуска головного устройства.

Если на iDrive 8 нет экранной клавиатуры, откройте **Settings → Phone access → On**. Подключите телефон к точке доступа автомобиля и отсканируйте QR-код. Добавьте источник с телефона и выключите **Phone access**.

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

> Если магазин ещё не установлен, начните с инструкции MGU Store. Перед добавлением источника проверьте список Sources. Некоторые проекты, включая Maps on Cluster, уже есть в магазине.

- **MGU Store** · `Справка` · `ID7` · `ID8`<br>
  Магазин для установки и обновления приложений на MGU. Автор объясняет, как впервые установить магазин, подключить источники и управлять им с телефона.<br>
  [robertnisipeanu/mgu-store](https://github.com/robertnisipeanu/mgu-store)

- **Awesome BMW MGU** · `Справка` · `ID7` · `ID8`<br>
  Подборка приложений, инструментов и материалов для разработчиков с пометками о совместимости.<br>
  [FidelisClayton/awesome-bmw-mgu](https://github.com/FidelisClayton/awesome-bmw-mgu)

- **AQ MGU** · `Releases` · `ID7` · `ID8 (ветка id8)`<br>
  Сборник приложений для iDrive 7 и 8. Готовые пакеты доступны через Releases. Для сборки на головном устройстве выберите ветку main для ID7 или id8 для ID8. Игры вынесены в ветку games.<br>
  [tiraUnderCode23/AQ_MGU](https://github.com/tiraUnderCode23/AQ_MGU)

  - **Car Lyrics для iDrive 8** · `main` · `ID8`<br>
    Отдельная сборка Car Lyrics 0.3.10 для вывода текста песни. Может помочь, если при установке из AQ MGU магазин не определяет поколение iDrive, а повторная загрузка превышает лимит 64 МБ. Один пользователь подтвердил работу на ID8.<br>
    [snow1226-code/car-lyrics-id8](https://github.com/snow1226-code/car-lyrics-id8)

- **Приложения на русском** · `main` · `ID7` · `ID8 (в том числе Fault Scanner, Live Data и Redline)`<br>
  Темы, виджеты, диагностика, управление подсветкой и сиденьями. Для браузера, AirPlay и видео откройте «Дополнительные приложения» и выберите «Подключить медиа-каталог». Основной источник оставьте подключённым.<br>
  [DarkMuse1/idrive7-apps-ru](https://github.com/DarkMuse1/idrive7-apps-ru)

- **«Яндекс Стрелка» и мультимедиа** · `Releases` · `ID7` · `ID8 (только «Студия света»)`<br>
  «Яндекс Стрелка» показывает на приборке и HUD расстояние до камеры, вид контроля и известный лимит. Есть данные по Москве и области. В диагностике «Маяка» с версии 0.13.31 видна причина потери GPS после выхода из спящего режима. Работа поверх подсказок Яндекса в CarPlay требует проверки. В сборнике также есть Bimmer Code, VK Видео и RUTUBE.<br>
  [istt1899/x3](https://github.com/istt1899/x3)

- **Приложения для BMW 3-й серии** · `main` · `ID7`<br>
  Анимированные заставки на главном экране, тексты песен Spotify на приборке, управление подсветкой и подогревом.<br>
  [NamelsMissing/mgu-apps](https://github.com/NamelsMissing/mgu-apps)

- **iDrive Custom Apps** · `main` · `ID7` · `ID8 (M Vitals, Redline, Fault Scanner)`<br>
  M Vitals, Redline, замеры разгона и диагностика. Здесь же лежат движок отрисовки и инструменты, которые нужны некоторым сторонним приложениям.<br>
  [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps)

- **DimonPrograms** · `main` · `ID7`<br>
  Показывает параметры двигателя в реальном времени, читает ошибки, измеряет разгон и время круга.<br>
  [DimonPrograms/dimonprograms-apps](https://github.com/DimonPrograms/dimonprograms-apps)

- **IterioDev** · `Tags` · `ID7 (отдельные версии приложений)` · `ID8`<br>
  Drive Recorder, вывод камеры при повороте и трансляция экрана. Поддержка iDrive 7 зависит от конкретного приложения и версии. Часть пакетов доступна только для iDrive 8.<br>
  [IterioDev/car-apps](https://github.com/IterioDev/car-apps)

- **iDrive 7 на русском и английском** · `Releases` · `ID7`<br>
  Поворотники на проекции, Side View для машин с камерами 360° и русские версии Cluster+ и iDrive Monitor. Для подключаемых гибридов есть Cockpit Plus и «Авто режим», который переключает режим езды по скорости. Язык приложений зависит от настроек iDrive.<br>
  [shakhid/idrive7-apps](https://github.com/shakhid/idrive7-apps)

[К разделам ↑](#contents)

<a name="maps"></a>

## 🗺️ Карты и навигация

> **Яндекс Карты через CarPlay.** В настройках приборки выберите «Вид карты» и запустите маршрут. На ID7 в режиме **From map app (CarPlay)** подсказки рисует сам навигатор. Если стрелка Яндекса сместилась влево, в меню **Turn card** выберите положение карточки сверху или под стрелкой. Кнопка «Показать пример» проверяет только отрисовку карточки. В режиме **From map app** она скрыта. [Настройки и совместимость](https://github.com/robertnisipeanu/idrive-apps/blob/main/apps/robertn_waze_cluster/README.md).

- **Maps on Cluster** · `Releases` · `ID7` · `ID8 (CarPlay)`<br>
  На ID7 выводит Яндекс Карты, Waze, Apple Maps и Google Maps через CarPlay, Google Maps через Android Auto. Для карты CarPlay на приборке есть режимы Dark, Light и Auto. Можно выбрать карточку манёвра от телефона или приложения, для второй изменить размер от 75 до 150%. На ID8 поддержка зависит от прошивки. Карта на HUD экспериментальная, на ID8 нужен уже работающий вывод на приборке.<br>
  [robertnisipeanu/idrive-apps](https://github.com/robertnisipeanu/idrive-apps)

  - **CarsMoto Maps** · `main` · `ID7`<br>
    Версия с профилем Яндекса и ручным сдвигом карты по горизонтали с шагом в один пиксель. Есть русский интерфейс. Заменяет оригинальные компоненты Maps on Cluster.<br>
    [Carsmoto/MGU-Apps](https://github.com/Carsmoto/MGU-Apps)

  - **Ручная калибровка CarPlay** · `Releases` · `ID7`<br>
    Позволяет настроить разрешение, масштаб и сдвиг карты по обеим осям. Заменяет компоненты Maps on Cluster. В сборке используется более ранняя версия waze-on-cluster 0.14.18. В том же источнике есть отдельный журнал ТО BMW Maintenance для G30 LCI 530i.<br>
    [Vlad95v/yandex-maps-mgu](https://github.com/Vlad95v/yandex-maps-mgu)

  - **Maps on cluster (fast)** · `Releases` · `ID7`<br>
    Масштаб от 100 до 400% и сдвиг увеличенной карты по обеим осям применяются сразу. Для смены разрешения нужен перезапуск MGU. Заменяет приложение и службу waze-on-cluster. Нужен оригинальный cluster-render. Автор проверял Android Auto на X5 G05 45e.<br>
    [str8spir/fast-maps-cluster](https://github.com/str8spir/fast-maps-cluster)

  - **Yandex Map Fix для старых версий** · `main` · `ID7`<br>
    Центрирует карту Яндекса в CarPlay. По данным автора, начиная с waze-on-cluster 0.15.0 отдельное исправление обычно не требуется.<br>
    [CEBEP-SPB/MGUAPPS](https://github.com/CEBEP-SPB/MGUAPPS)

  - **Yandex Safe Area** · `main` · `ID7`<br>
    Сдвигает область подсказок CarPlay для Яндекса. Изменение затрагивает и другие навигаторы. Перед установкой проверьте совместимость со своей версией waze-on-cluster.<br>
    [Dimanqe/cluster-yandex-safearea-fix](https://github.com/Dimanqe/cluster-yandex-safearea-fix)

  - **FULLMAP** · `Releases` · `ID7`<br>
    Классический вид и полноэкранная карта с мягкими краями, масштаб и настройки для каждого водителя. Есть совместный вывод на приборку и HUD. Автор видел стрелку позиции Яндекса по центру через CarPlay. Пакет 3.1.12 использует свой движок fullmap-map и общий cluster-render от 0.11.0. Активная установка прежнего движка карт может помешать переходу.<br>
    [atlanteg/FULLMAP](https://github.com/atlanteg/FULLMAP)

  - **Big cluster map** · `main` · `ID7`<br>
    Расширяет карту телефона за обе шкалы или поверх тахометра и скрывает штатный медиавиджет. Нужны уже установленные waze-on-cluster от 0.18.0 и cluster-render от 0.10.0. Геометрия рассчитана на F40. Проверка на автомобиле ещё не проводилась.<br>
    [Avie932/big-cluster-map](https://github.com/Avie932/big-cluster-map)

- **Cluster Nav Card** · `main` · `ID7`<br>
  Показывает поверх карты стрелку, расстояние, улицу и полосы. Требует Maps on Cluster. Автор описывает работу с Apple Maps и Google Maps. Поддержку Яндекса уточняйте отдельно.<br>
  [SPRNV4/mgu-apps](https://github.com/SPRNV4/mgu-apps)

- **Cockpit+** · `Releases` · `ID7`<br>
  Для приборки KOMBI4. Показывает карту по центру или на весь экран, манёвры и время прибытия. В версии 0.9.29 добавлены график расхода и схема с давлением и температурой шин. В комплект входят свои версии cluster-render и waze-on-cluster.<br>
  [Hyperionism/idrive7-cockpit-plus](https://github.com/Hyperionism/idrive7-cockpit-plus)

  - **CarPlay Plus для KOMBI4** · `Releases` · `ID7`<br>
    Вариант Cockpit+ с дневным и ночным оформлением виджетов и интеграцией CarPlay Cards Pro. Использует тот же идентификатор приложения, что и Cockpit+. Оформление дорог задаёт навигатор. В инструкциях встречаются адреса разных сборок. Для этой версии выбирайте релизы xyNo1.<br>
    [xyNo1/idrive7-CarPlay-plus](https://github.com/xyNo1/idrive7-CarPlay-plus)

- **CarPlay Map Cluster** · `main` · `ID7`<br>
  Вырезает область карты из CarPlay Dashboard и выводит её на приборку. Положение карты зависит от раскладки Dashboard.<br>
  [Brusk-eng/carplay-map-cluster](https://github.com/Brusk-eng/carplay-map-cluster)

- **Waze HUD** · `Releases` · `ID7`<br>
  Выводит карту Waze на приборку. Считывает подсказку с изображения CarPlay, чтобы показать стрелку и расстояние на штатной проекции BMW.<br>
  [JustAnotherPU/waze-hud](https://github.com/JustAnotherPU/waze-hud)

- **MGU Yandex Navigation** · `main` · `ID7`<br>
  Экспериментальные Яндекс Карты на центральном экране без CarPlay. Есть дневная и ночная темы, поиск и построение маршрута. Нужны свои ключи API Яндекса. В версии 0.2.2 отсутствуют подсказки поворотов, вывод на приборку и HUD.<br>
  [arenaren999/mgu-yandex-navigation](https://github.com/arenaren999/mgu-yandex-navigation)

- **BMW Navigation HUD** · `Исходники` · `ID7`<br>
  Показывает на штатной проекции манёвры, расстояние и время прибытия из CarPlay. Для Amap есть подсказки по полосам и схемы перекрёстков. Поддержка Яндекса не подтверждена. Здесь сохранена копия кода. Указанный в инструкции источник Uiisland недоступен.<br>
  [yongqi3566/bmw-navigation-hud](https://github.com/yongqi3566/bmw-navigation-hud)

- **CarPlay Cards Pro** · `Releases` · `ID7`<br>
  Распознаёт манёвры, полосы и развязки по изображению CarPlay на центральном экране и рисует карточки на приборке. В 1.5.0 поддержаны два режима масштаба iOS для Amap и Baidu. Для Яндекса подтверждения нет. Нужны cluster-render и waze-on-cluster.<br>
  [EMUHUME/BMW-iD7-CarPlay-Cards-Pro](https://github.com/EMUHUME/BMW-iD7-CarPlay-Cards-Pro)

- **KER AA Map** · `main` · `ID7`<br>
  Переносит карту с центрального экрана на цифровую приборку, пока Android Auto открыт на весь экран. Для настройки масштаба и положения используйте KER AA Map Center. С версии Center 0.1.5 отдельный Toggle не нужен. Требуется cluster-render. При установленном waze-on-cluster установка блокируется.<br>
  [ker7123/ker_aa_map](https://github.com/ker7123/ker_aa_map)

[К разделам ↑](#contents)

<a name="cameras"></a>

## 📷 Камеры, ограничения скорости и АЗС

> **Откуда берётся ограничение скорости.** SpeedCAM и [«Яндекс Стрелка»](https://github.com/istt1899/x3) показывают известный лимит у камеры при приближении к ней. Speed Shift читает текущее ограничение у автомобиля, если BMW передаёт его в MGU. Две версии Speed Limit используют карты Грузии и Румынии. Покрытие России для них не заявлено. Сверяйтесь с дорожными знаками.

- **SpeedCAM** · `Releases` · `ID7`<br>
  Предупреждает по GPS и офлайн-базе, включая Россию. На приборке и HUD показывает тип контроля, расстояние и известный лимит у камеры. Есть русские голосовые подсказки. В стабильной 0.9.145 оба экрана включены при новой установке. Виджеты главного экрана удалены. Автор проверял выпуск на стенде.<br>
  [skalitov-bit/bmwcaminfo](https://github.com/skalitov-bit/bmwcaminfo)

  - **SpeedCAM BETA** · `Releases` · `ID7`<br>
    Отдельный тестовый канал для ID7. Плавный отсчёт расстояния и ряд изменений версии 0.9.144 вошли в стабильную 0.9.145. Перед запуском закройте обычный SpeedCAM. Сборка предназначена для проверки изменений.<br>
    [skalitov-bit/speedcam-beta](https://github.com/skalitov-bit/speedcam-beta)

  - **SpeedCAM для iDrive 8** · `Releases` · `ID8 (экспериментально)`<br>
    Отдельный порт с собственными ID и базой от 22 декабря. В 0.1.7 добавлен баннер с расстоянием и превышением. Нужны служба озвучки ID8 0.1.65 и cluster-render от 0.10.0. После установки приборку и HUD включают в настройках. Физический вывод и звук на автомобиле не подтверждены.<br>
    [skalitov-bit/speedcam-id8-beta](https://github.com/skalitov-bit/speedcam-id8-beta)

- **BMW Sugar Apps** · `main` · `ID7`<br>
  SpeedCam предупреждает о камерах по GPS на HUD и приборке. Тестовый HUD Turn показывает следующий манёвр по данным BMW или подключённого телефона, встроенная геометрия поворотов охватывает запад Украины. Нужен cluster-render. Отдельное приложение DeX Drive выводит Samsung DeX на центральный экран. Яндекс на G20 не проверен.<br>
  [Zakh294/bmw-sugar-apps](https://github.com/Zakh294/bmw-sugar-apps)

  - **SpeedCam с контролем средней скорости** · `main` · `ID7`<br>
    Выделенная версия SpeedCam показывает среднюю скорость и остаток дистанции на участках контроля. Для установки выбирайте ветку main, в Releases обновляются только базы. Нужен cluster-render. Среди 94 пакетов для Европы и США российского нет. При совместном использовании с исходной версией возможны двойные предупреждения.<br>
    [RomanZubriychuk/idrive7-speedcam](https://github.com/RomanZubriychuk/idrive7-speedcam)

- **Road Cameras** · `Releases` · `ID7`<br>
  Предупреждает о камерах на штатной проекции без интернета и активного маршрута. Показывает расстояние и лимит. На протяжённых участках контроля показывает среднюю скорость с момента въезда. На параллельных дорогах возможны ложные предупреждения.<br>
  [ezl0l/bmw-road-camera-hud](https://github.com/ezl0l/bmw-road-camera-hud)

- **Speed Shift** · `Пакет` · `ID7`<br>
  Рисует знак ограничения на приборке поверх карты BMW или Waze. Лимит поступает от автомобиля. В версии 1.5.6 без этих данных знак скрывается. Есть индикация переключения передач. Файлы .mgu и .tgz лежат в Releases. В ветке main исходники приложения отсутствуют.<br>
  [AnudeepPamidi1/speed-shift](https://github.com/AnudeepPamidi1/speed-shift)

- **Speed Cameras и GPS Probe** · `main` · `ID7`<br>
  Выводит на HUD расстояние до камеры и ограничение у неё. Встроенная офлайн-база OpenStreetMap охватывает Санкт-Петербург и Ленинградскую область. GPS Probe позволяет проверить, получает ли MGU координаты.<br>
  [sashkosanta-web/bmw-cameras](https://github.com/sashkosanta-web/bmw-cameras)

- **Speed Limit România** · `main` · `ID7`<br>
  Версия Speed Limit с офлайн-картой Румынии. По GPS определяет ограничение на текущей дороге и показывает его на приборке или проекции. Покрытия России нет.<br>
  [metil31/idrive7-speed-limit-romania](https://github.com/metil31/idrive7-speed-limit-romania)

- **Radar HUD** · `main` · `ID7`<br>
  Переносит на проекцию BMW плитку HUD Speed с камерой, лимитом и расстоянием. Нужен iPhone. Плитка должна быть видна в CarPlay Dashboard.<br>
  [leytis/HUD_Radar](https://github.com/leytis/HUD_Radar)

- **Speed Limit, Spotify и M-Copilot** · `main` · `ID7`<br>
  Speed Limit определяет лимит текущей дороги по GPS и офлайн-карте Грузии. Выводит знак на HUD или поверх карты на приборке. В сборнике также есть Spotify Connect и помощник M-Copilot.<br>
  [hexlay/idrive7-custom-apps](https://github.com/hexlay/idrive7-custom-apps)

- **BimmerVision** · `Releases` · `ID7` · `ID8 (бета для x86-64)`<br>
  Записывает видео с четырёх штатных камер Surround View на флешку USB 3.0 или новее. Для ID8 на x86-64 запись с камер пока не подтверждена. На ARM64 доступен только тест меню и контроллера без записи видео.<br>
  [Hexphase/BimmerVision](https://github.com/Hexphase/BimmerVision)

- **Blind Spot** · `main` · `ID7`<br>
  При включении поворотника временно выводит на место карты изображение с боковой камеры со стороны поворота. Нужны штатные камеры кругового обзора. Автор проверил обе стороны на X5 G05 xDrive45e.<br>
  [SzymonStach19/szs-blindspot](https://github.com/SzymonStach19/szs-blindspot)

- **Side View Dual** · `Releases` · `ID7`<br>
  По сигналу поворотника выводит левую или правую камеру на приборку, центральный экран или оба дисплея. Каждый экран можно включать отдельно. Требуются штатные камеры 360°, mgu-render и cluster-render.<br>
  [zhangwk/idrive7-mgu-sideview-dual](https://github.com/zhangwk/idrive7-mgu-sideview-dual)

- **Fuel MGU · Где бензин** · `main` · `ID7` · `ID8 (по манифесту, без проверки на машине)`<br>
  Ищет ближайшую заправку по координатам автомобиля и выводит информацию на приборку или HUD. Прототип.<br>
  [arudmin/mgugdebenz](https://github.com/arudmin/mgugdebenz)

[К разделам ↑](#contents)

<a name="themes"></a>

## 🎨 Темы приборной панели

> Перед установкой проверьте тип приборки. После смены темы убедитесь, что видны скорость, штатные предупреждения и подсказки навигации.

- **Bimmer Lab** · `main` · `ID7`<br>
  Темы GT3, M, Sport и Retro. Отдельное оформление для разных режимов езды и виджеты проекции.<br>
  [bimmer-lab/apps](https://github.com/bimmer-lab/apps)

  - **M340i Track** · `main` · `ID7`<br>
    Вариант Bimmer Lab с отдельным макетом M340i и двумя тахометрами. Для каждой боковой панели можно выбрать перегрузки, давление в шинах, температуры или музыку.<br>
    [JustG20/g20-sport-plus-cluster](https://github.com/JustG20/g20-sport-plus-cluster)

- **idv7lol** · `Releases` · `ID7`<br>
  Редактор и симулятор тем для Windows и macOS. В Studio 0.2.5 и автомобильном приложении 0.2.37 темы могут показывать штатный знак лимита и давление в шинах, если эти данные передаёт машина. Изменения этого выпуска проверены локально.<br>
  [ALMSTRA/idv7lol](https://github.com/ALMSTRA/idv7lol)

- **Cluster Centre, Info и Layouts** · `main` · `ID7`<br>
  Свои страницы между шкалами, показатели поверх карты и полная замена оформления.<br>
  [eroobeeroo/idrive7-cluster-info](https://github.com/eroobeeroo/idrive7-cluster-info)

- **E39 M5** · `main` · `ID7`<br>
  Классические шкалы M5 и анимированные стрелки на цифровой приборке.<br>
  [markoni1408/mgu-e39-m5-cluster](https://github.com/markoni1408/mgu-e39-m5-cluster)

- **Artura Cluster** · `main` · `ID7`<br>
  Оформление в стиле McLaren Artura для полностью цифровой приборки. Для каждого режима езды можно настроить шкалы и выбрать показания из 37 параметров. Нужен cluster-render. Автор проверил 0.4.1 на одной машине, новые цветовые схемы 0.5 — на компьютере.<br>
  [supercrossed/artura-cluster](https://github.com/supercrossed/artura-cluster)

- **KER Custom Cluster** · `main` · `ID7`<br>
  Меняет шкалы в зависимости от режима езды. В Sport и Sport+ показывает обороты на основной шкале, скорость на ленте. В Sport+ добавляет световую индикацию оборотов. Нужны приложение Custom cluster, служба Custom cluster (ker7123) и cluster-render.<br>
  [ker7123/ker_cluster](https://github.com/ker7123/ker_cluster)

- **Custom Cluster и Live2D** · `main` · `ID7`<br>
  Оформление в стиле Buick Grand National и спортивный вид со штатной картой при навигации. Для анимированного персонажа на проекции нужна модель Live2D.<br>
  [james10424/idrive7-custom](https://github.com/james10424/idrive7-custom)

- **Custom Logo** · `main` · `ID7`<br>
  Статичный логотип на приборке DKOMBI4. Размер и положение меняются через iDrive. Предварительная сборка.<br>
  [ovcearsasha-svg/custom-logo](https://github.com/ovcearsasha-svg/custom-logo)

- **Logo Lab** · `Releases` · `ID7`<br>
  Позволяет выбрать один из 72 логотипов и настроить его положение на приборке. Работает отдельно от приложения SpeedCAM. Для версии 0.1.14 нужны cluster-render от 0.5.7 и SpeedCAM Cluster Service от 0.1.2.<br>
  [skalitov-bit/logo-lab](https://github.com/skalitov-bit/logo-lab)

- **EVAHUD** · `Исходники` · `ID7`<br>
  Приборка и HUD в стиле Evangelion с разным оформлением для Sport, Comfort и Eco Pro. Для сборки понадобятся шрифты и SDK.<br>
  [PenguinDukeYDAuto/idrive7-EVAHUD](https://github.com/PenguinDukeYDAuto/idrive7-EVAHUD)

- **F-Series Cluster** · `main` · `ID7`<br>
  Аналоговые шкалы в стиле BMW F10, F15 и F25 с оранжевой подсветкой на цифровой приборке. Автор проверял оформление только на стенде.<br>
  [p0nyque/mgu-custom-obd-indicators](https://github.com/p0nyque/mgu-custom-obd-indicators)

- **Bleach Cluster** · `main` · `ID7`<br>
  Две темы по мотивам Bleach с показаниями автомобиля. Требуется cluster-render. Автор проверил сборку локально, работа на машине пока не подтверждена.<br>
  [gladiator175/bleach-mgu-gauges](https://github.com/gladiator175/bleach-mgu-gauges)

- **KurdBimmer Themes** · `main` · `ID7`<br>
  18 полноэкранных тем для iDrive 7. Автор проверял их на G20. Интерфейс на курдском языке (сорани).<br>
  [FDX100/KB](https://github.com/FDX100/KB)

- **Roiteam Cluster Themes** · `main` · `ID7`<br>
  24 темы с переключением по режиму езды. В отдельных темах доступны карта BMW или телефона, подсказки манёвров и предупреждения о стационарных камерах по данным OpenStreetMap.<br>
  [onurciner/roi-cluster](https://github.com/onurciner/roi-cluster)

- **Cluster Threeads** · `main` · `ID7`<br>
  Карта телефона занимает две трети приборки. Справа видны скорость, обороты и данные поездки. Кнопка BC переключает виджеты давления в шинах и расхода топлива. Манёвры можно вывести на HUD. Нужен Maps on Cluster. Автор проверял тему на дизельном X5 G05. Гибриды и электромобили пока не поддерживаются.<br>
  [adivro-hub/Cluster-threeads](https://github.com/adivro-hub/Cluster-threeads)

  - **Приборка Threeads на русском** · `main` · `ID7`<br>
    Можно менять размер и положение карты. В теме «Классика» карта расположена между круглыми шкалами тахометра и спидометра. Сборка заменяет оригинал с тем же идентификатором threeads_cluster. Перед переходом сохраните настройки.<br>
    [vlad-baychev/Cluster-Threeads-RU](https://github.com/vlad-baychev/Cluster-Threeads-RU)

- **Zeiger и Blitzer** · `main` · `ID7`<br>
  Темы Zeiger для Live Cockpit Professional 12,3″. В некоторых темах виден лимит, если его распознала штатная камера. Автор проверял Zeiger на G20. Нужен cluster-render. Отдельное приложение Blitzer предупреждает о камерах в Сербии и соседних странах. Покрытие России не заявлено.<br>
  [vucko-adv/apps](https://github.com/vucko-adv/apps)

[К разделам ↑](#contents)

<a name="hud"></a>

## 📊 Показания приборки и проекция HUD

> Авторы проектов называют приборную панель **cluster** или **KOMBI**. Для вывода информации на лобовое стекло нужна штатная проекция **HUD**.

- **Cluster+ и приложения chyiz** · `Releases` · `ID7`<br>
  Cluster+ добавляет мощность, температуру и передачу к штатным шкалам через cluster-render. В том же источнике есть Picture Frame для фото с USB, LocalSend для обмена файлами по Wi-Fi и Dashcam Sender для записей BMW Drive Recorder. Для беспроводной передачи фото нужна служба LocalSend.<br>
  [chyiz/mgu-apps](https://github.com/chyiz/mgu-apps)

  - **Исходный код Cluster+** · `Исходники` · `ID7`<br>
    Код и документация для разработчиков. Для установки через MGU Store используйте готовые выпуски chyiz/mgu-apps.<br>
    [chyiz/idrive7-cluster-plus](https://github.com/chyiz/idrive7-cluster-plus)

  - **Исходники Picture Frame** · `Исходники` · `ID7`<br>
    Фотографии и альбомы на центральном экране. Готовое приложение ставится из основного источника через Releases. USB работает самостоятельно, для передачи с телефона нужна служба MGU LocalSend от 0.2.3.<br>
    [chyiz/idrive7-picture-frame](https://github.com/chyiz/idrive7-picture-frame)

  - **Исходники MGU LocalSend** · `Исходники` · `ID7` · `ID8 (только служба)`<br>
    Обмен файлами с телефоном или компьютером в локальной сети. В основном источнике доступны приложение для ID7 и отдельная служба для ID7 и ID8.<br>
    [chyiz/mgu-localsend](https://github.com/chyiz/mgu-localsend)

  - **Исходники Dashcam Sender** · `Исходники` · `ID7`<br>
    Просмотр записей BMW Drive Recorder и перевод в MP4. Установочный пакет 0.1.6 в основном источнике требует службу mgu-localsend от 0.2.5.<br>
    [chyiz/idrive7-dashcam-sender](https://github.com/chyiz/idrive7-dashcam-sender)

- **Hybrid Cluster** · `Releases` · `ID7`<br>
  Оверлей приборки и штатного HUD для G05 xDrive45e и совместимых подключаемых гибридов с ID7. Показывает дополнительные показания, манёвры и расстояние. Для установки нужен cluster-render. Источник обновлений теперь называется hybrid-cluster.<br>
  [lukyanovmax/hybrid-cluster](https://github.com/lukyanovmax/hybrid-cluster)

- **M Track и Shift Lights** · `main` · `ID7`<br>
  Спортивное оформление приборки, подсказки переключения передач, давление наддува и температуры.<br>
  [pinguinooo/idrive7-apps](https://github.com/pinguinooo/idrive7-apps)

- **Gear on Cluster** · `main` · `ID7`<br>
  Отображение текущей передачи D1–D8 на приборке G20.<br>
  [sergshamiryan/mgu-gear-cluster](https://github.com/sergshamiryan/mgu-gear-cluster)

- **Сигналы поворота и слепых зон** · `Releases` · `ID7`<br>
  Показывает на проекции поворотники, предупреждения о слепых зонах, передачу и запас хода.<br>
  [mlurker/bmw-idrive7-apps](https://github.com/mlurker/bmw-idrive7-apps)

- **Поворотники на HUD, автозапуск карты CarPlay и «Строб»** · `main` · `ID7`<br>
  Стрелки поворотников на проекции и индикатор прогрева масла на приборке. Автозапуск карты через Vizualyse Cast и hook111 автор проверил с Яндексом на X7 G07. «Задний привод» временно отключает полный привод на X5 G05 и X6 G06 с блоком VIP 0F2520. «Строб» поочерёдно включает фары или противотуманки слева и справа. Автор проверил его на X6 G06. Используйте «Строб» только на закрытой площадке для шоу. Штатный ближний свет при этом может погаснуть.<br>
  [asloocod/bmw-mgu-apps-public](https://github.com/asloocod/bmw-mgu-apps-public)

  - **Передача и поворотники на HUD** · `main` · `ID7`<br>
    Экспериментальная версия «Поворотников на HUD» с индикацией передачи. Заменяет оригинальное приложение и его службу. Может сдвигать штатный указатель скорости, поэтому по умолчанию вывод выключен. На автомобиле версия 0.1.5 не проверена.<br>
    [airatik007/bmw-idrive7-hud-custom](https://github.com/airatik007/bmw-idrive7-hud-custom)

- **Customizer** · `main` · `ID7`<br>
  Индикатор режима движения с настройкой цвета, положения и размера. Есть профили водителей.<br>
  [glnulled/bmw-apps](https://github.com/glnulled/bmw-apps)

- **GearHUD** · `main` · `ID7`<br>
  Показывает выбранную передачу в режимах D, S и M на приборке, проекции или сразу на обоих экранах. Можно выбрать цвета и ночную яркость.<br>
  [rubenrios/gearhud](https://github.com/rubenrios/gearhud)

- **barin-fuel** · `main` · `ID7`<br>
  Добавляет к штатным шкалам средний расход, остаток топлива в литрах и температуру масла при прогреве. Подходит тем, кто хочет сохранить заводское оформление.<br>
  [barinOdUa/bmwcluster](https://github.com/barinOdUa/bmwcluster)

- **Roiteam Cluster Media** · `main` · `ID7`<br>
  Добавляет обложку и текст песни к штатной приборке. Можно включить предупреждение о стационарной камере впереди. Для него нужны данные GPS и сведения о камерах.<br>
  [onurciner/roi-cluster-assistant](https://github.com/onurciner/roi-cluster-assistant)

[К разделам ↑](#contents)

<a name="diagnostics"></a>

## 🔧 Диагностика и телеметрия

> В одном сборнике могут быть средства чтения и изменения настроек автомобиля. Перед сбросом ошибок сохраните коды и проверьте назначение выбранного инструмента.

- **Car Care, Drive Log и Fault Watch** · `main` · `ID7`<br>
  Car Care отслеживает интервалы ТО отдельно от штатной системы BMW. Drive Log записывает поездки, а Fault Watch сохраняет условия появления ошибок. Misfire Watch отслеживает пропуски зажигания по цилиндрам. В том же источнике есть Car Lyrics для вывода текста песен.<br>
  [arefahmad/idrive7-apps](https://github.com/arefahmad/idrive7-apps)

- **Расходы, Подсветка и Рядом** · `main` · `ID7` · `ID8`<br>
  Приложение «Расходы» определяет заправки по изменению уровня топлива, ведёт журнал работ и отслеживает интервалы ТО. Данные хранятся на MGU. В том же источнике есть «Подсветка» и «Рядом». Последнее приложение по GPS находит интересные места поблизости. Нужен idrive7-renderd.<br>
  [kazdenleo/mgu-car-expenses](https://github.com/kazdenleo/mgu-car-expenses)

- **Paget96 Garage** · `Releases` · `ID7` · `ID8 (Datalog, Health, Electric, Lights, Exhaust)`<br>
  Параметры двигателя, состояние автомобиля, управление светом и выхлопной заслонкой.<br>
  [Paget96/Paget96-Garage](https://github.com/Paget96/Paget96-Garage)

- **BimmerApps (ранее Woody Apps)** · `main` · `ID7`<br>
  Записывает поездки и видео, показывает параметры автомобиля и ошибки. Есть виджеты для проекции. Автор разрабатывает приложения на M3 G80.<br>
  [WoodyCode23/bimmerapps](https://github.com/WoodyCode23/bimmerapps)

- **Engine Care и Hybrid Cost** · `Releases` · `ID7`<br>
  Контроль параметров двигателя и расходов подключаемого гибрида. Есть управление подогревом руля, AirPlay и ТВ. Проверьте поддержку своей силовой установки.<br>
  [aurelmarius/bmw-apps](https://github.com/aurelmarius/bmw-apps)

- **OBD Bridge** · `main` · `ID7`<br>
  Подключает диагностику BM3 через точку доступа автомобиля. Перед установкой выберите в сборнике именно OBD Bridge.<br>
  [Noahbg/mgu-apps](https://github.com/Noahbg/mgu-apps)

- **Sideways** · `main` · `ID7` · `ID8`<br>
  Телеметрия дрифта для трека. Оценивает серии заносов и показывает результат на центральном экране. MGU Store собирает приложение прямо на головном устройстве. Нужен mgu-render.<br>
  [tensai011/sideways-mgu](https://github.com/tensai011/sideways-mgu)

  - **Исходный код Sideways** · `Исходники` · `ID7` · `ID8`<br>
    Копия исходников Sideways. Для установки через MGU Store используйте источник tensai011/sideways-mgu выше.<br>
    [jaimeen77-cmyk/sideways](https://github.com/jaimeen77-cmyk/sideways)

- **DPF/OPF Monitor** · `main` · `ID7` · `ID8 (проверка в эмуляторе)`<br>
  Показывает загрузку сажевого фильтра, температуру выхлопа и историю регенераций. Мониторинг дизеля автор проверял на X5 G05 25d с ID7. Для некоторых бензиновых моторов есть предварительный режим чтения OPF. Запрос регенерации дизеля проверяли только в симуляции.<br>
  [sas46/idrive7_dpf_app](https://github.com/sas46/idrive7_dpf_app)

- **VMGauge** · `main` · `ID7`<br>
  Выводит на центральный экран наддув, температуры, давление масла и другие параметры двигателя и трансмиссии. Набор доступных показаний зависит от блоков автомобиля.<br>
  [daniloz095/vmgauge](https://github.com/daniloz095/vmgauge)

- **Main Data** · `main` · `ID7`<br>
  Сводит на одном экране запас топлива и температуры двигателя и АКПП. Сравнивает VIN из двух блоков, если оба ответили. Интерфейс на русском.<br>
  [leks1107/main-data-mgu](https://github.com/leks1107/main-data-mgu)

- **Cockpit** · `main` · `ID7`<br>
  Показания двигателя, замеры разгона, журнал поездок, настройки сидений и подсветки. Автор проверял приложение на G26 M440i xDrive.<br>
  [snorkmitzumi/idrive-apps](https://github.com/snorkmitzumi/idrive-apps)

- **Terrain Monitor · xDrive Offroad Pro** · `Releases` · `ID7`<br>
  Показывает крен, тангаж, пробуксовку колёс и параметры полного привода. Есть русский интерфейс. Доступность показаний и камер зависит от комплектации.<br>
  [usbkrapal/xdrive-offroad-pro](https://github.com/usbkrapal/xdrive-offroad-pro)

- **Track Day Mode** · `main` · `ID7`<br>
  Сводка для трека на одном экране. Показывает давление и температуру шин, параметры масла, коробки и наддува. Автор ориентировался на M240i G42 с B58.<br>
  [juaneteavilan-spec/track-day-mode](https://github.com/juaneteavilan-spec/track-day-mode)

- **Пробег и расход** · `main` · `ID7`<br>
  Рассчитывает пройденное расстояние по скорости и времени, показывает статистику поездок и расход топлива. Поддерживает русский язык.<br>
  [kruglofed/kf-bmw-apps](https://github.com/kruglofed/kf-bmw-apps)

- **True Time, ECU Live Data и xDrive Live Data** · `main` · `ID7`<br>
  В сборнике есть замеры разгона и торможения с поправкой на уклон, запись параметров двигателя в CSV и показания крутящего момента по осям. Для дизелей доступен мониторинг DPF. Автор проверял приложения на 520d xDrive Touring G31 LCI. Чтобы получать только отмеченные тегами версии, выберите Tags.<br>
  [giuseppesalatino-boop/mgu-apps](https://github.com/giuseppesalatino-boop/mgu-apps)

  - **True Time, ECU Live Data и DPF Monitoring для ID8** · `main` · `ID8 (проверка в эмуляторе)`<br>
    Отдельная версия трёх приложений для широкого экрана. Нужен mgu-render. В этом источнике нет xDrive Live Data. На автомобиле с ID8 сборку пока не проверяли.<br>
    [giuseppesalatino-boop/mgu-apps-id8](https://github.com/giuseppesalatino-boop/mgu-apps-id8)

- **KER Log** · `main` · `ID7`<br>
  Записывает сигналы автомобиля и копирует журнал на флешку FAT32. На экране показывает заданную скорость и ступень дистанции адаптивного круиз-контроля. Разработан для X4 G02. Установите фоновую службу KER Log (drive log + USB) и приложение KER Log.<br>
  [ker7123/ker_tools](https://github.com/ker7123/ker_tools)

- **M Suits и Center Gear Overlay** · `main` · `ID7` · `ID8 (только M Suits, без проверки на машине)`<br>
  M Suits показывает параметры двигателя, строит графики за пять минут, выгружает данные в CSV, измеряет разгон и читает ошибки. Center Gear Overlay выводит передачу поверх штатных шкал и требует cluster-render.<br>
  [openringlabs/m-apps](https://github.com/openringlabs/m-apps)

[К разделам ↑](#contents)

<a name="media"></a>

## 🎬 Музыка, видео и браузер

> Для части приложений нужен интернет на головном устройстве или собственный медиасервер. Смотрите видео на стоянке.

- **Encore** · `main` · `ID7` · `ID8 (в эмуляторе)`<br>
  Обложка и синхронный текст текущей композиции на центральном экране. Текст загружается из LRCLIB, обложки — из iTunes или Deezer. Нужны интернет на MGU и рендерер. Для двух поколений предусмотрены разные пакеты. Версия 0.1.0 проверена в симуляторе.<br>
  [ItzGies/Encore](https://github.com/ItzGies/Encore)

- **RideTube** · `Releases` · `ID7`<br>
  YouTube на центральном экране, русский интерфейс, подписки и плейлисты. В версии 0.7.4 кнопка в плеере включает субтитры, в том числе у уже запущенного ролика. Требуются интернет на MGU, служба плеера 0.5.15 и jap-node22.<br>
  [JustAnotherPU/ridetube](https://github.com/JustAnotherPU/ridetube)

  - **RideTube от andrug05** · `Releases` · `ID7`<br>
    Версия 0.7.1 с отдельными настройками подключения для плеера. Поставляется со службой 0.6.6 и заменяет приложение и службу оригинального RideTube. Для обновлений выберите один источник.<br>
    [andrug05/tubevpn](https://github.com/andrug05/tubevpn)

- **TIDAL** · `Releases` · `ID7`<br>
  Музыка, клипы, избранное и плейлисты TIDAL. Обложка и прогресс трека выводятся на приборку.<br>
  [cosminmocan/idrive7-tidal](https://github.com/cosminmocan/idrive7-tidal)

- **Музыка офлайн** · `main` · `ID7`<br>
  Копирует треки с USB во внутреннюю память и воспроизводит их без интернета. Поддерживает MP3, M4A, FLAC и PCM WAV. Автор подтвердил импорт и воспроизведение MP3 на MGU. WAV на машине пока не проверяли.<br>
  [lamer80/mgu-id7-local-music](https://github.com/lamer80/mgu-id7-local-music)

- **PllanaCast** · `Releases` · `ID7`<br>
  Экспериментальный приёмник AirPlay для iDrive 7.<br>
  [pllanaio/bmw-airplay](https://github.com/pllanaio/bmw-airplay)

- **MGU Browser** · `Releases` · `ID7`<br>
  Браузер с управлением через iDrive. Его движок нужен для Lampa.<br>
  [pllanaio/mgu-browser](https://github.com/pllanaio/mgu-browser)

- **Lampa** · `Releases` · `ID7`<br>
  Клиент для просмотра фильмов и сериалов с управлением шайбой или касанием. Понадобится движок из pllanaio/mgu-browser.<br>
  [usbkrapal/mgu-lampa](https://github.com/usbkrapal/mgu-lampa)

- **MGU Media Client для Jellyfin** · `main` · `ID7`<br>
  Воспроизводит видео с собственного сервера Jellyfin. На стоянке можно выбрать вывод на приборку или HUD.<br>
  [leschi/mgu-media-client](https://github.com/leschi/mgu-media-client)

- **CarTV** · `Releases` · `ID7`<br>
  Воспроизводит на центральном экране собственные плейлисты M3U, потоки HLS и видео с сервера Jellyfin. Файлы MP4 и MOV можно передать с телефона по Wi-Fi. Встроенных телеканалов нет. Проект экспериментальный.<br>
  [adivro-hub/cartv](https://github.com/adivro-hub/cartv)

- **Moonride** · `Releases` · `ID7`<br>
  Транслирует игры и рабочий стол компьютера на экран BMW. Для запуска понадобятся дополнительные компоненты из инструкции автора.<br>
  [JustAnotherPU/moonride](https://github.com/JustAnotherPU/moonride)

- **Cast to Cluster** · `Releases` · `ID7`<br>
  Транслирует изображение на центральный экран, приборку или проекцию. С hook111 выводит второй экран CarPlay с картой. Можно менять масштаб, центрировать карту и включать карточки манёвров и времени в пути. Работа подсказок и автоматической смены дневного и ночного режимов зависит от навигатора и версии CarPlay.<br>
  [Vizualyse/idrive-apps](https://github.com/Vizualyse/idrive-apps)

- **Drive-In для Plex** · `main` · `ID7`<br>
  Клиент для собственной медиатеки Plex на центральном экране. Есть поиск и продолжение просмотра. Автор проверял приложение в эмуляторе.<br>
  [clucraft/plex-idrive](https://github.com/clucraft/plex-idrive)

[К разделам ↑](#contents)

<a name="network"></a>

## 🖥️ Система и виджеты MGU

> Здесь собраны инструменты для главного экрана и проверки состояния головного устройства.

- **CarPlay WAN Monitor** · `main` · `ID7`<br>
  Показывает состояние соединения CarPlay, сетевых интерфейсов и объём трафика. Настройки сети остаются без изменений.<br>
  [Resul9704/MGU-CarPlay-WAN-Monitor](https://github.com/Resul9704/MGU-CarPlay-WAN-Monitor)

- **iDrive Monitor** · `Releases` · `ID7`<br>
  В фоне следит за загрузкой процессора и расходом памяти MGU. При нехватке ресурсов показывает уведомление. В этом же источнике есть Node.js 22 для Moonride и RideWatch. Русская версия монитора доступна в сборнике shakhid.<br>
  [JustAnotherPU/mgu-apps](https://github.com/JustAnotherPU/mgu-apps)

- **System Monitor** · `main` · `ID7`<br>
  Загрузка процессора и расход оперативной памяти головного устройства.<br>
  [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor)

- **MGU Storage Monitor** · `USB` · `ID7`<br>
  Показывает свободное, занятое и зарезервированное место в файловой системе MGU. Работает только на чтение. Для установки автор рекомендует USB-архив из релиза.<br>
  [BMWEnthusiastUK/mgu-storage-monitor](https://github.com/BMWEnthusiastUK/mgu-storage-monitor)

- **MGU Widget App** · `Releases` · `ID7`<br>
  Запускает установленные приложения из виджетов главного экрана iDrive. Каждому виджету можно назначить своё приложение. Тестовую версию проверяли на G01. Есть ограничения по прошивке.<br>
  [dorindumitras/mgu-widget-app](https://github.com/dorindumitras/mgu-widget-app)

- **AA DPI** · `main` · `ID7`<br>
  Уменьшает элементы Android Auto на центральном экране. Телефон получает значение плотности экрана, равное 80% от штатного. После установки или удаления нужно перезапустить головное устройство.<br>
  [adammann93/mgu-aa-dpi](https://github.com/adammann93/mgu-aa-dpi)

[К разделам ↑](#contents)

<a name="comfort"></a>

## 💡 Комфорт, звук и умный дом

- **Ambient Drive** · `main` · `ID7`<br>
  Меняет цвет подсветки салона при смене режима езды или переводе селектора в M/S.<br>
  [dorindumitras/ambient-drive](https://github.com/dorindumitras/ambient-drive)

- **KER Ambient** · `main` · `ID7`<br>
  Настройка цвета подсветки по девяти зонам и три профиля для всего салона. Приложение на корейском языке рассчитано на X4 G02 с экраном 1920 × 720. Нужен сенсорный ввод.<br>
  [ker7123/ker_ambient](https://github.com/ker7123/ker_ambient)

- **Teplo** · `main` · `ID7`<br>
  При холодном старте включает подогрев руля и передних сидений по наружной температуре. Для каждого сиденья можно задать свой уровень. Автоматика по умолчанию выключена. Версию 0.2.1 автор проверял только на стенде.<br>
  [sargsyanvlad/teplo](https://github.com/sargsyanvlad/teplo)

- **EQ Config** · `Releases` · `ID7`<br>
  Настройка звуковой сцены для Stereo и Harman Kardon. Для Harman Kardon доступны также профили эквалайзера и объёмный звук. Автор проверял приложение только на Harman Kardon.<br>
  [timokhin/id7-eq-config](https://github.com/timokhin/id7-eq-config)

- **Home Assistant** · `main` · `ID7`<br>
  Управление освещением умного дома из iDrive.<br>
  [markoni1408/mgu-homeassistant](https://github.com/markoni1408/mgu-homeassistant)

- **RideWatch** · `Releases` · `ID7`<br>
  Просмотр домашних камер на центральном экране. Поддерживает UniFi Protect и RTSP. Нужен сервер в домашней сети.<br>
  [JustAnotherPU/ridewatch](https://github.com/JustAnotherPU/ridewatch)

- **BMW Weather** · `main` · `ID7`<br>
  Прогноз погоды Open-Meteo и виджет главного экрана. Интерфейс на румынском.<br>
  [flash8523/bmw-weather-mgu](https://github.com/flash8523/bmw-weather-mgu)

- **Engine Sound** · `main` · `ID7`<br>
  Воспроизводит через динамики салона синтезированный звук двигателя. Звук зависит от оборотов, нагрузки и передачи. Автор разрабатывал приложение для G20 320d.<br>
  [loenne007/idrive-enginesound](https://github.com/loenne007/idrive-enginesound)

- **BMW Weather Bridge** · `main` · `ID7`<br>
  Экспериментальный проект для штатного виджета погоды. Загружает прогноз, обновляет локальные данные и показывает диагностику. Вывод прогноза в штатном интерфейсе на машине пока не подтверждён.<br>
  [andrug05/bmwweather](https://github.com/andrug05/bmwweather)

[К разделам ↑](#contents)

<a name="games"></a>

## 🎮 Игры

> Запускайте игры на стоянке. Перед установкой посмотрите, поддерживает ли игра управление шайбой iDrive или требует сенсорного экрана.

- **PS Remote Play** · `USB` · `ID7`<br>
  Транслирует игры с PS4 и PS5 на центральный экран. Поддерживает подключение по локальной сети и через PSN. Настройка с телефона по QR-коду. Автор проверял сборку на G30 с iDrive 7. Для установки выберите отдельный USB-архив PS Remote Play в Releases.<br>
  [sashkafff-ai/bmw-g30-idrive7-apps](https://github.com/sashkafff-ai/bmw-g30-idrive7-apps)

- **BMW Games** · `Releases` · `ID7`<br>
  Гонки, пасьянс, блэкджек, змейка и другие игры с управлением через iDrive.<br>
  [aurelmarius/bmw-games](https://github.com/aurelmarius/bmw-games)

- **M Arcade** · `main` · `ID7`<br>
  Шесть классических игр, включая 2048, сапёра и змейку. Есть таблица рекордов.<br>
  [iAbadia/idrive-games](https://github.com/iAbadia/idrive-games)

- **Нарды и тетрис** · `main` · `ID7`<br>
  Две офлайн-игры для iDrive 7. Описание на русском.<br>
  [mistergahan/mgu-backgammon](https://github.com/mistergahan/mgu-backgammon)

- **Parked Games** · `main` · `ID7`<br>
  Восемь мини-игр с управлением шайбой iDrive или касанием.<br>
  [MaxxxFoka/IDRIVE7GAMES](https://github.com/MaxxxFoka/IDRIVE7GAMES)

- **Flappy Bird и Chrome Dino** · `main` · `ID7` · `ID8 (проверка в симуляторе)`<br>
  Две аркады с управлением шайбой или касанием. В Chrome Dino есть четыре уровня сложности, личные рекорды и онлайн-рейтинг. Игры устанавливаются по отдельности.<br>
  [arudmin/mguapps](https://github.com/arudmin/mguapps)

[К разделам ↑](#contents)

<!-- /projects -->

## Как дополнить каталог

Нашли новый проект? [Пришлите ссылку и короткое описание](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add.yml). Если уже ставили приложение, [поделитесь результатом](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update.yml). Особенно полезны кузов, версия ПО, комплектация и версия приложения. Перед публикацией фото закройте личные данные.

[Как внести правку и подготовить список для чата](CONTRIBUTING.md) · [История изменений](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/commits/main/README.md) · [К разделам ↑](#contents)

Это независимая подборка сообщества владельцев BMW. Условия использования и инструкции по установке смотрите в репозиториях авторов.
