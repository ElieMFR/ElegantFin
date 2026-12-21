# Index des composants — ElegantFin Cinema Edition v1.5.21

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.21.css` — 7985 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 15 | 394–486, 720, 833, 1502–1522, 2075–2108, 2135–2139, 2376–2394, 2430, 6761, 6791–6801, 6949, 7029–7048, 7126–7152, 7191–7198, 7362 |
| `cardScalable` | 31 | 15 | 394, 424, 474–486, 783–823, 849–893, 2394, 3469, 3595, 3672, 5832, 6775–6801, 6877, 7029, 7160–7198, 7774 |
| `cardImageContainer` | 21 | 13 | 405, 469, 801, 829–858, 893, 951–975, 5981–5985, 6065, 6767, 6877, 6919, 7029–7048, 7182 |
| `material-icons` | 17 | 13 | 331–350, 1683, 1781, 1834, 3426, 3600, 3672–3678, 3792, 3944, 4437, 4988, 5022–5030, 5656 |
| `js` | 12 | 11 | 292–304, 1622, 1692, 2227, 2786, 3230, 3574, 5656, 6636, 6968, 7208 |
| `itemDetailPage` | 22 | 10 | 1555, 1692, 1719, 1948–2028, 2057–2061, 2156, 2443, 4562, 4859, 7603–7654 |
| `skinHeader` | 20 | 10 | 267, 1622, 3924–3940, 4276–4317, 5840–5844, 6306–6314, 6384–6416, 6861, 7000, 7714 |
| `emby-button` | 14 | 10 | 596–645, 3064, 3198–3205, 3620, 3653, 3759, 3817, 4463, 5164, 5217 |
| `nameContainer` | 29 | 8 | 657, 2163–2186, 2227, 2266–2313, 2350, 2381–2385, 5412–5465, 7603–7654 |
| `subtitle` | 19 | 8 | 1948–1958, 2057–2061, 2168, 2227, 2322–2332, 2443, 5473–5506, 7603–7654 |
| `backdropCard` | 12 | 8 | 938–944, 1069, 1948–1958, 2087, 2156, 2385–2394, 2421, 2725 |
| `parentName` | 25 | 7 | 657, 2168–2186, 2227, 2266–2313, 5418–5465, 5538, 7603–7654 |
| `card-hoverable` | 22 | 7 | 486, 849–944, 5985, 6785, 6919–6958, 7029, 7427 |
| `loginPage` | 20 | 7 | 3752–3759, 5844–5870, 5907–5926, 5960–5985, 6808, 6857, 7171–7198 |
| `detailPageWrapperContainer` | 17 | 7 | 657, 1533–1543, 1988, 2144–2186, 2227, 2266–2313, 2381 |
| `cardBox` | 13 | 7 | 394–475, 720, 871–875, 980, 6761, 7029, 7427 |
| `navMenuOption` | 12 | 7 | 613, 705–715, 3993, 4424, 4454, 4544–4549, 7071–7082 |
| `nowPlayingBar` | 7 | 7 | 292, 2988, 6117, 6824, 6913, 6986, 7367 |
| `detailLogo` | 20 | 6 | 657, 1977–2061, 2156–2186, 2227, 2266–2313, 2381 |
| `listItem` | 18 | 6 | 276, 613, 2398, 4357–4383, 4414–4454, 7404–7421 |
| `emby-tab-button` | 11 | 6 | 613, 667–676, 1055, 6459–6470, 6528–6545, 7726 |
| `paper-icon-button-light` | 11 | 6 | 558–613, 1683, 1781, 3366–3386, 5164, 5301 |
| `sectionTabs` | 11 | 6 | 1055, 1750, 4317, 6286–6291, 6476–6477, 6528–6550 |
| `person` | 8 | 6 | 1948–1973, 2156, 2385, 2430–2439, 3888, 7598 |
| `mainDrawer` | 7 | 6 | 2953, 3958, 4290, 6808–6824, 7058, 7097 |
| `sectionTitle` | 7 | 6 | 1687, 1760–1767, 4169, 4936, 4966, 5902 |
| `btnPlay` | 18 | 5 | 495–519, 558–613, 3682–3731, 3769–3792, 5164 |
| `osdHeader` | 14 | 5 | 1656–1674, 6258–6314, 6384–6416, 6861, 7367 |
| `cardOverlayContainer` | 12 | 5 | 912–944, 984–1004, 1087, 7367, 7404 |
| `button-link` | 10 | 5 | 613–645, 2939–2948, 3008–3018, 3064, 7566 |
| `verticalSection` | 10 | 5 | 1687, 2617–2622, 4859, 6870, 7208 |
| `cardImageIcon` | 8 | 5 | 386–390, 2385–2394, 2457, 3453, 6065 |
| `headerTop` | 8 | 5 | 2061, 4276–4290, 6281, 6376–6393, 6427–6431 |
| `semiTransparent` | 7 | 5 | 1618, 3924–3940, 5840, 6274–6295, 6331 |
| `portraitCard` | 6 | 5 | 1069, 1153, 1872–1877, 2135, 2725 |
| `raised` | 6 | 5 | 613, 686–697, 3620, 3653, 7947 |
| `skinHeader-withBackground` | 5 | 5 | 1618, 3924, 5840, 6258, 6295 |
| `detailImageContainer` | 20 | 4 | 1948–1973, 2075–2156, 2372–2394, 2421–2439 |
| `detailButton` | 14 | 4 | 558–613, 3663–3731, 3792, 5164 |
| `backdropImage` | 10 | 4 | 2517–2545, 2572–2576, 6754, 6877–6885 |
| `emby-scroller` | 10 | 4 | 1692, 1730–1736, 7101–7152, 7346–7362 |
| `upNextContainer` | 10 | 4 | 5047–5065, 5091–5117, 6808–6824, 6850 |
| `sectionTitleTextButton` | 9 | 4 | 416, 4919–4927, 4976–4988, 5022–5030 |
| `skip-button` | 9 | 4 | 613, 3732, 5140–5174, 5201–5219 |
| `button-submit` | 8 | 4 | 3752–3759, 3847, 5960–5974, 7489–7504 |
| `cardText-first` | 8 | 4 | 898, 3432–3458, 6046, 7659–7678 |
| `detailRibbon` | 8 | 4 | 1580–1604, 1787, 1872–1884, 7598 |
| `visualCardBox` | 7 | 4 | 394, 810–823, 849–854, 980 |
| `cardText-secondary` | 6 | 4 | 276, 898, 3458–3462, 6941–6949 |
| `skinHeader-blurred` | 6 | 4 | 5840, 6274–6281, 7000, 7367–7386 |
| `squareCard` | 6 | 4 | 833, 2385, 2421–2439, 5931–5935 |
| `cardText` | 5 | 4 | 898–908, 3458, 7187, 7659 |
| `emby-scroller-container` | 5 | 4 | 1687–1692, 1730, 2605, 6870 |
| `appfooter` | 4 | 4 | 292, 2668, 6902, 7367 |
| `itemsContainer` | 4 | 4 | 720, 1719, 1754, 4859 |
| `itemName` | 10 | 3 | 657, 5418–5465, 5556–5573 |
| `itemSelectionPanel` | 9 | 3 | 862–866, 3398, 3426–3469 |
| `emby-checkbox` | 8 | 3 | 3403, 3440–3444, 3493–3528 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3440–3444, 3474–3493, 3523 |
| `pageTitle` | 8 | 3 | 1631–1674, 6306, 6416 |
| `sliderContainer` | 8 | 3 | 2786, 2814–2852, 2889–2896 |
| `backgroundContainer` | 7 | 3 | 2032, 2509, 2550–2568 |
| `headerButton` | 7 | 3 | 533–613, 5164, 6409 |
| `playedIndicator` | 7 | 3 | 748–762, 3556, 7029–7053 |
| `detailSectionContent` | 6 | 3 | 3230, 4644–4654, 4733–4743 |
| `listItemBodyText` | 6 | 3 | 4378–4397, 4437, 7421 |
| `mediaInfoItem` | 6 | 3 | 1791–1834, 4446, 6968 |
| `scrollX` | 6 | 3 | 376, 1692, 1730–1750 |
| `actionSheetContent` | 5 | 3 | 4491–4495, 6808–6824, 6850 |
| `actionSheetMenuItem` | 5 | 3 | 4357–4368, 4414, 6842 |
| `detailPagePrimaryContent` | 5 | 3 | 1593–1609, 2337, 7012 |
| `dialog` | 5 | 3 | 3282–3292, 6808–6824, 6850 |
| `dialog-fullscreen` | 5 | 3 | 3292, 6808–6824, 6850 |
| `editorsChoiceHeroMode` | 5 | 3 | 6636, 7774–7793, 7822 |
| `emby-tab-button-active` | 5 | 3 | 1055, 3828, 6536–6550 |
| `noHomeButtonHeader` | 5 | 3 | 1622, 6306, 6459–6470 |
| `overflowBackdropCard` | 5 | 3 | 938–944, 3436, 6041–6046 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4378–4383, 6154–6160, 6740 |
| `secondary` | 5 | 3 | 276, 4387–4397, 4437 |
| `album` | 4 | 3 | 2156, 2390–2394, 2430 |
| `cardPadder` | 4 | 3 | 390, 980, 3449–3453 |
| `folder` | 4 | 3 | 1872–1877, 3574, 3636 |
| `formDialogFooter` | 4 | 3 | 3350, 3854, 7438–7462 |
| `infoWrapper` | 4 | 3 | 2114–2119, 2337, 2365 |
| `listItemImage` | 4 | 3 | 2702–2707, 4351, 7421 |
| `musicParentName` | 4 | 3 | 1948, 2443, 5538–5547 |
| `programGuideSection` | 4 | 3 | 2398–2413, 4743, 4770 |
| `toast` | 4 | 3 | 5040, 6808–6824, 6850 |
| `cardFooter` | 3 | 3 | 3469, 6919, 6958 |
| `collectionItems` | 3 | 3 | 1719, 4743, 4779 |
| `defaultCardBackground` | 3 | 3 | 3595, 6061, 6160 |
| `endsAt` | 3 | 3 | 1812, 4446, 6968 |
| `formDialogFooterItem` | 3 | 3 | 3350, 3631, 3769 |
| `formDialogHeader` | 3 | 3 | 3854, 7367, 7438 |
| `iconOsd` | 3 | 3 | 5818, 7367, 7438 |
| `live_tv` | 3 | 3 | 1948, 2430, 3888 |
| `mediaInfoOfficialRating` | 3 | 3 | 1812, 4446, 6968 |
| `myPreferencesMenuPage` | 3 | 3 | 359, 4553, 4867 |
| `playerStats` | 3 | 3 | 5818, 7438, 7474 |
| `readOnlyContent` | 3 | 3 | 3896, 5920, 6576 |
| `scss` | 3 | 3 | 748, 3475, 3999 |
| `sectionTitle-cards` | 3 | 3 | 1687, 4936, 5018 |
| `sectionTitleContainer` | 3 | 3 | 1719, 1777, 4779 |
| `splide` | 3 | 3 | 6636, 7734, 7774 |
| `tsx` | 3 | 3 | 1069, 4276, 4321 |
| `itemExternalLinks` | 13 | 2 | 3001–3079, 3230 |
| `checkboxOutline` | 12 | 2 | 3403–3444, 3475–3528 |
| `mdl-slider` | 11 | 2 | 2782, 2837–2912 |
| `itemBackdrop` | 9 | 2 | 1914–1973, 2144 |
| `detail-clamp-text` | 7 | 2 | 3166–3192, 3218–3222 |
| `divUsers` | 7 | 2 | 5931–5935, 7171–7198 |
| `homePage` | 7 | 2 | 4276–4317, 6567 |
| `countIndicator` | 6 | 2 | 739–769, 7438–7462 |
| `detailPagePrimaryContainer` | 6 | 2 | 1567–1609, 2337 |
| `detailsGroupItem` | 6 | 2 | 4606, 4677–4714 |
| `headerLeft` | 6 | 2 | 1637–1674, 6671 |
| `itemDetailsGroup` | 6 | 2 | 4661–4698, 4738–4743 |
| `selectionCommandsPanel` | 6 | 2 | 3360–3394, 7367 |
| `trackSelections` | 6 | 2 | 4575–4606, 4738–4743 |
| `withBackdrop` | 6 | 2 | 2509, 2550–2568 |
| `detailSection` | 5 | 2 | 4562–4571, 4723–4743 |
| `emby-textarea` | 5 | 2 | 5306–5325, 5353–5371 |
| `fullSyncIndicator` | 5 | 2 | 739–762, 7438–7462 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2961, 7071–7088 |
| `manualLoginForm` | 5 | 2 | 5902–5946, 5991 |
| `overview-expand` | 5 | 2 | 3198–3222, 4644 |
| `videoIndicator` | 5 | 2 | 3563–3591, 7438 |
| `visualLoginForm` | 5 | 2 | 5902–5946, 5991 |
| `withSectionTabs` | 5 | 2 | 2559–2576, 6281 |
| `alphaPickerButton` | 4 | 2 | 613, 4794–4806 |
| `editorsChoiceHeight-500` | 4 | 2 | 7774–7793, 7822 |
| `emby-input` | 4 | 2 | 5315–5325, 5353–5371 |
| `guideProgramName` | 4 | 2 | 5597–5608, 5651–5656 |
| `mediaSourceIndicator` | 4 | 2 | 739–762, 7438 |
| `play_arrow` | 4 | 2 | 3600–3616, 3792 |
| `programCell` | 4 | 2 | 5588, 5647–5656 |
| `sectionTitleContainer-cards` | 4 | 2 | 4931–4961, 5018 |
| `cardOverlayButtonIcon` | 3 | 2 | 992–1004, 1080 |
| `castCollapsible` | 3 | 2 | 801, 3444–3453 |
| `detailPageSecondaryContainer` | 3 | 2 | 1588–1613, 1709 |
| `emby-scrollbuttons` | 3 | 2 | 1772–1777, 7751 |
| `emby-scrollbuttons-button` | 3 | 2 | 1781, 7758–7765 |
| `guestCastContent` | 3 | 2 | 801, 3444–3453 |
| `guide-channelHeaderCell` | 3 | 2 | 613, 5622–5638 |
| `guide-date-tab-button` | 3 | 2 | 613, 3828–3836 |
| `headerUserButton` | 3 | 2 | 533–546, 4871 |
| `listItemIcon` | 3 | 2 | 3884–3888, 4553 |
| `noHeaderRight` | 3 | 2 | 1622, 5840–5844 |
| `overview` | 3 | 2 | 3218–3222, 4654 |
| `backdropImageFadeIn` | 2 | 2 | 2652, 7478 |
| `book` | 2 | 2 | 1948, 2430 |
| `btnDeleteImage` | 2 | 2 | 3620, 3842 |
| `cardContent` | 2 | 2 | 801, 833 |
| `cardOverlayButton-hover` | 2 | 2 | 893, 1014 |
| `check` | 2 | 2 | 3426, 3672 |
| `chevron_right` | 2 | 2 | 4988, 5030 |
| `collapseContent` | 2 | 2 | 3355, 3852 |
| `collectionItemsContainer` | 2 | 2 | 1719, 4783 |
| `content-primary` | 2 | 2 | 4853, 4902 |
| `editorsChoiceContainer` | 2 | 2 | 6636, 7685 |
| `editorsChoiceItemBanner` | 2 | 2 | 6636, 7386 |
| `editorsChoiceItemLogo` | 2 | 2 | 7703, 7793 |
| `editorsChoiceItemOverview` | 2 | 2 | 7685, 7769 |
| `f5f5f5` | 2 | 2 | 5140, 5179 |
| `formDialogFooter-clear` | 2 | 2 | 3350, 3854 |
| `guide-programNameCaret` | 2 | 2 | 276, 5604 |
| `headroom` | 2 | 2 | 6269, 6306 |
| `indicator` | 2 | 2 | 769, 3551 |
| `jellyseerr-card` | 2 | 2 | 7160, 7659 |
| `mc-row` | 2 | 2 | 405, 7278 |
| `navMenuOption-selected` | 2 | 2 | 4558, 7082 |
| `nowPlayingInfoContainer` | 2 | 2 | 2992, 6091 |
| `org` | 2 | 2 | 3028, 3058 |
| `page` | 2 | 2 | 2592, 6870 |
| `paperList` | 2 | 2 | 810, 3865 |
| `playlist` | 2 | 2 | 4373, 6069 |
| `programSecondaryTitle` | 2 | 2 | 276, 5656 |
| `queue` | 2 | 2 | 1948, 2430 |
| `recordingFields` | 2 | 2 | 4598, 4738 |
| `runtime` | 2 | 2 | 6003, 6031 |
| `sidebarHeader` | 2 | 2 | 3980, 7088 |
| `tagline` | 2 | 2 | 2500, 4654 |
| `upNextDialog-title` | 2 | 2 | 5070, 5104 |
| `vertical-list` | 2 | 2 | 1754, 7593 |
| `vertical-wrap` | 2 | 2 | 735, 1719 |
| `videoOsdBottom` | 2 | 2 | 2984, 6249 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2984, 6249 |
| `x` | 2 | 2 | 5521, 6968 |
| `userPreferencesPage` | 12 | 1 | 7489–7573 |
| `xfusionEpisodes` | 10 | 1 | 7922–7975 |
| `cardOverlayButton-br` | 8 | 1 | 992–1080 |
| `checkboxContainer` | 7 | 1 | 3432–3469 |
| `streaming-lookup-container` | 6 | 1 | 3086–3131 |
| `trackSelectionFieldContainer` | 6 | 1 | 4617–4640 |
| `xfSeason` | 6 | 1 | 7922–7947 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7734–7765 |
| `emby-select-withcolor` | 5 | 1 | 5315–5379 |
| `innerCardFooter` | 5 | 1 | 3245–3274 |
| `itemProgressBar` | 5 | 1 | 2702–2725 |
| `chapterCardImageContainer` | 4 | 1 | 3245–3274 |
| `endTimeText` | 4 | 1 | 6003–6031 |
| `overview-controls` | 4 | 1 | 3218–3230 |
| `startTimeText` | 4 | 1 | 6003–6025 |
| `xfEp` | 4 | 1 | 7956–7975 |
| `backgroundProgress` | 3 | 1 | 2713–2725 |
| `button-flat` | 3 | 1 | 2965–2975 |
| `cardIndicators` | 3 | 1 | 3536–3546 |
| `cardOverlayFab-primary` | 3 | 1 | 984–1004 |
| `com` | 3 | 1 | 3034–3052 |
| `content` | 3 | 1 | 4683–4714 |
| `emby-select` | 3 | 1 | 5315–5336 |
| `fab` | 3 | 1 | 3640–3653 |
| `listChildrenCollapsible` | 3 | 1 | 4728–4743 |
| `mainDetailButtons` | 3 | 1 | 3792–3805 |
| `mdl-slider-background-flex` | 3 | 1 | 2806–2819 |
| `mediaInfoCriticRating` | 3 | 1 | 1853–1862 |
| `nextUpSection` | 3 | 1 | 4723–4743 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6055–6065 |
| `playbackProgress` | 3 | 1 | 2713–2725 |
| `serverInfo` | 3 | 1 | 3869–3878 |
| `transcodingProgress` | 3 | 1 | 2713–2725 |
