# Index des composants — ElegantFin Cinema Edition v1.5.21

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.21.css` — 8271 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 434–464, 495–532, 766, 879, 1555–1575, 2184–2217, 2244–2248, 2494–2512, 2548, 7020, 7056–7066, 7214, 7294–7313, 7391–7417, 7456–7463, 7633 |
| `cardScalable` | 31 | 15 | 434, 464, 520–532, 829–869, 895–939, 2512, 3593, 3719, 3796, 6053, 7034–7066, 7142, 7294, 7425–7463, 8060 |
| `cardImageContainer` | 21 | 13 | 445, 515, 847, 875–904, 939, 997–1021, 6210–6214, 6294, 7026, 7142, 7184, 7294–7313, 7447 |
| `material-icons` | 17 | 13 | 371–390, 1775, 1873, 1926, 3550, 3724, 3796–3802, 3916, 4068, 4635, 5195, 5229–5237, 5863 |
| `itemDetailPage` | 23 | 12 | 1618, 1699, 1784, 1811, 2040–2080, 2115–2130, 2166–2170, 2265, 2561, 4769, 5066, 7874–7931 |
| `js` | 13 | 12 | 308, 338, 1685–1699, 1784, 2336, 2910, 3354, 3698, 5863, 6895, 7233, 7473 |
| `skinHeader` | 20 | 11 | 274, 1699, 4048–4064, 4442, 4488–4515, 6061–6065, 6550–6558, 6628–6660, 7126, 7265, 7991 |
| `emby-button` | 14 | 10 | 642–691, 3188, 3322–3329, 3744, 3777, 3883, 3941, 4661, 5371, 5424 |
| `nameContainer` | 29 | 8 | 703, 2272–2295, 2336, 2384–2431, 2468, 2499–2503, 5619–5672, 7874–7931 |
| `detailLogo` | 20 | 8 | 703, 2069–2080, 2115–2130, 2157–2170, 2265–2295, 2336, 2384–2431, 2499 |
| `subtitle` | 19 | 8 | 2040–2050, 2166–2170, 2277, 2336, 2440–2450, 2561, 5680–5713, 7874–7931 |
| `cardBox` | 13 | 8 | 434–464, 495–521, 766, 917–921, 1026, 7020, 7294, 7698 |
| `backdropCard` | 12 | 8 | 984–990, 1122, 2040–2050, 2196, 2265, 2503–2512, 2539, 2843 |
| `parentName` | 25 | 7 | 703, 2277–2295, 2336, 2384–2431, 5625–5672, 5745, 7874–7931 |
| `card-hoverable` | 22 | 7 | 532, 895–990, 6214, 7044, 7184–7223, 7294, 7698 |
| `loginPage` | 20 | 7 | 3876–3883, 6065–6099, 6136–6155, 6189–6214, 7073, 7122, 7436–7463 |
| `listItem` | 19 | 7 | 292, 659, 2516, 4555–4581, 4612–4652, 4697, 7675–7692 |
| `detailPageWrapperContainer` | 17 | 7 | 703, 1586–1596, 2080, 2253–2295, 2336, 2384–2431, 2499 |
| `navMenuOption` | 12 | 7 | 659, 751–761, 4117, 4622, 4652, 4751–4756, 7336–7347 |
| `paper-icon-button-light` | 12 | 7 | 604–659, 1699, 1775, 1873, 3490–3510, 5371, 5508 |
| `nowPlayingBar` | 7 | 7 | 308, 3112, 6346, 7089, 7178, 7251, 7638 |
| `emby-tab-button` | 11 | 6 | 659, 713–722, 1108, 6711–6722, 6780–6797, 8003 |
| `sectionTabs` | 11 | 6 | 1108, 1842, 4515, 6530–6535, 6728–6729, 6780–6802 |
| `headerTop` | 8 | 6 | 2170, 4442, 4488, 6525, 6620–6637, 6671–6675 |
| `person` | 8 | 6 | 2040–2065, 2265, 2503, 2548–2557, 4012, 7869 |
| `mainDrawer` | 7 | 6 | 3077, 4082, 4488, 7073–7089, 7323, 7362 |
| `sectionTitle` | 7 | 6 | 1779, 1852–1859, 4335, 5143, 5173, 6131 |
| `btnPlay` | 18 | 5 | 541–565, 604–659, 3806–3855, 3893–3916, 5371 |
| `osdHeader` | 14 | 5 | 1748–1766, 6502–6558, 6628–6660, 7126, 7638 |
| `cardOverlayContainer` | 12 | 5 | 958–990, 1030–1052, 1140, 7638, 7675 |
| `button-link` | 10 | 5 | 659–691, 3063–3072, 3132–3142, 3188, 7837 |
| `verticalSection` | 10 | 5 | 1779, 2735–2740, 5066, 7135, 7473 |
| `cardImageIcon` | 8 | 5 | 426–430, 2503–2512, 2575, 3577, 6294 |
| `semiTransparent` | 7 | 5 | 1681, 4048–4064, 6061, 6518–6539, 6575 |
| `portraitCard` | 6 | 5 | 1122, 1206, 1964–1969, 2244, 2843 |
| `raised` | 6 | 5 | 659, 732–743, 3744, 3777, 8233 |
| `appfooter` | 5 | 5 | 308, 2786, 6685, 7167, 7638 |
| `scss` | 5 | 5 | 274, 794, 1052, 3599, 4123 |
| `skinHeader-withBackground` | 5 | 5 | 1681, 4048, 6061, 6502, 6539 |
| `detailImageContainer` | 20 | 4 | 2040–2065, 2184–2265, 2490–2512, 2539–2557 |
| `detailButton` | 14 | 4 | 604–659, 3787–3855, 3916, 5371 |
| `itemName` | 11 | 4 | 703, 2336, 5625–5672, 5763–5780 |
| `backdropImage` | 10 | 4 | 2635–2663, 2690–2694, 7013, 7142–7150 |
| `emby-scroller` | 10 | 4 | 1784, 1822–1828, 7366–7417, 7617–7633 |
| `upNextContainer` | 10 | 4 | 5254–5272, 5298–5324, 7073–7089, 7115 |
| `sectionTitleTextButton` | 9 | 4 | 456, 5126–5134, 5183–5195, 5229–5237 |
| `skip-button` | 9 | 4 | 659, 3856, 5347–5381, 5408–5426 |
| `button-submit` | 8 | 4 | 3876–3883, 3971, 6189–6203, 7760–7775 |
| `cardText-first` | 8 | 4 | 944, 3556–3582, 6275, 7936–7955 |
| `detailRibbon` | 8 | 4 | 1643–1667, 1879, 1964–1976, 7869 |
| `visualCardBox` | 7 | 4 | 434, 856–869, 895–900, 1026 |
| `cardText-secondary` | 6 | 4 | 292, 944, 3582–3586, 7206–7214 |
| `skinHeader-blurred` | 6 | 4 | 6061, 6518–6525, 7265, 7638–7657 |
| `squareCard` | 6 | 4 | 879, 2503, 2539–2557, 6160–6164 |
| `cardText` | 5 | 4 | 944–954, 3582, 7452, 7936 |
| `emby-scroller-container` | 5 | 4 | 1779–1784, 1822, 2723, 7135 |
| `itemsContainer` | 4 | 4 | 766, 1811, 1846, 5066 |
| `tsx` | 4 | 4 | 1122, 1699, 4442, 4519 |
| `itemSelectionPanel` | 9 | 3 | 908–912, 3522, 3550–3593 |
| `emby-checkbox` | 8 | 3 | 3527, 3564–3568, 3617–3652 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3564–3568, 3598–3617, 3647 |
| `pageTitle` | 8 | 3 | 1723–1766, 6550, 6660 |
| `sliderContainer` | 8 | 3 | 2910, 2938–2976, 3013–3020 |
| `backgroundContainer` | 7 | 3 | 2134, 2627, 2668–2686 |
| `headerButton` | 7 | 3 | 579–659, 5371, 6653 |
| `homePage` | 7 | 3 | 4442, 4488–4515, 6819 |
| `playedIndicator` | 7 | 3 | 794–808, 3680, 7294–7318 |
| `detailSectionContent` | 6 | 3 | 3354, 4851–4861, 4940–4950 |
| `listItemBodyText` | 6 | 3 | 4576–4595, 4635, 7692 |
| `mediaInfoItem` | 6 | 3 | 1883–1926, 4644, 7233 |
| `scrollX` | 6 | 3 | 416, 1784, 1822–1842 |
| `actionSheetContent` | 5 | 3 | 4689–4693, 7073–7089, 7115 |
| `actionSheetMenuItem` | 5 | 3 | 4555–4566, 4612, 7107 |
| `detailPagePrimaryContent` | 5 | 3 | 1656–1672, 2455, 7277 |
| `dialog` | 5 | 3 | 3406–3416, 7073–7089, 7115 |
| `dialog-fullscreen` | 5 | 3 | 3416, 7073–7089, 7115 |
| `editorsChoiceHeroMode` | 5 | 3 | 6895, 8060–8079, 8108 |
| `emby-tab-button-active` | 5 | 3 | 1108, 3952, 6788–6802 |
| `noHomeButtonHeader` | 5 | 3 | 1699, 6550, 6711–6722 |
| `overflowBackdropCard` | 5 | 3 | 984–990, 3560, 6270–6275 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4576–4581, 6383–6389, 6999 |
| `secondary` | 5 | 3 | 292, 4585–4595, 4635 |
| `album` | 4 | 3 | 2265, 2508–2512, 2548 |
| `cardPadder` | 4 | 3 | 430, 1026, 3573–3577 |
| `emby-scrollbuttons` | 4 | 3 | 1864–1869, 7473, 8037 |
| `folder` | 4 | 3 | 1964–1969, 3698, 3760 |
| `formDialogFooter` | 4 | 3 | 3474, 3978, 7709–7733 |
| `infoWrapper` | 4 | 3 | 2223–2228, 2455, 2483 |
| `listItemIcon` | 4 | 3 | 4008–4012, 4697, 4760 |
| `listItemImage` | 4 | 3 | 2820–2825, 4549, 7692 |
| `musicParentName` | 4 | 3 | 2040, 2561, 5745–5754 |
| `programGuideSection` | 4 | 3 | 2516–2531, 4950, 4977 |
| `toast` | 4 | 3 | 5247, 7073–7089, 7115 |
| `cardFooter` | 3 | 3 | 3593, 7184, 7223 |
| `check` | 3 | 3 | 3550, 3796, 4697 |
| `collectionItems` | 3 | 3 | 1811, 4950, 4986 |
| `defaultCardBackground` | 3 | 3 | 3719, 6290, 6389 |
| `endsAt` | 3 | 3 | 1904, 4644, 7233 |
| `formDialogFooterItem` | 3 | 3 | 3474, 3755, 3893 |
| `formDialogHeader` | 3 | 3 | 3978, 7638, 7709 |
| `iconOsd` | 3 | 3 | 6039, 7638, 7709 |
| `live_tv` | 3 | 3 | 2040, 2548, 4012 |
| `mediaInfoOfficialRating` | 3 | 3 | 1904, 4644, 7233 |
| `myPreferencesMenuPage` | 3 | 3 | 399, 4760, 5074 |
| `playerStats` | 3 | 3 | 6039, 7709, 7745 |
| `readOnlyContent` | 3 | 3 | 4020, 6149, 6835 |
| `sectionTitle-cards` | 3 | 3 | 1779, 5143, 5225 |
| `sectionTitleContainer` | 3 | 3 | 1811, 1869, 4986 |
| `splide` | 3 | 3 | 6895, 8011, 8060 |
| `x` | 3 | 3 | 4123, 5728, 7233 |
| `itemExternalLinks` | 13 | 2 | 3125–3203, 3354 |
| `checkboxOutline` | 12 | 2 | 3527–3568, 3599–3652 |
| `mdl-slider` | 11 | 2 | 2906, 2961–3036 |
| `itemBackdrop` | 9 | 2 | 2006–2065, 2253 |
| `cardOverlayButton-br` | 8 | 2 | 1038, 1067–1133 |
| `detail-clamp-text` | 7 | 2 | 3290–3316, 3342–3346 |
| `divUsers` | 7 | 2 | 6160–6164, 7436–7463 |
| `countIndicator` | 6 | 2 | 785–815, 7709–7733 |
| `detailPagePrimaryContainer` | 6 | 2 | 1630–1672, 2455 |
| `detailsGroupItem` | 6 | 2 | 4813, 4884–4921 |
| `headerLeft` | 6 | 2 | 1729–1766, 6930 |
| `itemDetailsGroup` | 6 | 2 | 4868–4905, 4945–4950 |
| `selectionCommandsPanel` | 6 | 2 | 3484–3518, 7638 |
| `trackSelections` | 6 | 2 | 4782–4813, 4945–4950 |
| `withBackdrop` | 6 | 2 | 2627, 2668–2686 |
| `detailSection` | 5 | 2 | 4769–4778, 4930–4950 |
| `emby-textarea` | 5 | 2 | 5513–5532, 5560–5578 |
| `fullSyncIndicator` | 5 | 2 | 785–808, 7709–7733 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3085, 7336–7353 |
| `manualLoginForm` | 5 | 2 | 6131–6175, 6220 |
| `overview-expand` | 5 | 2 | 3322–3346, 4851 |
| `videoIndicator` | 5 | 2 | 3687–3715, 7709 |
| `visualLoginForm` | 5 | 2 | 6131–6175, 6220 |
| `withSectionTabs` | 5 | 2 | 2677–2694, 6525 |
| `alphaPickerButton` | 4 | 2 | 659, 5001–5013 |
| `editorsChoiceHeight-500` | 4 | 2 | 8060–8079, 8108 |
| `emby-input` | 4 | 2 | 5522–5532, 5560–5578 |
| `guideProgramName` | 4 | 2 | 5804–5815, 5858–5863 |
| `mediaSourceIndicator` | 4 | 2 | 785–808, 7709 |
| `play_arrow` | 4 | 2 | 3724–3740, 3916 |
| `programCell` | 4 | 2 | 5795, 5854–5863 |
| `sectionTitleContainer-cards` | 4 | 2 | 5138–5168, 5225 |
| `cardOverlayButton` | 3 | 2 | 1052, 1095–1100 |
| `cardOverlayButtonIcon` | 3 | 2 | 1038–1050, 1133 |
| `castCollapsible` | 3 | 2 | 847, 3568–3577 |
| `detailPageSecondaryContainer` | 3 | 2 | 1651–1676, 1801 |
| `emby-scrollbuttons-button` | 3 | 2 | 1873, 8044–8051 |
| `guestCastContent` | 3 | 2 | 847, 3568–3577 |
| `guide-channelHeaderCell` | 3 | 2 | 659, 5829–5845 |
| `guide-date-tab-button` | 3 | 2 | 659, 3952–3960 |
| `headerUserButton` | 3 | 2 | 579–592, 5078 |
| `noHeaderRight` | 3 | 2 | 1699, 6061–6065 |
| `overview` | 3 | 2 | 3342–3346, 4861 |
| `backdropImageFadeIn` | 2 | 2 | 2770, 7749 |
| `book` | 2 | 2 | 2040, 2548 |
| `btnDeleteImage` | 2 | 2 | 3744, 3966 |
| `cardContent` | 2 | 2 | 847, 879 |
| `cardOverlayButton-hover` | 2 | 2 | 939, 1067 |
| `chevron_right` | 2 | 2 | 5195, 5237 |
| `collapseContent` | 2 | 2 | 3479, 3976 |
| `collectionItemsContainer` | 2 | 2 | 1811, 4990 |
| `content-primary` | 2 | 2 | 5060, 5109 |
| `editorsChoiceContainer` | 2 | 2 | 6895, 7962 |
| `editorsChoiceItemBanner` | 2 | 2 | 6895, 7657 |
| `editorsChoiceItemLogo` | 2 | 2 | 7980, 8079 |
| `editorsChoiceItemOverview` | 2 | 2 | 7962, 8055 |
| `f5f5f5` | 2 | 2 | 5347, 5386 |
| `formDialogFooter-clear` | 2 | 2 | 3474, 3978 |
| `guide-programNameCaret` | 2 | 2 | 292, 5811 |
| `headroom` | 2 | 2 | 6513, 6550 |
| `indicator` | 2 | 2 | 815, 3675 |
| `jellyseerr-card` | 2 | 2 | 7425, 7936 |
| `mc-row` | 2 | 2 | 445, 7549 |
| `navMenuOption-selected` | 2 | 2 | 4765, 7347 |
| `nowPlayingInfoContainer` | 2 | 2 | 3116, 6320 |
| `org` | 2 | 2 | 3152, 3182 |
| `page` | 2 | 2 | 2710, 7135 |
| `paperList` | 2 | 2 | 856, 3989 |
| `playlist` | 2 | 2 | 4571, 6298 |
| `programSecondaryTitle` | 2 | 2 | 292, 5863 |
| `queue` | 2 | 2 | 2040, 2548 |
| `reactRoot` | 2 | 2 | 4442, 6936 |
| `recordingFields` | 2 | 2 | 4805, 4945 |
| `runtime` | 2 | 2 | 6232, 6260 |
| `sidebarHeader` | 2 | 2 | 4104, 7353 |
| `tagline` | 2 | 2 | 2618, 4861 |
| `upNextDialog-title` | 2 | 2 | 5277, 5311 |
| `vertical-list` | 2 | 2 | 1846, 7864 |
| `vertical-wrap` | 2 | 2 | 781, 1811 |
| `videoOsdBottom` | 2 | 2 | 3108, 6493 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3108, 6493 |
| `userPreferencesPage` | 12 | 1 | 7760–7844 |
| `xfusionEpisodes` | 10 | 1 | 8208–8261 |
| `checkboxContainer` | 7 | 1 | 3556–3593 |
| `itemProgressBar` | 6 | 1 | 2820–2854 |
| `streaming-lookup-container` | 6 | 1 | 3210–3255 |
| `trackSelectionFieldContainer` | 6 | 1 | 4824–4847 |
| `xfSeason` | 6 | 1 | 8208–8233 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8011–8051 |
| `emby-select-withcolor` | 5 | 1 | 5522–5586 |
| `innerCardFooter` | 5 | 1 | 3369–3398 |
| `chapterCardImageContainer` | 4 | 1 | 3369–3398 |
| `endTimeText` | 4 | 1 | 6232–6260 |
| `overview-controls` | 4 | 1 | 3342–3354 |
| `startTimeText` | 4 | 1 | 6232–6254 |
| `xfEp` | 4 | 1 | 8242–8261 |
| `backgroundProgress` | 3 | 1 | 2831–2843 |
| `button-flat` | 3 | 1 | 3089–3099 |
| `cardIndicators` | 3 | 1 | 3660–3670 |
| `cardOverlayFab-primary` | 3 | 1 | 1030–1052 |
| `com` | 3 | 1 | 3158–3176 |
| `content` | 3 | 1 | 4890–4921 |
| `emby-select` | 3 | 1 | 5522–5543 |
| `fab` | 3 | 1 | 3764–3777 |
| `listChildrenCollapsible` | 3 | 1 | 4935–4950 |
| `mainDetailButtons` | 3 | 1 | 3916–3929 |
| `mdl-slider-background-flex` | 3 | 1 | 2930–2943 |
| `mediaInfoCriticRating` | 3 | 1 | 1945–1954 |
| `nextUpSection` | 3 | 1 | 4930–4950 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6284–6294 |
| `playbackProgress` | 3 | 1 | 2831–2843 |
| `serverInfo` | 3 | 1 | 3993–4002 |
| `transcodingProgress` | 3 | 1 | 2831–2843 |
