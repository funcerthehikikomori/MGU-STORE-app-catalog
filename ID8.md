<!-- Автоматическая подборка. Правьте карточки в README.md. -->

# BMW iDrive 8 · Приложения для MGU Store

[**Все (143)**](README.md)　·　[**ID7 (135)**](ID7.md)　·　**ID8 (30)**

Подборка для **ID8** по данным авторов. В скобках указаны ограничения и отдельные компоненты. Проверьте комплектацию и прошивку перед установкой. Тестируйте на стоянке.

[Как добавить источник](README.md#install) · [Как дополнить каталог](CONTRIBUTING.md)

> Каталог носит справочный характер. При использовании приложений соблюдайте законодательство РФ. Просим не размещать здесь инструкции по обходу ограничений доступа, рекламу соответствующих средств и ссылки на такие материалы. Чтобы сообщить о спорной записи, укажите её название без повторной публикации ссылки.

<a name="contents"></a>

## Содержание

Репозиториев — 30 · Редакция от 29.12.2026

| Раздел | Репозитории |
| --- | ---: |
| [📦 Магазин и сборники приложений](#store) | 8 |
| [🗺️ Карты и навигация](#maps) | 1 |
| [📷 Камеры, ограничения скорости и АЗС](#cameras) | 3 |
| [📊 Показания приборки и проекция HUD](#hud) | 7 |
| [🔧 Диагностика и телеметрия](#diagnostics) | 9 |
| [🎬 Музыка, видео и браузер](#media) | 1 |
| [🎮 Игры](#games) | 1 |

<a name="store"></a>

## 📦 Магазин и сборники приложений

- **MGU Store** · `Справка` · `ID8`<br>
  Магазин для установки и обновления приложений на MGU. Автор объясняет, как впервые установить магазин, подключить источники и управлять им с телефона.<br>
  [robertnisipeanu/mgu-store](https://github.com/robertnisipeanu/mgu-store)

- **Awesome BMW MGU** · `Справка` · `ID8`<br>
  Подборка приложений, инструментов и материалов для разработчиков с пометками о совместимости.<br>
  [FidelisClayton/awesome-bmw-mgu](https://github.com/FidelisClayton/awesome-bmw-mgu)

- **AQ MGU** · `Releases` · `ID8 (ветка id8)`<br>
  Сборник приложений для iDrive 7 и 8. Готовые пакеты доступны через Releases. Для сборки на головном устройстве выберите ветку main для ID7 или id8 для ID8. Игры вынесены в ветку games.<br>
  [tiraUnderCode23/AQ_MGU](https://github.com/tiraUnderCode23/AQ_MGU)

  - **Car Lyrics для iDrive 8** · `main` · `ID8`<br>
    Отдельная сборка Car Lyrics 0.3.10 для вывода текста песни. Может помочь, если при установке из AQ MGU магазин не определяет поколение iDrive, а повторная загрузка превышает лимит 64 МБ. Один пользователь подтвердил работу на ID8.<br>
    [snow1226-code/car-lyrics-id8](https://github.com/snow1226-code/car-lyrics-id8)

- **Приложения на русском** · `main` · `ID8 (в том числе Fault Scanner, Live Data и Redline)`<br>
  Темы, виджеты, диагностика, управление подсветкой и сиденьями. Для браузера, AirPlay и видео откройте «Дополнительные приложения» и выберите «Подключить медиа-каталог». Основной источник оставьте подключённым.<br>
  [DarkMuse1/idrive7-apps-ru](https://github.com/DarkMuse1/idrive7-apps-ru)

- **«Яндекс Стрелка», «Студия света» и мультимедиа** · `Releases` · `ID8 (только «Студия света»)`<br>
  На ID8 доступна «Студия света». На ID7 «Яндекс Стрелка» показывает на приборке и HUD расстояние до камеры, вид контроля и известный лимит. Есть данные по Москве и области. Работа поверх подсказок Яндекса в CarPlay требует проверки. Для ID7 также есть «Маяк», Bimmer Code, VK Видео и RUTUBE.<br>
  [istt1899/x3](https://github.com/istt1899/x3)

- **iDrive Custom Apps** · `main` · `ID8 (M Vitals, Redline, Fault Scanner)`<br>
  M Vitals, Redline, замеры разгона и диагностика. Здесь же лежат движок отрисовки и инструменты, которые нужны некоторым сторонним приложениям.<br>
  [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps)

- **IterioDev** · `Tags` · `ID8`<br>
  Drive Recorder, вывод камеры при повороте и трансляция экрана. В Overlays для ID8 есть ярлыки в панели климата и подсказки переключения передач для машин без штатных Shift Lights. Поддержка ID7 зависит от приложения и его версии.<br>
  [IterioDev/car-apps](https://github.com/IterioDev/car-apps)

[К разделам ↑](#contents) · [Все поколения](README.md#store)

<a name="maps"></a>

## 🗺️ Карты и навигация

- **Maps on Cluster** · `Releases` · `ID8 (CarPlay)`<br>
  На ID7 выводит Яндекс Карты, Waze, Apple Maps и Google Maps через CarPlay, Google Maps через Android Auto. Для карты CarPlay на приборке есть режимы Dark, Light и Auto. Можно выбрать карточку манёвра от телефона или приложения, для второй изменить размер от 75 до 150%. На ID8 поддержка зависит от прошивки. Карта на HUD экспериментальная, на ID8 нужен уже работающий вывод на приборке.<br>
  [robertnisipeanu/idrive-apps](https://github.com/robertnisipeanu/idrive-apps)

[К разделам ↑](#contents) · [Все поколения](README.md#maps)

<a name="cameras"></a>

## 📷 Камеры, ограничения скорости и АЗС

- **SpeedCAM для iDrive 8** · `Releases` · `ID8 (экспериментально)`<br>
  В версии 0.1.9 дальность предупреждения зависит от типа камеры или препятствия. База устанавливается автоматически и работает без интернета. Нужны SpeedCAM ID8 Voice и cluster-render от 0.10.0. Приборку и HUD включают в настройках. Автор пока не подтвердил работу GPS, звука и вывода на машине.<br>
  [skalitov-bit/speedcam-id8-beta](https://github.com/skalitov-bit/speedcam-id8-beta)

- **BimmerVision** · `Releases` · `ID8 (бета для x86-64)`<br>
  Записывает видео с четырёх штатных камер Surround View на флешку USB 3.0 или новее. Для ID7 вышла версия 0.2.156, для ID8 на x86-64 — бета 0.2.146. Запись с камер на ID8 пока не подтверждена. На ARM64 доступен только тест меню и контроллера без записи.<br>
  [Hexphase/BimmerVision](https://github.com/Hexphase/BimmerVision)

- **Fuel MGU · Где бензин** · `main` · `ID8 (по манифесту, без проверки на машине)`<br>
  Ищет ближайшую заправку по координатам автомобиля и выводит информацию на приборку или HUD. Прототип.<br>
  [arudmin/mgugdebenz](https://github.com/arudmin/mgugdebenz)

[К разделам ↑](#contents) · [Все поколения](README.md#cameras)

<a name="hud"></a>

## 📊 Показания приборки и проекция HUD

- **Cluster+ и приложения chyiz** · `Releases` · `ID8 (только служба MGU LocalSend)`<br>
  На ID7 Cluster+ добавляет к штатным шкалам мощность, температуру и передачу через cluster-render. Picture Frame показывает фото с USB, Dashcam Sender передаёт записи BMW Drive Recorder, LocalSend обменивается файлами по Wi-Fi. Для ID8 доступна только фоновая служба LocalSend.<br>
  [chyiz/mgu-apps](https://github.com/chyiz/mgu-apps)

  - **Исходники MGU LocalSend** · `Исходники` · `ID8 (только служба)`<br>
    Обмен файлами с телефоном или компьютером в локальной сети. В основном источнике доступны приложение для ID7 и отдельная служба для ID7 и ID8.<br>
    [chyiz/mgu-localsend](https://github.com/chyiz/mgu-localsend)

- **Schnimo** · `main` · `ID8 (центральный виджет)`<br>
  На ID7 можно выбрать гоночную панель или круглые шкалы. На ID8 виджет занимает середину приборки. Есть индикаторы переключения передач над картой, вывод наддува и температур на HUD. Для приборки нужен cluster-render.<br>
  [schnimo/qm-apps](https://github.com/schnimo/qm-apps)

- **Dash и Vitals** · `main` · `ID8 (экспериментально)`<br>
  Dash выводит между штатными шкалами два циферблата, спортивный тахометр или цифровую скорость. Можно создать свою компоновку. Vitals показывает температуры жидкостей, давление и температуру шин. Автор пока не проверял эти виджеты на машине.<br>
  [grabandrey/idrive-apps](https://github.com/grabandrey/idrive-apps)

- **Прогрев и наддув** · `main` · `ID8 (экспериментально)`<br>
  Виджет для приборки с тахометром, передачей, давлением наддува и температурой масла в двигателе и коробке. Два варианта отображения. Нужен cluster-render. На машине пока не проверен.<br>
  [basckak/boost](https://github.com/basckak/boost)

- **Esagono Cluster** · `main` · `ID8 (экспериментально)`<br>
  Кольцевой тахометр с подсказкой переключения передачи в центре приборки. Есть цвета Comfort, Sport и Track. Нужен cluster-render от 0.6.9, для чтения оборотов — hmictl из Overlays или Comfort от IterioDev.<br>
  [grabandrey/esagono-cluster](https://github.com/grabandrey/esagono-cluster)

  - **Esagono Settings для ID8** · `main` · `ID8`<br>
    Альтернативное меню настроек для тех, у кого не открывается штатная плитка Esagono. Заменяет только приложение настроек, нужна установленная служба Esagono Cluster. Владелец M340i 2024 года подтвердил работу 0.1.2. Новый графический режим проверяли в симуляторе.<br>
    [snow1226-code/esagono-id8](https://github.com/snow1226-code/esagono-id8)

[К разделам ↑](#contents) · [Все поколения](README.md#hud)

<a name="diagnostics"></a>

## 🔧 Диагностика и телеметрия

- **Расходы, Подсветка и Рядом** · `main` · `ID8`<br>
  Приложение «Расходы» определяет заправки по изменению уровня топлива, ведёт журнал работ и отслеживает интервалы ТО. Данные хранятся на MGU. В том же источнике есть «Подсветка» и «Рядом». Последнее приложение по GPS находит интересные места поблизости. Нужен idrive7-renderd.<br>
  [kazdenleo/mgu-car-expenses](https://github.com/kazdenleo/mgu-car-expenses)

- **Paget96 Garage** · `Releases` · `ID8 (Datalog, Health, Electric, Lights, Exhaust)`<br>
  Параметры двигателя, состояние автомобиля, управление светом и выхлопной заслонкой.<br>
  [Paget96/Paget96-Garage](https://github.com/Paget96/Paget96-Garage)

- **Sideways** · `main` · `ID8`<br>
  Телеметрия дрифта для трека. Оценивает серии заносов и показывает результат на центральном экране. MGU Store собирает приложение прямо на головном устройстве. Нужен mgu-render.<br>
  [tensai011/sideways-mgu](https://github.com/tensai011/sideways-mgu)

  - **Исходный код Sideways** · `Исходники` · `ID8`<br>
    Копия исходников Sideways. Для установки через MGU Store используйте источник tensai011/sideways-mgu выше.<br>
    [jaimeen77-cmyk/sideways](https://github.com/jaimeen77-cmyk/sideways)

- **DPF/OPF Monitor** · `main` · `ID8 (проверка в эмуляторе)`<br>
  Показывает загрузку сажевого фильтра, температуру выхлопа и историю регенераций. Мониторинг дизеля автор проверял на X5 G05 25d с ID7. Для некоторых бензиновых моторов есть предварительный режим чтения OPF. Запрос регенерации дизеля проверяли только в симуляции.<br>
  [sas46/idrive7_dpf_app](https://github.com/sas46/idrive7_dpf_app)

- **M Power** · `main` · `ID8`<br>
  Показывает на центральном экране мощность, крутящий момент, наддув, передачу и перегрузки. Есть бортовой компьютер и таймер. Версию 1.6.1 автор проверил на M3 G80 с механической коробкой и ID8.<br>
  [KKJatt/M-Power](https://github.com/KKJatt/M-Power)

- **Panel M2 и M Race Chrono** · `main` · `ID8`<br>
  Panel M2 показывает температуры и наддув на M2 G87 с S58. M Race Chrono измеряет время круга по GPS. Меню на испанском. Автор проверил хронометраж на G87, а Panel M2 — в эмуляторе.<br>
  [najarro/idrive8-apps](https://github.com/najarro/idrive8-apps)

- **True Time, ECU Live Data и DPF Monitoring для ID8** · `main` · `ID8 (проверка в эмуляторе)`<br>
  Отдельная версия трёх приложений для широкого экрана. Нужен mgu-render. В этом источнике нет xDrive Live Data. На автомобиле с ID8 сборку пока не проверяли.<br>
  [giuseppesalatino-boop/mgu-apps-id8](https://github.com/giuseppesalatino-boop/mgu-apps-id8)

- **M Suits и Center Gear Overlay** · `main` · `ID8 (только M Suits, без проверки на машине)`<br>
  M Suits показывает параметры двигателя, строит графики за пять минут, выгружает данные в CSV, измеряет разгон и читает ошибки. Center Gear Overlay выводит передачу поверх штатных шкал и требует cluster-render.<br>
  [openringlabs/m-apps](https://github.com/openringlabs/m-apps)

[К разделам ↑](#contents) · [Все поколения](README.md#diagnostics)

<a name="media"></a>

## 🎬 Музыка, видео и браузер

- **Encore** · `main` · `ID8 (в эмуляторе)`<br>
  Обложка и синхронный текст текущей композиции на центральном экране. Текст загружается из LRCLIB, обложки — из iTunes или Deezer. Нужны интернет на MGU и рендерер. Для двух поколений предусмотрены разные пакеты. Версия 0.1.0 проверена в симуляторе.<br>
  [ItzGies/Encore](https://github.com/ItzGies/Encore)

[К разделам ↑](#contents) · [Все поколения](README.md#media)

<a name="games"></a>

## 🎮 Игры

- **Flappy Bird и Chrome Dino** · `main` · `ID8 (проверка в симуляторе)`<br>
  Две аркады с управлением шайбой или касанием. В Chrome Dino есть четыре уровня сложности, личные рекорды и онлайн-рейтинг. Игры устанавливаются по отдельности.<br>
  [arudmin/mguapps](https://github.com/arudmin/mguapps)

[К разделам ↑](#contents) · [Все поколения](README.md#games)
