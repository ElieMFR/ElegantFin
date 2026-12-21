# Index des composants — ElegantFin Cinema Edition v1.5.21

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.21.css` — 7894 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 15 | 388–480, 710, 823, 1487–1507, 2039–2072, 2099–2103, 2340–2358, 2394, 6693, 6723–6733, 6872, 6952–6971, 7049–7075, 7114–7121, 7278 |
| `cardScalable` | 31 | 15 | 388, 418, 468–480, 773–813, 839–878, 2358, 3419, 3545, 3622, 5774, 6707–6733, 6809, 6952, 7083–7121, 7686 |
| `cardImageContainer` | 21 | 13 | 399, 463, 791, 819–848, 878, 936–960, 5923–5927, 6007, 6699, 6809, 6846, 6952–6971, 7105 |
| `material-icons` | 17 | 13 | 325–344, 1664, 1757, 1810, 3376, 3550, 3622–3628, 3742, 3894, 4382, 4930, 4964–4972, 5598 |
| `js` | 12 | 11 | 286–298, 1607, 1673, 2191, 2746, 3180, 3524, 5598, 6568, 6891, 7131 |
| `skinHeader` | 20 | 10 | 261, 1607, 3874–3890, 4222–4262, 5782–5786, 6248–6256, 6322–6354, 6793, 6923, 7626 |
| `itemDetailPage` | 22 | 9 | 1540, 1673–1695, 1919–1995, 2024–2028, 2120, 2407, 4507, 4804, 7515–7566 |
| `emby-button` | 13 | 9 | 586–635, 3148–3155, 3570, 3603, 3709, 3767, 4408, 5106, 5159 |
| `nameContainer` | 29 | 8 | 647, 2127–2150, 2191, 2230–2277, 2314, 2345–2349, 5354–5407, 7515–7566 |
| `subtitle` | 19 | 8 | 1919–1929, 2024–2028, 2132, 2191, 2286–2296, 2407, 5415–5448, 7515–7566 |
| `backdropCard` | 12 | 8 | 923–929, 1054, 1919–1929, 2051, 2120, 2349–2358, 2385, 2685 |
| `parentName` | 25 | 7 | 647, 2132–2150, 2191, 2230–2277, 5360–5407, 5480, 7515–7566 |
| `card-hoverable` | 22 | 7 | 480, 839–929, 5927, 6717, 6846–6881, 6952, 7339 |
| `loginPage` | 20 | 7 | 3702–3709, 5786–5812, 5849–5868, 5902–5927, 6740, 6789, 7094–7121 |
| `detailPageWrapperContainer` | 17 | 7 | 647, 1518–1528, 1959, 2108–2150, 2191, 2230–2277, 2345 |
| `cardBox` | 12 | 7 | 388–469, 710, 861, 965, 6693, 6952, 7339 |
| `navMenuOption` | 12 | 7 | 603, 695–705, 3939, 4369, 4399, 4489–4494, 6994–7005 |
| `nowPlayingBar` | 7 | 7 | 286, 2948, 6059, 6756, 6840, 6909, 7283 |
| `detailLogo` | 20 | 6 | 647, 1948–2028, 2120–2150, 2191, 2230–2277, 2345 |
| `listItem` | 18 | 6 | 270, 603, 2362, 4302–4328, 4359–4399, 7316–7333 |
| `emby-tab-button` | 11 | 6 | 603, 657–666, 1040, 6397–6408, 6460–6477, 7638 |
| `paper-icon-button-light` | 11 | 6 | 548–603, 1664, 1757, 3316–3336, 5106, 5243 |
| `sectionTabs` | 11 | 6 | 1040, 1726, 4262, 6228–6233, 6414–6415, 6460–6482 |
| `person` | 8 | 6 | 1919–1944, 2120, 2349, 2394–2403, 3838, 7510 |
| `mainDrawer` | 7 | 6 | 2913, 3904, 4235, 6740–6756, 6981, 7020 |
| `sectionTitle` | 7 | 6 | 1668, 1736–1743, 4115, 4881, 4908, 5844 |
| `btnPlay` | 18 | 5 | 489–509, 548–603, 3632–3681, 3719–3742, 5106 |
| `osdHeader` | 14 | 5 | 1641–1655, 6200–6256, 6322–6354, 6793, 7283 |
| `cardOverlayContainer` | 12 | 5 | 897–929, 969–989, 1072, 7283, 7316 |
| `verticalSection` | 10 | 5 | 1668, 2577–2582, 4804, 6802, 7131 |
| `cardImageIcon` | 8 | 5 | 380–384, 2349–2358, 2417, 3403, 6007 |
| `headerTop` | 8 | 5 | 2028, 4222–4235, 6223, 6314–6331, 6365–6369 |
| `semiTransparent` | 7 | 5 | 1603, 3874–3890, 5782, 6216–6237, 6273 |
| `portraitCard` | 6 | 5 | 1054, 1138, 1848–1853, 2099, 2685 |
| `raised` | 6 | 5 | 603, 676–687, 3570, 3603, 7856 |
| `skinHeader-withBackground` | 5 | 5 | 1603, 3874, 5782, 6200, 6237 |
| `detailImageContainer` | 20 | 4 | 1919–1944, 2039–2120, 2336–2358, 2385–2403 |
| `detailButton` | 14 | 4 | 548–603, 3613–3681, 3742, 5106 |
| `backdropImage` | 10 | 4 | 2477–2505, 2532–2536, 6686, 6809–6817 |
| `emby-scroller` | 10 | 4 | 1673, 1706–1712, 7024–7075, 7266–7278 |
| `upNextContainer` | 10 | 4 | 4989–5007, 5033–5059, 6740–6756, 6782 |
| `button-link` | 9 | 4 | 603–635, 2899–2908, 2968–2978, 7478 |
| `sectionTitleTextButton` | 9 | 4 | 410, 4864–4872, 4918–4930, 4964–4972 |
| `skip-button` | 9 | 4 | 603, 3682, 5082–5116, 5143–5161 |
| `button-submit` | 8 | 4 | 3702–3709, 3797, 5902–5916, 7401–7416 |
| `cardText-first` | 8 | 4 | 883, 3382–3408, 5988, 7571–7590 |
| `detailRibbon` | 8 | 4 | 1565–1589, 1763, 1848–1860, 7510 |
| `visualCardBox` | 7 | 4 | 388, 800–813, 839–844, 965 |
| `cardText-secondary` | 6 | 4 | 270, 883, 3408–3412, 6864–6872 |
| `skinHeader-blurred` | 6 | 4 | 5782, 6216–6223, 6923, 7283–7302 |
| `squareCard` | 6 | 4 | 823, 2349, 2385–2403, 5873–5877 |
| `cardText` | 5 | 4 | 883–893, 3408, 7110, 7571 |
| `emby-scroller-container` | 5 | 4 | 1668–1673, 1706, 2565, 6802 |
| `appfooter` | 4 | 4 | 286, 2628, 6829, 7283 |
| `itemsContainer` | 4 | 4 | 710, 1695, 1730, 4804 |
| `itemName` | 10 | 3 | 647, 5360–5407, 5498–5515 |
| `itemSelectionPanel` | 9 | 3 | 852–856, 3348, 3376–3419 |
| `emby-checkbox` | 8 | 3 | 3353, 3390–3394, 3443–3478 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3390–3394, 3424–3443, 3473 |
| `pageTitle` | 8 | 3 | 1616–1655, 6248, 6354 |
| `sliderContainer` | 8 | 3 | 2746, 2774–2812, 2849–2856 |
| `backgroundContainer` | 7 | 3 | 1999, 2469, 2510–2528 |
| `headerButton` | 7 | 3 | 523–603, 5106, 6347 |
| `playedIndicator` | 7 | 3 | 738–752, 3506, 6952–6976 |
| `detailSectionContent` | 6 | 3 | 3180, 4589–4599, 4678–4688 |
| `listItemBodyText` | 6 | 3 | 4323–4342, 4382, 7333 |
| `mediaInfoItem` | 6 | 3 | 1767–1810, 4391, 6891 |
| `scrollX` | 6 | 3 | 370, 1673, 1706–1726 |
| `actionSheetContent` | 5 | 3 | 4436–4440, 6740–6756, 6782 |
| `actionSheetMenuItem` | 5 | 3 | 4302–4313, 4359, 6774 |
| `detailPagePrimaryContent` | 5 | 3 | 1578–1594, 2301, 6935 |
| `dialog` | 5 | 3 | 3232–3242, 6740–6756, 6782 |
| `dialog-fullscreen` | 5 | 3 | 3242, 6740–6756, 6782 |
| `editorsChoiceHeroMode` | 5 | 3 | 6568, 7686–7702, 7731 |
| `emby-tab-button-active` | 5 | 3 | 1040, 3778, 6468–6482 |
| `noHomeButtonHeader` | 5 | 3 | 1607, 6248, 6397–6408 |
| `overflowBackdropCard` | 5 | 3 | 923–929, 3386, 5983–5988 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4323–4328, 6096–6102, 6672 |
| `secondary` | 5 | 3 | 270, 4332–4342, 4382 |
| `album` | 4 | 3 | 2120, 2354–2358, 2394 |
| `cardPadder` | 4 | 3 | 384, 965, 3399–3403 |
| `folder` | 4 | 3 | 1848–1853, 3524, 3586 |
| `formDialogFooter` | 4 | 3 | 3300, 3804, 7350–7374 |
| `infoWrapper` | 4 | 3 | 2078–2083, 2301, 2329 |
| `listItemImage` | 4 | 3 | 2662–2667, 4296, 7333 |
| `musicParentName` | 4 | 3 | 1919, 2407, 5480–5489 |
| `programGuideSection` | 4 | 3 | 2362–2377, 4688, 4715 |
| `toast` | 4 | 3 | 4982, 6740–6756, 6782 |
| `cardFooter` | 3 | 3 | 3419, 6846, 6881 |
| `collectionItems` | 3 | 3 | 1695, 4688, 4724 |
| `defaultCardBackground` | 3 | 3 | 3545, 6003, 6102 |
| `endsAt` | 3 | 3 | 1788, 4391, 6891 |
| `formDialogFooterItem` | 3 | 3 | 3300, 3581, 3719 |
| `formDialogHeader` | 3 | 3 | 3804, 7283, 7350 |
| `iconOsd` | 3 | 3 | 5760, 7283, 7350 |
| `live_tv` | 3 | 3 | 1919, 2394, 3838 |
| `mediaInfoOfficialRating` | 3 | 3 | 1788, 4391, 6891 |
| `myPreferencesMenuPage` | 3 | 3 | 353, 4498, 4812 |
| `playerStats` | 3 | 3 | 5760, 7350, 7386 |
| `readOnlyContent` | 3 | 3 | 3846, 5862, 6508 |
| `scss` | 3 | 3 | 738, 3425, 3945 |
| `sectionTitle-cards` | 3 | 3 | 1668, 4881, 4960 |
| `sectionTitleContainer` | 3 | 3 | 1695, 1753, 4724 |
| `splide` | 3 | 3 | 6568, 7646, 7686 |
| `tsx` | 3 | 3 | 1054, 4222, 4266 |
| `itemExternalLinks` | 13 | 2 | 2961–3036, 3180 |
| `checkboxOutline` | 12 | 2 | 3353–3394, 3425–3478 |
| `mdl-slider` | 11 | 2 | 2742, 2797–2872 |
| `itemBackdrop` | 9 | 2 | 1890–1944, 2108 |
| `detail-clamp-text` | 7 | 2 | 3116–3142, 3168–3172 |
| `divUsers` | 7 | 2 | 5873–5877, 7094–7121 |
| `homePage` | 7 | 2 | 4222–4262, 6499 |
| `countIndicator` | 6 | 2 | 729–759, 7350–7374 |
| `detailPagePrimaryContainer` | 6 | 2 | 1552–1594, 2301 |
| `detailsGroupItem` | 6 | 2 | 4551, 4622–4659 |
| `headerLeft` | 6 | 2 | 1622–1655, 6603 |
| `itemDetailsGroup` | 6 | 2 | 4606–4643, 4683–4688 |
| `selectionCommandsPanel` | 6 | 2 | 3310–3344, 7283 |
| `trackSelections` | 6 | 2 | 4520–4551, 4683–4688 |
| `withBackdrop` | 6 | 2 | 2469, 2510–2528 |
| `detailSection` | 5 | 2 | 4507–4516, 4668–4688 |
| `emby-textarea` | 5 | 2 | 5248–5267, 5295–5313 |
| `fullSyncIndicator` | 5 | 2 | 729–752, 7350–7374 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2921, 6994–7011 |
| `manualLoginForm` | 5 | 2 | 5844–5888, 5933 |
| `overview-expand` | 5 | 2 | 3148–3172, 4589 |
| `videoIndicator` | 5 | 2 | 3513–3541, 7350 |
| `visualLoginForm` | 5 | 2 | 5844–5888, 5933 |
| `withSectionTabs` | 5 | 2 | 2519–2536, 6223 |
| `alphaPickerButton` | 4 | 2 | 603, 4739–4751 |
| `editorsChoiceHeight-500` | 4 | 2 | 7686–7702, 7731 |
| `emby-input` | 4 | 2 | 5257–5267, 5295–5313 |
| `guideProgramName` | 4 | 2 | 5539–5550, 5593–5598 |
| `mediaSourceIndicator` | 4 | 2 | 729–752, 7350 |
| `play_arrow` | 4 | 2 | 3550–3566, 3742 |
| `programCell` | 4 | 2 | 5530, 5589–5598 |
| `sectionTitleContainer-cards` | 4 | 2 | 4876–4903, 4960 |
| `cardOverlayButtonIcon` | 3 | 2 | 977–989, 1065 |
| `castCollapsible` | 3 | 2 | 791, 3394–3403 |
| `detailPageSecondaryContainer` | 3 | 2 | 1573–1598, 1685 |
| `emby-scrollbuttons` | 3 | 2 | 1748–1753, 7663 |
| `emby-scrollbuttons-button` | 3 | 2 | 1757, 7670–7677 |
| `guestCastContent` | 3 | 2 | 791, 3394–3403 |
| `guide-channelHeaderCell` | 3 | 2 | 603, 5564–5580 |
| `guide-date-tab-button` | 3 | 2 | 603, 3778–3786 |
| `headerUserButton` | 3 | 2 | 523–536, 4816 |
| `listItemIcon` | 3 | 2 | 3834–3838, 4498 |
| `noHeaderRight` | 3 | 2 | 1607, 5782–5786 |
| `overview` | 3 | 2 | 3168–3172, 4599 |
| `backdropImageFadeIn` | 2 | 2 | 2612, 7390 |
| `book` | 2 | 2 | 1919, 2394 |
| `btnDeleteImage` | 2 | 2 | 3570, 3792 |
| `cardContent` | 2 | 2 | 791, 823 |
| `cardOverlayButton-hover` | 2 | 2 | 878, 999 |
| `check` | 2 | 2 | 3376, 3622 |
| `chevron_right` | 2 | 2 | 4930, 4972 |
| `collapseContent` | 2 | 2 | 3305, 3802 |
| `collectionItemsContainer` | 2 | 2 | 1695, 4728 |
| `content-primary` | 2 | 2 | 4798, 4847 |
| `editorsChoiceContainer` | 2 | 2 | 6568, 7597 |
| `editorsChoiceItemBanner` | 2 | 2 | 6568, 7302 |
| `editorsChoiceItemLogo` | 2 | 2 | 7615, 7702 |
| `editorsChoiceItemOverview` | 2 | 2 | 7597, 7681 |
| `f5f5f5` | 2 | 2 | 5082, 5121 |
| `formDialogFooter-clear` | 2 | 2 | 3300, 3804 |
| `guide-programNameCaret` | 2 | 2 | 270, 5546 |
| `headroom` | 2 | 2 | 6211, 6248 |
| `indicator` | 2 | 2 | 759, 3501 |
| `jellyseerr-card` | 2 | 2 | 7083, 7571 |
| `mc-row` | 2 | 2 | 399, 7201 |
| `navMenuOption-selected` | 2 | 2 | 4503, 7005 |
| `nowPlayingInfoContainer` | 2 | 2 | 2952, 6033 |
| `org` | 2 | 2 | 2988, 3018 |
| `page` | 2 | 2 | 2552, 6802 |
| `paperList` | 2 | 2 | 800, 3815 |
| `playlist` | 2 | 2 | 4318, 6011 |
| `programSecondaryTitle` | 2 | 2 | 270, 5598 |
| `queue` | 2 | 2 | 1919, 2394 |
| `recordingFields` | 2 | 2 | 4543, 4683 |
| `runtime` | 2 | 2 | 5945, 5973 |
| `sidebarHeader` | 2 | 2 | 3926, 7011 |
| `tagline` | 2 | 2 | 2460, 4599 |
| `upNextDialog-title` | 2 | 2 | 5012, 5046 |
| `vertical-list` | 2 | 2 | 1730, 7505 |
| `vertical-wrap` | 2 | 2 | 725, 1695 |
| `videoOsdBottom` | 2 | 2 | 2944, 6191 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2944, 6191 |
| `x` | 2 | 2 | 5463, 6891 |
| `userPreferencesPage` | 12 | 1 | 7401–7485 |
| `xfusionEpisodes` | 10 | 1 | 7831–7884 |
| `cardOverlayButton-br` | 8 | 1 | 977–1065 |
| `checkboxContainer` | 7 | 1 | 3382–3419 |
| `streaming-lookup-container` | 6 | 1 | 3043–3085 |
| `trackSelectionFieldContainer` | 6 | 1 | 4562–4585 |
| `xfSeason` | 6 | 1 | 7831–7856 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7646–7677 |
| `emby-select-withcolor` | 5 | 1 | 5257–5321 |
| `innerCardFooter` | 5 | 1 | 3195–3224 |
| `itemProgressBar` | 5 | 1 | 2662–2685 |
| `chapterCardImageContainer` | 4 | 1 | 3195–3224 |
| `endTimeText` | 4 | 1 | 5945–5973 |
| `overview-controls` | 4 | 1 | 3168–3180 |
| `startTimeText` | 4 | 1 | 5945–5967 |
| `xfEp` | 4 | 1 | 7865–7884 |
| `backgroundProgress` | 3 | 1 | 2673–2685 |
| `button-flat` | 3 | 1 | 2925–2935 |
| `cardIndicators` | 3 | 1 | 3486–3496 |
| `cardOverlayFab-primary` | 3 | 1 | 969–989 |
| `com` | 3 | 1 | 2994–3012 |
| `content` | 3 | 1 | 4628–4659 |
| `emby-select` | 3 | 1 | 5257–5278 |
| `fab` | 3 | 1 | 3590–3603 |
| `listChildrenCollapsible` | 3 | 1 | 4673–4688 |
| `mainDetailButtons` | 3 | 1 | 3742–3755 |
| `mdl-slider-background-flex` | 3 | 1 | 2766–2779 |
| `mediaInfoCriticRating` | 3 | 1 | 1829–1838 |
| `nextUpSection` | 3 | 1 | 4668–4688 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5997–6007 |
| `playbackProgress` | 3 | 1 | 2673–2685 |
| `serverInfo` | 3 | 1 | 3819–3828 |
| `transcodingProgress` | 3 | 1 | 2673–2685 |
