# BMW iDrive 7 and 8 · Apps for MGU Store

<!-- filters -->

[Русский](README.md) · **English**

**All (143)**　·　[**ID7 (135)**](ID7.en.md)　·　[**ID8 (30)**](ID8.en.md)

🧪 The author describes the build as experimental or has yet to confirm in-car testing. Check the version or feature in brackets. Unmarked entries may also be untested.

<!-- /filters -->

Choose your iDrive generation to find apps for BMW head units, including maps on the cluster, camera alerts, themes, diagnostics and media. Each listing links to the author's repository and shows the installation channel.

Compatibility comes from project authors. Notes in brackets identify supported components and limitations. A repository that supports both generations appears in both lists.

<!-- notice -->
> This independent community catalog is for reference. Please comply with applicable laws, including those of the Russian Federation. Please keep instructions for bypassing access restrictions, promotions for such tools and links to them out of this catalog. To flag a listing, give its name without reposting the material.
<!-- /notice -->

[How to add a source](#install) · [Suggest a project](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add-en.yml) · [Report a change](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update-en.yml)

<a name="contents"></a>

## Contents

<!-- index -->

**143 repositories** · **10 sections** · Updated 2026-12-29

| Section | All | ID7 | ID8 |
| --- | ---: | ---: | ---: |
| [📦 Store and app collections](#store) | 11 | [10](ID7.en.md#store) | [8](ID8.en.md#store) |
| [🗺️ Maps and navigation](#maps) | 17 | [17](ID7.en.md#maps) | [1](ID8.en.md#maps) |
| [📷 Cameras, speed limits and fuel stations](#cameras) | 15 | [14](ID7.en.md#cameras) | [3](ID8.en.md#cameras) |
| [🎨 Instrument cluster themes](#themes) | 21 | [21](ID7.en.md#themes) | — |
| [📊 Cluster readings and head-up display](#hud) | 21 | [17](ID7.en.md#hud) | [7](ID8.en.md#hud) |
| [🔧 Diagnostics and telemetry](#diagnostics) | 22 | [20](ID7.en.md#diagnostics) | [9](ID8.en.md#diagnostics) |
| [🎬 Music, video and browsers](#media) | 15 | [15](ID7.en.md#media) | [1](ID8.en.md#media) |
| [🖥️ MGU system and widgets](#network) | 6 | [6](ID7.en.md#network) | — |
| [💡 Comfort, sound and smart home](#comfort) | 9 | [9](ID7.en.md#comfort) | — |
| [🎮 Games](#games) | 6 | [6](ID7.en.md#games) | [1](ID8.en.md#games) |
| **Total** | **143** | **135** | **30** |

120 main repositories and 23 related repositories. Select a number in the ID7 or ID8 column to open that section for your car.

<!-- /index -->

<a name="install"></a>

## How to add a source in MGU Store

1. Open the repository linked under the app. Check the author's requirements for firmware, cluster type and dependencies.
2. In [MGU Store](https://github.com/robertnisipeanu/mgu-store#sources), open **Sources → Add source**. Older versions have **Add source** under **Settings**. If the source is already connected, open it.
3. Enter the owner's name and repository, such as `robertnisipeanu/idrive-apps`, or paste its full GitHub URL. Select the channel shown beside the app.
4. Find the app in the store. If more than one source offers the package, choose one for updates. On iDrive 8, installations and removals take effect after a head unit restart.

If the on-screen keyboard is unavailable on iDrive 8, enable **Settings → Phone access → On**, connect your phone to the vehicle hotspot and scan the QR code. Add the source from your phone and turn **Phone access** off.

| Label | What to choose |
| --- | --- |
| `main` | Select the `main` branch under Branch. |
| `Releases` | Use packages published in GitHub releases. |
| `Tags` | Follow tagged versions. |
| `Package` | Check the installable format in Releases against the author's instructions. |
| `USB` | Download the archive and prepare a USB drive following the project guide. |
| `Source code` | Check the build guide or use the linked packaged version. |
| `Guide` | Open the documentation or collection in your browser. |
| `Check first` | The installation method is unconfirmed. Check the author's documentation. |

> Add the individual project's address to the car. This catalog is a directory of third-party apps. Install and test them while parked.

[Back to contents ↑](#contents)

<!-- projects -->

<a name="store"></a>

## 📦 Store and app collections

> Start with the MGU Store guide if you have yet to install the store. Check Sources before adding a repository. Some projects, including Maps on Cluster, are already included.

- **MGU Store** · `Guide` · `ID7` · `ID8`<br>
  Install and update apps on the MGU head unit. The guide covers initial setup, adding sources and managing the store from a phone.<br>
  [robertnisipeanu/mgu-store](https://github.com/robertnisipeanu/mgu-store)

- **Awesome BMW MGU** · `Guide` · `ID7` · `ID8`<br>
  A collection of apps, tools and developer resources with compatibility notes.<br>
  [FidelisClayton/awesome-bmw-mgu](https://github.com/FidelisClayton/awesome-bmw-mgu)

- **AQ MGU** · `Releases` · `ID7 (🧪 CarLink, Browser)` · `ID8 (id8 branch, 🧪 True Time, DPF Monitoring, ECU Live Data)`<br>
  App collection for both generations. Choose Releases for ready-made packages. For on-device builds, use the main branch on ID7 or id8 on ID8. Games have a separate games branch.<br>
  [tiraUnderCode23/AQ_MGU](https://github.com/tiraUnderCode23/AQ_MGU)

  - **Car Lyrics for iDrive 8** · `main` · `ID8`<br>
    Standalone build of Car Lyrics 0.3.10. Useful when AQ MGU fails to detect the iDrive generation and the next download exceeds 64 MB. One owner confirmed it works on ID8.<br>
    [snow1226-code/car-lyrics-id8](https://github.com/snow1226-code/car-lyrics-id8)

- **Apps in Russian** · `main` · `ID7` · `ID8 (including Fault Scanner, Live Data and Redline)`<br>
  Themes, widgets, diagnostics, lighting and seat controls. For the browser, AirPlay and video, open Additional apps and connect the media catalog. Keep the main source connected.<br>
  [DarkMuse1/idrive7-apps-ru](https://github.com/DarkMuse1/idrive7-apps-ru)

- **Yandex Strelka, Light Studio and media** · `Releases` · `ID7 (🧪 Bimmer Code)` · `ID8 (Light Studio only)`<br>
  ID8 supports Light Studio only. On ID7, Yandex Strelka shows camera distance, enforcement type and known speed limits on the cluster and HUD around Moscow. CarPlay overlay support needs confirmation. ID7 also has Mayak, Bimmer Code, VK Video and RUTUBE.<br>
  [istt1899/x3](https://github.com/istt1899/x3)

- **BMW 3 Series apps** · `main` · `ID7 (🧪 Heating Comfort on G30, Eco Coach)`<br>
  Animated home screen backgrounds, Spotify lyrics on the cluster, ambient lighting and heating controls.<br>
  [NamelsMissing/mgu-apps](https://github.com/NamelsMissing/mgu-apps)

- **iDrive Custom Apps** · `main` · `ID7 (🧪 Engine Config, Transmission Config)` · `ID8 (M Vitals, Redline, Fault Scanner)`<br>
  M Vitals, Redline, acceleration timing and diagnostics. Includes the renderer and tools required by some third-party apps.<br>
  [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps)

- **DimonPrograms** · `main` · `ID7 (🧪 Transmission Config, xDrive)`<br>
  Live engine readings, fault codes, acceleration timing and lap times.<br>
  [DimonPrograms/dimonprograms-apps](https://github.com/DimonPrograms/dimonprograms-apps)

- **IterioDev** · `Tags` · `ID7 (selected versions, 🧪 Ambient Light and Seats)` · `ID8`<br>
  Drive Recorder, side camera views when turning and screen sharing. Overlays on ID8 adds shortcuts to the climate bar and shift lights for cars without factory shift lights. Check each app and version for ID7 support.<br>
  [IterioDev/car-apps](https://github.com/IterioDev/car-apps)

- **iDrive 7 apps in Russian and English** · `Releases` · `ID7`<br>
  HUD Signals 0.3.3 can add up to three readings beside the indicators. Includes Side View for cars with 360° cameras, Russian versions of Cluster+ and iDrive Monitor, and Cockpit Plus and Auto Mode for plug-in hybrids. Language follows iDrive settings.<br>
  [shakhid/idrive7-apps](https://github.com/shakhid/idrive7-apps)

[Back to contents ↑](#contents)

<a name="maps"></a>

## 🗺️ Maps and navigation

> **Yandex Maps via CarPlay.** Select Map view on the cluster and start a route. On ID7, **From map app (CarPlay)** lets the navigation app draw the guidance. If the Yandex arrow is offset, try a top or below-arrow position under **Turn card**. Show example tests the card layout and is hidden in From map app mode. [Settings and compatibility](https://github.com/robertnisipeanu/idrive-apps/blob/main/apps/robertn_waze_cluster/README.md).

- **Maps on Cluster** · `Releases` · `ID7 (🧪 HUD map)` · `ID8 (CarPlay, 🧪 HUD)`<br>
  On ID7, display Yandex Maps, Waze, Apple Maps or Google Maps via CarPlay, or Google Maps via Android Auto. CarPlay offers Dark, Light and Auto modes. Choose the phone or app turn card and scale the latter from 75 to 150%. ID8 depends on firmware. The experimental HUD map on ID8 needs an active cluster map.<br>
  [robertnisipeanu/idrive-apps](https://github.com/robertnisipeanu/idrive-apps)

  - **CarsMoto Maps** · `main` · `ID7`<br>
    Adds a Yandex profile and horizontal map adjustment in one-pixel steps. Includes a Russian interface. Replaces the original Maps on Cluster components.<br>
    [Carsmoto/MGU-Apps](https://github.com/Carsmoto/MGU-Apps)

  - **Manual CarPlay calibration** · `Releases` · `ID7 (🧪 HUD map)`<br>
    Adjust resolution, zoom and placement on both axes. Replaces Maps on Cluster components and uses an older waze-on-cluster 0.14.18. Also offers BMW Maintenance, a separate service log for the G30 LCI 530i.<br>
    [Vlad95v/yandex-maps-mgu](https://github.com/Vlad95v/yandex-maps-mgu)

  - **Maps on cluster (fast)** · `Releases` · `ID7`<br>
    Zoom from 100 to 400% and pan instantly. Resolution changes require an MGU restart. Replaces the app and waze-on-cluster service. Requires the original cluster-render. The author tested Android Auto on an X5 G05 45e.<br>
    [str8spir/fast-maps-cluster](https://github.com/str8spir/fast-maps-cluster)

  - **Yandex Map Fix for older versions** · `main` · `ID7`<br>
    Centres Yandex Maps in CarPlay. The author says a separate fix is usually unnecessary with waze-on-cluster 0.15.0 or later.<br>
    [CEBEP-SPB/MGUAPPS](https://github.com/CEBEP-SPB/MGUAPPS)

  - **Yandex Safe Area** · `main` · `ID7`<br>
    Moves the CarPlay guidance area for Yandex. This affects other navigation apps as well. Check your waze-on-cluster version before installing.<br>
    [Dimanqe/cluster-yandex-safearea-fix](https://github.com/Dimanqe/cluster-yandex-safearea-fix)

  - **FULLMAP** · `Releases` · `ID7`<br>
    Classic and full-screen maps with soft edges, per-driver zoom settings and simultaneous cluster and HUD output. In 3.1.26 the Trip card moves up to show the odometer. Requires a matching fullmap-map and shared cluster-render 0.11.1 or later. Check migration instructions for older engines.<br>
    [atlanteg/FULLMAP](https://github.com/atlanteg/FULLMAP)

  - **Big cluster map** · `main` · `ID7 (🧪 awaiting in-car testing)`<br>
    Extends the phone map behind both dials or over the tachometer and hides the factory media widget. Requires waze-on-cluster 0.18.0+ and cluster-render 0.10.0+ already installed. Designed for the F40. Awaiting in-car testing.<br>
    [Avie932/big-cluster-map](https://github.com/Avie932/big-cluster-map)

- **Cluster Nav Card** · `main` · `ID7`<br>
  Adds a turn arrow, distance, street name and lanes over the map. Requires Maps on Cluster. The author documents Apple Maps and Google Maps. Check Yandex support separately.<br>
  [SPRNV4/mgu-apps](https://github.com/SPRNV4/mgu-apps)

- **Cockpit+** · `Releases` · `ID7`<br>
  CarPlay or Android Auto maps, turns and arrival time on KOMBI4. Version 0.10.6 adds graphical menus and QR log transfer to a phone. Uses its own cluster-render, waze-on-cluster and cockpit-fullview. Keep all components from the same source.<br>
  [Hyperionism/idrive7-cockpit-plus](https://github.com/Hyperionism/idrive7-cockpit-plus)

  - **CarPlay Plus for KOMBI4** · `Releases` · `ID7`<br>
    A Cockpit+ 0.10.6 variant with a wider map, adjustable edges and CarPlay zoom. Version 1.1.0 replaces Cards Pro integration with cockpit-cid-vision. Shares the original app ID. Use releases from xyNo1 for this variant.<br>
    [xyNo1/idrive7-CarPlay-plus](https://github.com/xyNo1/idrive7-CarPlay-plus)

- **CarPlay Map Cluster** · `main` · `ID7`<br>
  Crops the map from CarPlay Dashboard and shows it on the instrument cluster. The map position depends on the Dashboard layout.<br>
  [Brusk-eng/carplay-map-cluster](https://github.com/Brusk-eng/carplay-map-cluster)

- **Waze HUD** · `Releases` · `ID7`<br>
  Displays Waze on the cluster and reads the CarPlay image to show a turn arrow and distance on the factory BMW HUD.<br>
  [JustAnotherPU/waze-hud](https://github.com/JustAnotherPU/waze-hud)

- **MGU Yandex Navigation** · `main` · `ID7 (🧪 on-device build)`<br>
  Experimental Yandex Maps on the centre screen without CarPlay. Day and night modes, search and routing require your own Yandex API keys. Version 0.2.2 lacks turn guidance, cluster and HUD output.<br>
  [arenaren999/mgu-yandex-navigation](https://github.com/arenaren999/mgu-yandex-navigation)

- **BMW Navigation HUD** · `Source code` · `ID7`<br>
  CarPlay turns, distance and arrival time on the factory HUD. Amap includes lanes and junction diagrams. Yandex support is unconfirmed. This is a source code copy. The Uiisland source in the guide is unavailable.<br>
  [yongqi3566/bmw-navigation-hud](https://github.com/yongqi3566/bmw-navigation-hud)

- **CarPlay Cards Pro** · `Releases` · `ID7`<br>
  Reads turns, lanes and junctions from CarPlay on the centre screen and draws cards on the cluster. Version 1.5.0 supports two iOS zoom modes for Amap and Baidu. Yandex support is unconfirmed. Requires cluster-render and waze-on-cluster.<br>
  [EMUHUME/BMW-iD7-CarPlay-Cards-Pro](https://github.com/EMUHUME/BMW-iD7-CarPlay-Cards-Pro)

- **KER AA Map** · `main` · `ID7`<br>
  Copies the map to the digital cluster while Android Auto is full-screen. Adjust zoom and placement in KER AA Map Center. Since Center 0.1.5 no separate Toggle is needed. Requires cluster-render. Installation is blocked if waze-on-cluster is present.<br>
  [ker7123/ker_aa_map](https://github.com/ker7123/ker_aa_map)

[Back to contents ↑](#contents)

<a name="cameras"></a>

## 📷 Cameras, speed limits and fuel stations

> SpeedCAM and Yandex Strelka report known limits near cameras. Speed Shift uses limits supplied by the vehicle. The two Speed Limit variants use maps of Georgia and Romania. Check local coverage and follow posted road signs.

- **SpeedCAM** · `Releases` · `ID7`<br>
  GPS alerts using an offline database that includes Russia. Shows camera type, distance and known speed limit on the cluster and HUD. Russian voice prompts. In 0.9.146 alert range varies by hazard and a camera alert can resume without repeating the opening prompt.<br>
  [skalitov-bit/bmwcaminfo](https://github.com/skalitov-bit/bmwcaminfo)

  - **SpeedCAM BETA** · `Releases` · `ID7 (🧪 GPU map rendering)`<br>
    Separate ID7 test channel. Version 0.9.147 adds diagnostics for delays and voice alerts. Add both speedcam-beta and bmwcaminfo. Close standard SpeedCAM before starting the beta.<br>
    [skalitov-bit/speedcam-beta](https://github.com/skalitov-bit/speedcam-beta)

  - **SpeedCAM for iDrive 8** · `Releases` · `ID8 (🧪 GPS, audio and cluster output)`<br>
    In 0.1.9 alert range depends on the camera or hazard. The database installs automatically and works offline. Requires SpeedCAM ID8 Voice and cluster-render 0.10.0+. Enable cluster and HUD output in settings. GPS, audio and display still need in-car confirmation.<br>
    [skalitov-bit/speedcam-id8-beta](https://github.com/skalitov-bit/speedcam-id8-beta)

- **BMW Sugar Apps** · `main` · `ID7 (🧪 Yandex on the G20)`<br>
  GPS camera alerts on the HUD and cluster. Experimental HUD Turn shows the next manoeuvre using directions from BMW or a connected phone. Built-in junction data covers only some roads. Requires cluster-render. DeX Drive brings Samsung DeX to the centre screen. Yandex is untested on the G20.<br>
  [Zakh294/bmw-sugar-apps](https://github.com/Zakh294/bmw-sugar-apps)

  - **SpeedCam with average speed monitoring** · `main` · `ID7`<br>
    Shows average speed and distance remaining in enforcement zones. Install from main. Releases only updates databases. Requires cluster-render. The 94 European and US packages do not include Russia. Running alongside the original may duplicate alerts.<br>
    [RomanZubriychuk/idrive7-speedcam](https://github.com/RomanZubriychuk/idrive7-speedcam)

- **Road Cameras** · `Releases` · `ID7`<br>
  Offline alerts on the factory HUD without an active route. Shows camera distance, the speed limit and average speed since entering a monitored zone. Parallel roads may trigger false alerts.<br>
  [ezl0l/bmw-road-camera-hud](https://github.com/ezl0l/bmw-road-camera-hud)

- **Speed Shift** · `Package` · `ID7`<br>
  Shows the vehicle’s speed limit over BMW or Waze maps. Version 1.5.6 hides the sign when data is missing. Also includes shift lights. Find .mgu and .tgz packages in Releases. The main branch lacks the app source code.<br>
  [AnudeepPamidi1/speed-shift](https://github.com/AnudeepPamidi1/speed-shift)

- **Speed Cameras and GPS Probe** · `main` · `ID7`<br>
  Shows camera distance and speed limit on the HUD. The offline OpenStreetMap database covers St Petersburg and the Leningrad region. GPS Probe checks whether the MGU receives coordinates.<br>
  [sashkosanta-web/bmw-cameras](https://github.com/sashkosanta-web/bmw-cameras)

- **Speed Limit România** · `main` · `ID7 (🧪 Romanian fork on the X3 G01 30e)`<br>
  A Speed Limit fork with an offline map of Romania. Uses GPS to show the current road’s limit on the cluster or HUD. No coverage for Russia.<br>
  [metil31/idrive7-speed-limit-romania](https://github.com/metil31/idrive7-speed-limit-romania)

- **Radar HUD** · `main` · `ID7`<br>
  Mirrors the HUD Speed tile with camera details, speed limit and distance on the BMW HUD. Requires an iPhone with the tile visible in CarPlay Dashboard.<br>
  [leytis/HUD_Radar](https://github.com/leytis/HUD_Radar)

- **Speed Limit, Spotify and M-Copilot** · `main` · `ID7`<br>
  Speed Limit uses GPS and an offline map of Georgia to display the current road’s limit on the HUD or over the cluster map. Also includes Spotify Connect and M-Copilot.<br>
  [hexlay/idrive7-custom-apps](https://github.com/hexlay/idrive7-custom-apps)

- **BimmerVision** · `Releases` · `ID7` · `ID8 (🧪 x86-64 recording, beta)`<br>
  Records four factory Surround View cameras to USB 3.0 or faster storage. ID7 has version 0.2.156. ID8 x86-64 has beta 0.2.146 with recording still unconfirmed. The ARM64 test covers menus and controller input only, without recording.<br>
  [Hexphase/BimmerVision](https://github.com/Hexphase/BimmerVision)

- **Blind Spot** · `main` · `ID7`<br>
  When indicating, temporarily replaces the map with the corresponding side camera. Requires factory Surround View. Both sides were tested on an X5 G05 xDrive45e.<br>
  [SzymonStach19/szs-blindspot](https://github.com/SzymonStach19/szs-blindspot)

- **Side View Dual** · `Releases` · `ID7`<br>
  Displays the left or right camera when indicating. Enable the cluster, centre screen or both independently. Requires factory 360° cameras, mgu-render and cluster-render.<br>
  [zhangwk/idrive7-mgu-sideview-dual](https://github.com/zhangwk/idrive7-mgu-sideview-dual)

- **Fuel MGU** · `main` · `ID7 (🧪 prototype)` · `ID8 (🧪 prototype, listed in manifest)`<br>
  Prototype that uses vehicle coordinates to find the nearest petrol station and display it on the cluster or HUD.<br>
  [arudmin/mgugdebenz](https://github.com/arudmin/mgugdebenz)

[Back to contents ↑](#contents)

<a name="themes"></a>

## 🎨 Instrument cluster themes

> Check your cluster type first. After switching themes, make sure the speed display, factory warnings and navigation guidance remain visible.

- **Bimmer Lab** · `main` · `ID7`<br>
  GT3, M, Sport and Retro themes, separate layouts for each driving mode and HUD widgets.<br>
  [bimmer-lab/apps](https://github.com/bimmer-lab/apps)

  - **M340i Track** · `main` · `ID7`<br>
    A Bimmer Lab variant with a dedicated M340i layout and twin tachometers. Each side panel can show g-force, tyre pressure, temperatures or music.<br>
    [JustG20/g20-sport-plus-cluster](https://github.com/JustG20/g20-sport-plus-cluster)

- **idv7lol** · `Releases` · `ID7 (🧪 new features in Studio 0.2.5)`<br>
  A theme editor and simulator for Windows and macOS. Studio 0.2.5 and in-car app 0.2.37 can show the factory speed limit and tyre pressures when available. These changes were tested locally.<br>
  [ALMSTRA/idv7lol](https://github.com/ALMSTRA/idv7lol)

- **Cluster Centre, Info and Layouts** · `main` · `ID7`<br>
  Custom pages between the dials, readings over the map and full cluster layouts.<br>
  [eroobeeroo/idrive7-cluster-info](https://github.com/eroobeeroo/idrive7-cluster-info)

- **E39 M5** · `main` · `ID7`<br>
  Classic M5 dials and animated needles on the digital cluster.<br>
  [markoni1408/mgu-e39-m5-cluster](https://github.com/markoni1408/mgu-e39-m5-cluster)

- **Artura Cluster** · `main` · `ID7 (🧪 0.5 colour schemes)`<br>
  A McLaren Artura-style theme for fully digital clusters. Pick dials and choose from 37 readings per driving mode. Requires cluster-render. The author tested 0.4.1 on one car and the new 0.5 colour schemes on a computer.<br>
  [supercrossed/artura-cluster](https://github.com/supercrossed/artura-cluster)

- **KER Custom Cluster** · `main` · `ID7 (🧪 0.3.9)`<br>
  Dials change with driving mode. Sport and Sport+ put revs on the main dial and speed on a strip. Sport+ adds shift lights. Requires the Custom cluster app, Custom cluster (ker7123) service and cluster-render.<br>
  [ker7123/ker_cluster](https://github.com/ker7123/ker_cluster)

- **Custom Cluster and Live2D** · `main` · `ID7`<br>
  A Buick Grand National theme and a sports layout that keeps the factory map during navigation. The animated HUD character requires a Live2D model.<br>
  [james10424/idrive7-custom](https://github.com/james10424/idrive7-custom)

- **Custom Logo** · `main` · `ID7 (🧪 installation on MGU)`<br>
  A static logo for DKOMBI4. Adjust size and position in iDrive. Preview build.<br>
  [ovcearsasha-svg/custom-logo](https://github.com/ovcearsasha-svg/custom-logo)

- **Logo Lab** · `Releases` · `ID7`<br>
  Select and position one of 72 cluster logos. Works independently of the SpeedCAM app. Version 0.1.14 requires cluster-render 0.5.7+ and SpeedCAM Cluster Service 0.1.2+.<br>
  [skalitov-bit/logo-lab](https://github.com/skalitov-bit/logo-lab)

- **ARCANA** · `main` · `ID7 (🧪 0.24.0 profiles)`<br>
  Coloured arcs follow the factory needles. Customise gradients, display album art and show shift cues. Requires cluster-render. The author tested 0.23.0 on a BMW 118i F40. The new dial profiles in 0.24.0 were tested only on a computer.<br>
  [alexbxl666/arcana](https://github.com/alexbxl666/arcana)

- **Neskuchno** · `main` · `ID7 (🧪 0.23.1, bench tests)`<br>
  Seven digital cluster layouts for the BMW X5 G05 via cluster-render, including an M-style theme with twin tachometers. Version 0.23.1 has only been bench-tested.<br>
  [sargsyanvlad/neskuchno](https://github.com/sargsyanvlad/neskuchno)

- **Bimmer'D** · `main` · `ID7 (🧪 fixes after 0.1.0)`<br>
  17 full-screen themes with extra readings in Sport and Sport Plus. Repeated theme changes in 0.1.0 caused the cluster to restart on an M340i. The author has tested subsequent fixes only in a simulator.<br>
  [ItsVogue/BimmerD](https://github.com/ItsVogue/BimmerD)

- **EVAHUD** · `Source code` · `ID7`<br>
  Evangelion-inspired cluster and HUD layouts for Sport, Comfort and Eco Pro. Building requires fonts and the SDK.<br>
  [PenguinDukeYDAuto/idrive7-EVAHUD](https://github.com/PenguinDukeYDAuto/idrive7-EVAHUD)

- **F-Series Cluster** · `main` · `ID7 (🧪 bench tests)`<br>
  Orange backlit analogue-style dials inspired by the BMW F10, F15 and F25 on a digital cluster. Bench-tested only.<br>
  [p0nyque/mgu-custom-obd-indicators](https://github.com/p0nyque/mgu-custom-obd-indicators)

- **Bleach Cluster** · `main` · `ID7 (🧪 local build)`<br>
  Two Bleach themes with live vehicle data. Requires cluster-render. The build was checked locally. In-car operation remains unconfirmed.<br>
  [gladiator175/bleach-mgu-gauges](https://github.com/gladiator175/bleach-mgu-gauges)

- **KurdBimmer Themes** · `main` · `ID7`<br>
  18 full-screen themes for iDrive 7. Tested by the author on a G20. The interface is in Sorani Kurdish.<br>
  [FDX100/KB](https://github.com/FDX100/KB)

- **Roiteam Cluster Themes** · `main` · `ID7`<br>
  24 themes that can follow driving modes. Selected layouts offer BMW or phone maps, turn guidance and fixed camera alerts using OpenStreetMap data.<br>
  [onurciner/roi-cluster](https://github.com/onurciner/roi-cluster)

- **Cluster Threeads** · `main` · `ID7 (🧪 two-dial layout)`<br>
  Phone map on two thirds of the cluster with speed, rpm and trip data on the right. The BC button cycles tyre pressure and fuel economy. Turns can appear on the HUD. Requires Maps on Cluster. Tested on a diesel X5 G05. Hybrids and EVs are unsupported.<br>
  [adivro-hub/Cluster-threeads](https://github.com/adivro-hub/Cluster-threeads)

  - **Threeads in Russian** · `main` · `ID7 (🧪 0.22.32 RU)`<br>
    Adjust map size and position. The Classic theme puts the map between round speed and rpm dials. Shares the threeads_cluster identifier and replaces the original. Save your settings first.<br>
    [vlad-baychev/Cluster-Threeads-RU](https://github.com/vlad-baychev/Cluster-Threeads-RU)

- **Zeiger and Blitzer** · `main` · `ID7`<br>
  Zeiger themes for 12.3-inch Live Cockpit Professional. Some show limits recognised by the factory camera. Tested on a G20. Requires cluster-render. Blitzer warns about cameras in Serbia and nearby countries. Russia is outside its stated coverage.<br>
  [vucko-adv/apps](https://github.com/vucko-adv/apps)

[Back to contents ↑](#contents)

<a name="hud"></a>

## 📊 Cluster readings and head-up display

> Authors use **cluster** or **KOMBI** for the instrument panel. Output on the windscreen requires a factory head-up display (HUD).

- **Cluster+ and apps by chyiz** · `Releases` · `ID7` · `ID8 (MGU LocalSend service only)`<br>
  On ID7, Cluster+ adds power, temperature and gear to the factory dials via cluster-render. Picture Frame displays USB photos, Dashcam Sender transfers Drive Recorder clips and LocalSend shares files over Wi-Fi. ID8 supports only the LocalSend background service.<br>
  [chyiz/mgu-apps](https://github.com/chyiz/mgu-apps)

  - **Cluster+ source code** · `Source code` · `ID7`<br>
    Code and developer documentation. Install ready-made releases from chyiz/mgu-apps in MGU Store.<br>
    [chyiz/idrive7-cluster-plus](https://github.com/chyiz/idrive7-cluster-plus)

  - **Picture Frame source code** · `Source code` · `ID7`<br>
    Photos and albums on the centre screen. Install from the main source via Releases. USB works on its own. Phone transfers require MGU LocalSend service 0.2.3+.<br>
    [chyiz/idrive7-picture-frame](https://github.com/chyiz/idrive7-picture-frame)

  - **MGU LocalSend source code** · `Source code` · `ID7` · `ID8 (service only)`<br>
    Share files with phones or computers on the local network. The main source provides an ID7 app and a separate service for ID7 and ID8.<br>
    [chyiz/mgu-localsend](https://github.com/chyiz/mgu-localsend)

  - **Dashcam Sender source code** · `Source code` · `ID7`<br>
    View BMW Drive Recorder clips and convert them to MP4. Phone transfers require the MGU LocalSend service from the same source.<br>
    [chyiz/idrive7-dashcam-sender](https://github.com/chyiz/idrive7-dashcam-sender)

- **Hybrid Cluster** · `Releases` · `ID7`<br>
  Extra readings, turns and distance on the cluster and factory HUD for the G05 xDrive45e and compatible plug-in hybrids. Version 0.3.5 fixes missing album artwork over CarPlay and Bluetooth. Requires cluster-render. The update source is hybrid-cluster.<br>
  [lukyanovmax/hybrid-cluster](https://github.com/lukyanovmax/hybrid-cluster)

- **M Track and Shift Lights** · `main` · `ID7`<br>
  Sports cluster design, shift cues, boost pressure and temperatures.<br>
  [pinguinooo/idrive7-apps](https://github.com/pinguinooo/idrive7-apps)

- **Schnimo** · `main` · `ID7 (full cluster theme)` · `ID8 (centre widget)`<br>
  Choose a race dash or round dials on ID7. ID8 gets a widget in the centre of the cluster. Includes shift lights above the map and boost and temperature readings on the HUD. The cluster requires cluster-render.<br>
  [schnimo/qm-apps](https://github.com/schnimo/qm-apps)

- **Dash and Vitals** · `main` · `ID8 (🧪 Dash and Vitals)`<br>
  Dash puts two dials, a sports tachometer, digital speed or a custom layout between the factory gauges. Vitals shows fluid temperatures, tyre pressures and tyre temperatures. The author has yet to test these widgets in a car.<br>
  [grabandrey/idrive-apps](https://github.com/grabandrey/idrive-apps)

- **Warm-up and Boost** · `main` · `ID8 (🧪 awaiting in-car testing)`<br>
  Cluster widget with rpm, gear, boost and oil temperatures for the engine and gearbox. Two layouts. Requires cluster-render. Awaiting in-car testing.<br>
  [basckak/boost](https://github.com/basckak/boost)

- **Esagono Cluster** · `main` · `ID8 (🧪 widget, per author)`<br>
  A circular tachometer and shift cue in the middle of the cluster. Comfort, Sport and Track colours. Requires cluster-render 0.6.9+. Live rpm needs hmictl from IterioDev Overlays or Comfort.<br>
  [grabandrey/esagono-cluster](https://github.com/grabandrey/esagono-cluster)

  - **Esagono Settings for ID8** · `main` · `ID8 (🧪 graphical mode)`<br>
    Alternative menu if the original Esagono tile fails to open. Replaces only the settings app and requires the Esagono Cluster service. A 2024 M340i owner confirmed 0.1.2 works. The graphical mode has only been simulated.<br>
    [snow1226-code/esagono-id8](https://github.com/snow1226-code/esagono-id8)

- **Gear on Cluster** · `main` · `ID7`<br>
  Displays the current gear from D1 to D8 on the G20 cluster.<br>
  [sergshamiryan/mgu-gear-cluster](https://github.com/sergshamiryan/mgu-gear-cluster)

- **Turn indicators and blind spot alerts** · `Releases` · `ID7`<br>
  Shows indicators, blind spot warnings, gear and remaining range on the HUD.<br>
  [mlurker/bmw-idrive7-apps](https://github.com/mlurker/bmw-idrive7-apps)

- **HUD turn indicators, CarPlay map auto-start and Strobe** · `main` · `ID7`<br>
  HUD indicators and an oil warm-up gauge on the cluster. The author tested map auto-start via Vizualyse Cast and hook111 with Yandex on an X7 G07. Rear-wheel drive temporarily disables AWD on X5 G05 and X6 G06 with VIP 0F2520. Strobe alternates the headlights or fog lights, tested on an X6 G06. For shows on closed sites only. Factory low beams may switch off.<br>
  [asloocod/bmw-mgu-apps-public](https://github.com/asloocod/bmw-mgu-apps-public)

  - **HUD gear and turn indicators** · `main` · `ID7 (🧪 0.1.5)`<br>
    Experimental variant with gear display. Replaces the original app and service. Output is off by default because it may shift the factory speed display. Version 0.1.5 has yet to be tested in a car.<br>
    [airatik007/bmw-idrive7-hud-custom](https://github.com/airatik007/bmw-idrive7-hud-custom)

- **Customizer** · `main` · `ID7`<br>
  A driving mode indicator with adjustable colour, placement, size and driver profiles.<br>
  [glnulled/bmw-apps](https://github.com/glnulled/bmw-apps)

- **GearHUD** · `main` · `ID7`<br>
  Shows the selected gear in D, S and M on the cluster, HUD or both. Custom colours and night brightness.<br>
  [rubenrios/gearhud](https://github.com/rubenrios/gearhud)

- **barin-fuel** · `main` · `ID7`<br>
  Adds average consumption, fuel remaining in litres and oil temperature during warm-up while keeping the factory dials.<br>
  [barinOdUa/bmwcluster](https://github.com/barinOdUa/bmwcluster)

- **Roiteam Cluster Media** · `main` · `ID7`<br>
  Adds artwork and lyrics to the factory cluster. Optional fixed camera alerts require GPS and camera data.<br>
  [onurciner/roi-cluster-assistant](https://github.com/onurciner/roi-cluster-assistant)

- **Ted HUD** · `main` · `ID7 (🧪 0.4.0 layout)`<br>
  Shows tyre pressures, temperatures and trip data on the factory HUD. Shows lyrics when a player sends them as track titles via CarPlay. Requires cluster-render. Tested on an X3 G01 with 0.3.x. The 0.4.0 layout was tested in simulation.<br>
  [chuted/ted-hud](https://github.com/chuted/ted-hud)

[Back to contents ↑](#contents)

<a name="diagnostics"></a>

## 🔧 Diagnostics and telemetry

> Some collections include both read-only tools and tools that change vehicle settings. Save fault codes and check what a tool does before clearing faults.

- **Car Care, Drive Log and Fault Watch** · `main` · `ID7 (🧪 awaiting in-car testing)`<br>
  Car Care tracks service intervals independently of BMW. Drive Log records trips, Fault Watch saves conditions when faults occur and Misfire Watch tracks misfires by cylinder. Also includes Car Lyrics.<br>
  [arefahmad/idrive7-apps](https://github.com/arefahmad/idrive7-apps)

- **Expenses, Lighting and Nearby** · `main` · `ID7` · `ID8`<br>
  Expenses detects refuelling from fuel level changes, logs work and tracks service intervals locally on the MGU. Includes Lighting and Nearby, a GPS search for local points of interest. Requires idrive7-renderd.<br>
  [kazdenleo/mgu-car-expenses](https://github.com/kazdenleo/mgu-car-expenses)

- **Paget96 Garage** · `Releases` · `ID7 (🧪 light shows)` · `ID8 (Datalog, Health, Electric, Lights, Exhaust, 🧪 light shows)`<br>
  Engine data, vehicle health, lighting and exhaust flap controls.<br>
  [Paget96/Paget96-Garage](https://github.com/Paget96/Paget96-Garage)

- **BimmerApps (formerly Woody Apps)** · `main` · `ID7`<br>
  Trip and video recording, vehicle data, fault codes and HUD widgets. Developed on an M3 G80.<br>
  [WoodyCode23/bimmerapps](https://github.com/WoodyCode23/bimmerapps)

- **Engine Care and Hybrid Cost** · `Releases` · `ID7`<br>
  Monitor engine data and plug-in hybrid running costs. Also offers heated steering wheel control, AirPlay and TV. Check powertrain support.<br>
  [aurelmarius/bmw-apps](https://github.com/aurelmarius/bmw-apps)

- **OBD Bridge** · `main` · `ID7`<br>
  Connects BM3 diagnostics via the vehicle hotspot. Select OBD Bridge within the collection.<br>
  [Noahbg/mgu-apps](https://github.com/Noahbg/mgu-apps)

- **Sideways** · `main` · `ID7` · `ID8`<br>
  Track drifting telemetry. Scores linked drifts and displays the result on the centre screen. MGU Store builds the app on the head unit. Requires mgu-render.<br>
  [tensai011/sideways-mgu](https://github.com/tensai011/sideways-mgu)

  - **Sideways source code** · `Source code` · `ID7` · `ID8`<br>
    A copy of the Sideways source. For MGU Store installation, use tensai011/sideways-mgu above.<br>
    [jaimeen77-cmyk/sideways](https://github.com/jaimeen77-cmyk/sideways)

- **DPF/OPF Monitor** · `main` · `ID7 (🧪 regeneration request)` · `ID8 (🧪 emulator)`<br>
  Filter loading, exhaust temperature and regeneration history. Diesel monitoring was tested on an X5 G05 25d with ID7. Some petrol engines support a read-only OPF preview. The diesel regeneration request has only been simulated.<br>
  [sas46/idrive7_dpf_app](https://github.com/sas46/idrive7_dpf_app)

- **VMGauge** · `main` · `ID7`<br>
  Displays boost, temperatures, oil pressure and other engine and transmission data on the centre screen. Available readings depend on the vehicle’s control units.<br>
  [daniloz095/vmgauge](https://github.com/daniloz095/vmgauge)

- **MGU SimpleDashboard** · `USB` · `ID7 (🧪 0.8.1, offline tests)`<br>
  Choose six of 41 readings on the centre screen. Gear, transmission mode and battery voltage stay visible on the right. Choose the USB archive for your language.<br>
  [miroslavs-ops/MGU-SimpleDashboard](https://github.com/miroslavs-ops/MGU-SimpleDashboard)

- **Main Data** · `main` · `ID7`<br>
  Fuel level, engine and automatic transmission temperatures on one screen. Compares VINs from two control units when both respond. Russian interface.<br>
  [leks1107/main-data-mgu](https://github.com/leks1107/main-data-mgu)

- **Cockpit** · `main` · `ID7`<br>
  Engine readings, acceleration timing, trip logs, seat and lighting settings. The author tested it on a G26 M440i xDrive.<br>
  [snorkmitzumi/idrive-apps](https://github.com/snorkmitzumi/idrive-apps)

- **Terrain Monitor · xDrive Offroad Pro** · `Releases` · `ID7`<br>
  Displays roll, pitch, wheel slip and AWD data. Russian interface available. Readings and cameras depend on equipment.<br>
  [usbkrapal/xdrive-offroad-pro](https://github.com/usbkrapal/xdrive-offroad-pro)

- **Track Day Mode** · `main` · `ID7`<br>
  A single track display for tyre pressures and temperatures, oil and transmission data and boost. Designed around the B58-powered M240i G42.<br>
  [juaneteavilan-spec/track-day-mode](https://github.com/juaneteavilan-spec/track-day-mode)

- **M Power** · `main` · `ID7 (🧪 simulator)` · `ID8 (🧪 1.6.2 and 1.6.3)`<br>
  Power, torque, boost, gear and g-force on the centre screen, plus a trip computer and timer. The author tested 1.6.1 on a manual M3 G80 with ID8.<br>
  [KKJatt/M-Power](https://github.com/KKJatt/M-Power)

- **Panel M2 and M Race Chrono** · `main` · `ID8 (🧪 Panel M2 only)`<br>
  Panel M2 shows temperatures and boost on an S58-powered M2 G87. M Race Chrono times laps using GPS. Spanish interface. The author tried lap timing on a G87 and Panel M2 in an emulator.<br>
  [najarro/idrive8-apps](https://github.com/najarro/idrive8-apps)

- **Distance and fuel economy** · `main` · `ID7`<br>
  Calculates distance from speed and time. Displays trip statistics and fuel consumption. Russian language available.<br>
  [kruglofed/kf-bmw-apps](https://github.com/kruglofed/kf-bmw-apps)

- **True Time, ECU Live Data and xDrive Live Data** · `main` · `ID7 (🧪 petrol DME, regeneration request)`<br>
  Slope-adjusted acceleration and braking measurements, engine data logging to CSV and torque by axle. Includes DPF monitoring for diesels. Tested on a 520d xDrive Touring G31 LCI. Choose Tags to follow tagged versions only.<br>
  [giuseppesalatino-boop/mgu-apps](https://github.com/giuseppesalatino-boop/mgu-apps)

  - **True Time, ECU Live Data and DPF Monitoring for ID8** · `main` · `ID8 (🧪 emulator)`<br>
    Separate widescreen builds of three apps. Requires mgu-render. This source excludes xDrive Live Data. The builds have yet to be tested on ID8 hardware.<br>
    [giuseppesalatino-boop/mgu-apps-id8](https://github.com/giuseppesalatino-boop/mgu-apps-id8)

- **KER Log** · `main` · `ID7`<br>
  Logs vehicle signals to a FAT32 USB drive and displays adaptive cruise speed and following distance settings. Developed for the X4 G02. Install both the KER Log (drive log + USB) background service and the KER Log app.<br>
  [ker7123/ker_tools](https://github.com/ker7123/ker_tools)

- **M Suits and Center Gear Overlay** · `main` · `ID7` · `ID8 (🧪 M Suits only)`<br>
  M Suits displays engine readings, plots five-minute graphs, exports CSV data, times acceleration and reads faults. Center Gear Overlay displays gear over the factory dials and requires cluster-render.<br>
  [openringlabs/m-apps](https://github.com/openringlabs/m-apps)

[Back to contents ↑](#contents)

<a name="media"></a>

## 🎬 Music, video and browsers

> Some apps need an internet connection on the head unit or your own media server. Watch videos only when parked.

- **Encore** · `main` · `ID7 (🧪 0.1.0, simulator)` · `ID8 (🧪 0.1.0, simulator)`<br>
  Album artwork and synchronised lyrics on the centre screen. Lyrics come from LRCLIB and covers from iTunes or Deezer. Requires internet on the MGU and a renderer. Separate packages for each generation. Version 0.1.0 was tested in simulation.<br>
  [ItzGies/Encore](https://github.com/ItzGies/Encore)

- **RideTube** · `Releases` · `ID7`<br>
  YouTube on the centre screen with Russian menus, subscriptions, playlists and subtitles. Version 0.7.5 recovers after network changes and improves audio sync. Requires MGU internet access, player service 0.5.16 and jap-node22.<br>
  [JustAnotherPU/ridetube](https://github.com/JustAnotherPU/ridetube)

  - **RideTube by andrug05** · `Releases` · `ID7`<br>
    Version 0.7.2 includes separate player connection settings and service 0.6.7. Replaces the original RideTube app and service. Use a single update source.<br>
    [andrug05/tubevpn](https://github.com/andrug05/tubevpn)

- **RUTUBE** · `Releases` · `ID7 (🧪 playback with service 0.2.1)`<br>
  Search and watch public videos and live streams without signing in. Includes history and iDrive controller support. In-car playback is unconfirmed.<br>
  [rainset/rutube-mgu](https://github.com/rainset/rutube-mgu)

- **Twitch** · `main` · `ID7`<br>
  Live streams in full screen or alongside chat. Includes categories, favourite channels and Russian menus. Watch only when parked.<br>
  [nnddd3-web/idrive7-twitch](https://github.com/nnddd3-web/idrive7-twitch)

- **TIDAL** · `Releases` · `ID7`<br>
  TIDAL music, videos, favourites and playlists. Album art and track progress appear on the cluster.<br>
  [cosminmocan/idrive7-tidal](https://github.com/cosminmocan/idrive7-tidal)

- **Offline Music** · `main` · `ID7 (🧪 0.3.1)`<br>
  Copies MP3, M4A, FLAC and PCM WAV from USB to internal storage. Version 0.3.1 skips faulty files and supports up to 3,000 tracks. The author confirmed MP3 playback on an MGU with an earlier version.<br>
  [lamer80/mgu-id7-local-music](https://github.com/lamer80/mgu-id7-local-music)

- **PllanaCast** · `Releases` · `ID7 (🧪 0.4.7 changes)`<br>
  An experimental AirPlay receiver for iDrive 7.<br>
  [pllanaio/bmw-airplay](https://github.com/pllanaio/bmw-airplay)

- **MGU Browser** · `Releases` · `ID7`<br>
  A web browser operated with the iDrive controller. Its engine is also required by Lampa.<br>
  [pllanaio/mgu-browser](https://github.com/pllanaio/mgu-browser)

- **Lampa** · `Releases` · `ID7 (🧪 speaker audio)`<br>
  A film and TV client with controller and touch support. Requires the engine from pllanaio/mgu-browser.<br>
  [usbkrapal/mgu-lampa](https://github.com/usbkrapal/mgu-lampa)

- **MGU Media Client for Jellyfin** · `main` · `ID7 (🧪 AirPlay)`<br>
  Play videos from your own Jellyfin server. When parked you can select the cluster or HUD for video output.<br>
  [leschi/mgu-media-client](https://github.com/leschi/mgu-media-client)

- **CarTV** · `Releases` · `ID7 (🧪 experimental build)`<br>
  Plays your own M3U playlists, HLS streams and Jellyfin videos on the centre screen. Transfer MP4 and MOV files from a phone via Wi-Fi. No channels are bundled. Experimental project.<br>
  [adivro-hub/cartv](https://github.com/adivro-hub/cartv)

- **Moonride** · `Releases` · `ID7`<br>
  Streams games and the desktop from a PC to the BMW screen. See the author’s guide for required components.<br>
  [JustAnotherPU/moonride](https://github.com/JustAnotherPU/moonride)

- **Cast to Cluster** · `Releases` · `ID7 (🧪 bench tests)`<br>
  Casts to the centre screen, cluster or HUD. With hook111 it shows a second CarPlay screen with a map. Adjust zoom and centring and add turn and travel time cards. Guidance and automatic day and night switching depend on the navigation app and CarPlay version.<br>
  [Vizualyse/idrive-apps](https://github.com/Vizualyse/idrive-apps)

- **Drive-In for Plex** · `main` · `ID7 (🧪 emulator)`<br>
  Browse your own Plex library on the centre screen, search and resume playback. The author tested it in an emulator.<br>
  [clucraft/plex-idrive](https://github.com/clucraft/plex-idrive)

[Back to contents ↑](#contents)

<a name="network"></a>

## 🖥️ MGU system and widgets

> Home screen utilities and tools for checking head unit status.

- **CarPlay WAN Monitor** · `main` · `ID7`<br>
  Shows CarPlay connectivity, network interfaces and data usage. Leaves network settings unchanged.<br>
  [Resul9704/MGU-CarPlay-WAN-Monitor](https://github.com/Resul9704/MGU-CarPlay-WAN-Monitor)

- **iDrive Monitor** · `Releases` · `ID7`<br>
  Monitors MGU CPU and memory in the background and warns when resources run low. Also includes Node.js 22 for Moonride and RideWatch. A Russian version of the monitor is in the shakhid collection.<br>
  [JustAnotherPU/mgu-apps](https://github.com/JustAnotherPU/mgu-apps)

- **System Monitor** · `main` · `ID7`<br>
  Head unit CPU and RAM usage.<br>
  [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor)

- **MGU Storage Monitor** · `USB` · `ID7`<br>
  Shows free, used and reserved storage on the MGU. Read-only. The author recommends the USB archive from Releases.<br>
  [BMWEnthusiastUK/mgu-storage-monitor](https://github.com/BMWEnthusiastUK/mgu-storage-monitor)

- **MGU Widget App** · `Releases` · `ID7`<br>
  Launch installed apps from iDrive home screen widgets. Assign an app to each widget. A test build ran on a G01. Firmware restrictions apply.<br>
  [dorindumitras/mgu-widget-app](https://github.com/dorindumitras/mgu-widget-app)

- **AA DPI** · `main` · `ID7`<br>
  Makes Android Auto controls smaller on the centre screen by reporting 80% of the factory display density to the phone. Restart the head unit after installing or removing it.<br>
  [adammann93/mgu-aa-dpi](https://github.com/adammann93/mgu-aa-dpi)

[Back to contents ↑](#contents)

<a name="comfort"></a>

## 💡 Comfort, sound and smart home

- **Ambient Drive** · `main` · `ID7`<br>
  Changes ambient lighting when switching driving modes or moving the selector to M/S.<br>
  [dorindumitras/ambient-drive](https://github.com/dorindumitras/ambient-drive)

- **KER Ambient** · `main` · `ID7`<br>
  Nine lighting zones and three whole-interior profiles. A Korean-language app for X4 G02 with a 1920 × 720 screen. Requires touch input.<br>
  [ker7123/ker_ambient](https://github.com/ker7123/ker_ambient)

- **Teplo** · `main` · `ID7 (🧪 0.2.1, bench tests)`<br>
  Activates steering wheel and front seat heating on cold starts based on outdoor temperature. Set each seat separately. Automation is off by default. Version 0.2.1 has only been bench-tested.<br>
  [sargsyanvlad/teplo](https://github.com/sargsyanvlad/teplo)

- **EQ Config** · `Releases` · `ID7`<br>
  Adjust the sound stage for Stereo and Harman Kardon. Harman Kardon also gets EQ profiles and surround sound. The author has only tested Harman Kardon.<br>
  [timokhin/id7-eq-config](https://github.com/timokhin/id7-eq-config)

- **Home Assistant** · `main` · `ID7`<br>
  Control smart home lighting from iDrive.<br>
  [markoni1408/mgu-homeassistant](https://github.com/markoni1408/mgu-homeassistant)

- **RideWatch** · `Releases` · `ID7`<br>
  View home cameras on the centre screen. Supports UniFi Protect and RTSP. Requires a server on your home network.<br>
  [JustAnotherPU/ridewatch](https://github.com/JustAnotherPU/ridewatch)

- **BMW Weather** · `main` · `ID7 (🧪 GPS)`<br>
  Open-Meteo forecast and a home screen widget. Romanian interface.<br>
  [flash8523/bmw-weather-mgu](https://github.com/flash8523/bmw-weather-mgu)

- **Engine Sound** · `main` · `ID7`<br>
  Plays a synthesised engine sound through the cabin speakers based on rpm, engine load and gear. Developed for the G20 320d.<br>
  [loenne007/idrive-enginesound](https://github.com/loenne007/idrive-enginesound)

- **BMW Weather Bridge** · `main` · `ID7 (🧪 factory widget)`<br>
  Experimental integration with the factory weather widget. Downloads forecasts, updates local data and displays diagnostics. Display in the factory interface remains unconfirmed on a car.<br>
  [andrug05/bmwweather](https://github.com/andrug05/bmwweather)

[Back to contents ↑](#contents)

<a name="games"></a>

## 🎮 Games

> Play only when parked. Check whether each game supports the iDrive controller or requires a touchscreen.

- **PS Remote Play** · `USB` · `ID7`<br>
  Streams PS4 and PS5 games to the centre screen over a local network or PSN. Set up from a phone via QR code. Tested on a G30 with iDrive 7. Choose the separate PS Remote Play USB archive in Releases.<br>
  [sashkafff-ai/bmw-g30-idrive7-apps](https://github.com/sashkafff-ai/bmw-g30-idrive7-apps)

- **BMW Games** · `Releases` · `ID7`<br>
  Racing, solitaire, blackjack, snake and other games operated via iDrive.<br>
  [aurelmarius/bmw-games](https://github.com/aurelmarius/bmw-games)

- **M Arcade** · `main` · `ID7`<br>
  Six classic games including 2048, Minesweeper and Snake, with a high score table.<br>
  [iAbadia/idrive-games](https://github.com/iAbadia/idrive-games)

- **Backgammon and Tetris** · `main` · `ID7 (🧪 launch on BMW hardware)`<br>
  Two offline games for iDrive 7. Documentation in Russian.<br>
  [mistergahan/mgu-backgammon](https://github.com/mistergahan/mgu-backgammon)

- **Parked Games** · `main` · `ID7`<br>
  Eight mini-games with iDrive controller and touch support.<br>
  [MaxxxFoka/IDRIVE7GAMES](https://github.com/MaxxxFoka/IDRIVE7GAMES)

- **Flappy Bird and Chrome Dino** · `main` · `ID7` · `ID8 (🧪 simulator)`<br>
  Two separately installed arcade games with touch and controller support. Chrome Dino offers four difficulty levels, personal records and an online leaderboard.<br>
  [arudmin/mguapps](https://github.com/arudmin/mguapps)

[Back to contents ↑](#contents)

<!-- /projects -->

## Contribute to the catalog

[Suggest an app](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add-en.yml) or [share an in-car test](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update-en.yml). The vehicle model, software version, equipment and app version help others compare results. Hide your VIN, licence plates, addresses and credentials in images and logs.

[Contribution and export guide](CONTRIBUTING.en.md) · [Change history](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/commits/main/README.en.md) · [Back to contents ↑](#contents)

BMW owners maintain this independent catalog. Check each author's repository for terms of use and installation instructions.
