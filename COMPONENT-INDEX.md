# Index des composants — ElegantFin Cinema Edition v1.5.21

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.21.css` — 8174 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 416–446, 477–514, 748, 861, 1537–1557, 2137–2170, 2197–2201, 2447–2465, 2501, 6923, 6959–6969, 7117, 7197–7216, 7294–7320, 7359–7366, 7536 |
| `cardScalable` | 31 | 15 | 416, 446, 502–514, 811–851, 877–921, 2465, 3546, 3672, 3749, 5956, 6937–6969, 7045, 7197, 7328–7366, 7963 |
| `cardImageContainer` | 21 | 13 | 427, 497, 829, 857–886, 921, 979–1003, 6113–6117, 6197, 6929, 7045, 7087, 7197–7216, 7350 |
| `material-icons` | 17 | 13 | 353–372, 1728, 1826, 1879, 3503, 3677, 3749–3755, 3869, 4021, 4538, 5098, 5132–5140, 5766 |
| `itemDetailPage` | 22 | 11 | 1600, 1737, 1764, 1993–2033, 2068–2083, 2119–2123, 2218, 2514, 4672, 4969, 7777–7834 |
| `js` | 12 | 11 | 308–320, 1667, 1737, 2289, 2863, 3307, 3651, 5766, 6798, 7136, 7376 |
| `skinHeader` | 20 | 10 | 274, 1667, 4001–4017, 4377–4418, 5964–5968, 6453–6461, 6531–6563, 7029, 7168, 7894 |
| `emby-button` | 14 | 10 | 624–673, 3141, 3275–3282, 3697, 3730, 3836, 3894, 4564, 5274, 5327 |
| `nameContainer` | 29 | 8 | 685, 2225–2248, 2289, 2337–2384, 2421, 2452–2456, 5522–5575, 7777–7834 |
| `detailLogo` | 20 | 8 | 685, 2022–2033, 2068–2083, 2110–2123, 2218–2248, 2289, 2337–2384, 2452 |
| `subtitle` | 19 | 8 | 1993–2003, 2119–2123, 2230, 2289, 2393–2403, 2514, 5583–5616, 7777–7834 |
| `cardBox` | 13 | 8 | 416–446, 477–503, 748, 899–903, 1008, 6923, 7197, 7601 |
| `backdropCard` | 12 | 8 | 966–972, 1104, 1993–2003, 2149, 2218, 2456–2465, 2492, 2796 |
| `parentName` | 25 | 7 | 685, 2230–2248, 2289, 2337–2384, 5528–5575, 5648, 7777–7834 |
| `card-hoverable` | 22 | 7 | 514, 877–972, 6117, 6947, 7087–7126, 7197, 7601 |
| `loginPage` | 20 | 7 | 3829–3836, 5968–6002, 6039–6058, 6092–6117, 6976, 7025, 7339–7366 |
| `listItem` | 19 | 7 | 292, 641, 2469, 4458–4484, 4515–4555, 4600, 7578–7595 |
| `detailPageWrapperContainer` | 17 | 7 | 685, 1568–1578, 2033, 2206–2248, 2289, 2337–2384, 2452 |
| `navMenuOption` | 12 | 7 | 641, 733–743, 4070, 4525, 4555, 4654–4659, 7239–7250 |
| `nowPlayingBar` | 7 | 7 | 308, 3065, 6249, 6992, 7081, 7154, 7541 |
| `emby-tab-button` | 11 | 6 | 641, 695–704, 1090, 6614–6625, 6683–6700, 7906 |
| `paper-icon-button-light` | 11 | 6 | 586–641, 1728, 1826, 3443–3463, 5274, 5411 |
| `sectionTabs` | 11 | 6 | 1090, 1795, 4418, 6433–6438, 6631–6632, 6683–6705 |
| `person` | 8 | 6 | 1993–2018, 2218, 2456, 2501–2510, 3965, 7772 |
| `mainDrawer` | 7 | 6 | 3030, 4035, 4391, 6976–6992, 7226, 7265 |
| `sectionTitle` | 7 | 6 | 1732, 1805–1812, 4270, 5046, 5076, 6034 |
| `btnPlay` | 18 | 5 | 523–547, 586–641, 3759–3808, 3846–3869, 5274 |
| `osdHeader` | 14 | 5 | 1701–1719, 6405–6461, 6531–6563, 7029, 7541 |
| `cardOverlayContainer` | 12 | 5 | 940–972, 1012–1034, 1122, 7541, 7578 |
| `button-link` | 10 | 5 | 641–673, 3016–3025, 3085–3095, 3141, 7740 |
| `verticalSection` | 10 | 5 | 1732, 2688–2693, 4969, 7038, 7376 |
| `cardImageIcon` | 8 | 5 | 408–412, 2456–2465, 2528, 3530, 6197 |
| `headerTop` | 8 | 5 | 2123, 4377–4391, 6428, 6523–6540, 6574–6578 |
| `semiTransparent` | 7 | 5 | 1663, 4001–4017, 5964, 6421–6442, 6478 |
| `portraitCard` | 6 | 5 | 1104, 1188, 1917–1922, 2197, 2796 |
| `raised` | 6 | 5 | 641, 714–725, 3697, 3730, 8136 |
| `appfooter` | 5 | 5 | 308, 2739, 6588, 7070, 7541 |
| `scss` | 5 | 5 | 274, 776, 1034, 3552, 4076 |
| `skinHeader-withBackground` | 5 | 5 | 1663, 4001, 5964, 6405, 6442 |
| `detailImageContainer` | 20 | 4 | 1993–2018, 2137–2218, 2443–2465, 2492–2510 |
| `detailButton` | 14 | 4 | 586–641, 3740–3808, 3869, 5274 |
| `itemName` | 11 | 4 | 685, 2289, 5528–5575, 5666–5683 |
| `backdropImage` | 10 | 4 | 2588–2616, 2643–2647, 6916, 7045–7053 |
| `emby-scroller` | 10 | 4 | 1737, 1775–1781, 7269–7320, 7520–7536 |
| `upNextContainer` | 10 | 4 | 5157–5175, 5201–5227, 6976–6992, 7018 |
| `sectionTitleTextButton` | 9 | 4 | 438, 5029–5037, 5086–5098, 5132–5140 |
| `skip-button` | 9 | 4 | 641, 3809, 5250–5284, 5311–5329 |
| `button-submit` | 8 | 4 | 3829–3836, 3924, 6092–6106, 7663–7678 |
| `cardText-first` | 8 | 4 | 926, 3509–3535, 6178, 7839–7858 |
| `detailRibbon` | 8 | 4 | 1625–1649, 1832, 1917–1929, 7772 |
| `visualCardBox` | 7 | 4 | 416, 838–851, 877–882, 1008 |
| `cardText-secondary` | 6 | 4 | 292, 926, 3535–3539, 7109–7117 |
| `skinHeader-blurred` | 6 | 4 | 5964, 6421–6428, 7168, 7541–7560 |
| `squareCard` | 6 | 4 | 861, 2456, 2492–2510, 6063–6067 |
| `cardText` | 5 | 4 | 926–936, 3535, 7355, 7839 |
| `emby-scroller-container` | 5 | 4 | 1732–1737, 1775, 2676, 7038 |
| `itemsContainer` | 4 | 4 | 748, 1764, 1799, 4969 |
| `itemSelectionPanel` | 9 | 3 | 890–894, 3475, 3503–3546 |
| `emby-checkbox` | 8 | 3 | 3480, 3517–3521, 3570–3605 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3517–3521, 3551–3570, 3600 |
| `pageTitle` | 8 | 3 | 1676–1719, 6453, 6563 |
| `sliderContainer` | 8 | 3 | 2863, 2891–2929, 2966–2973 |
| `backgroundContainer` | 7 | 3 | 2087, 2580, 2621–2639 |
| `headerButton` | 7 | 3 | 561–641, 5274, 6556 |
| `playedIndicator` | 7 | 3 | 776–790, 3633, 7197–7221 |
| `detailSectionContent` | 6 | 3 | 3307, 4754–4764, 4843–4853 |
| `listItemBodyText` | 6 | 3 | 4479–4498, 4538, 7595 |
| `mediaInfoItem` | 6 | 3 | 1836–1879, 4547, 7136 |
| `scrollX` | 6 | 3 | 398, 1737, 1775–1795 |
| `actionSheetContent` | 5 | 3 | 4592–4596, 6976–6992, 7018 |
| `actionSheetMenuItem` | 5 | 3 | 4458–4469, 4515, 7010 |
| `detailPagePrimaryContent` | 5 | 3 | 1638–1654, 2408, 7180 |
| `dialog` | 5 | 3 | 3359–3369, 6976–6992, 7018 |
| `dialog-fullscreen` | 5 | 3 | 3369, 6976–6992, 7018 |
| `editorsChoiceHeroMode` | 5 | 3 | 6798, 7963–7982, 8011 |
| `emby-tab-button-active` | 5 | 3 | 1090, 3905, 6691–6705 |
| `noHomeButtonHeader` | 5 | 3 | 1667, 6453, 6614–6625 |
| `overflowBackdropCard` | 5 | 3 | 966–972, 3513, 6173–6178 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4479–4484, 6286–6292, 6902 |
| `secondary` | 5 | 3 | 292, 4488–4498, 4538 |
| `album` | 4 | 3 | 2218, 2461–2465, 2501 |
| `cardPadder` | 4 | 3 | 412, 1008, 3526–3530 |
| `emby-scrollbuttons` | 4 | 3 | 1817–1822, 7376, 7940 |
| `folder` | 4 | 3 | 1917–1922, 3651, 3713 |
| `formDialogFooter` | 4 | 3 | 3427, 3931, 7612–7636 |
| `infoWrapper` | 4 | 3 | 2176–2181, 2408, 2436 |
| `listItemIcon` | 4 | 3 | 3961–3965, 4600, 4663 |
| `listItemImage` | 4 | 3 | 2773–2778, 4452, 7595 |
| `musicParentName` | 4 | 3 | 1993, 2514, 5648–5657 |
| `programGuideSection` | 4 | 3 | 2469–2484, 4853, 4880 |
| `toast` | 4 | 3 | 5150, 6976–6992, 7018 |
| `cardFooter` | 3 | 3 | 3546, 7087, 7126 |
| `check` | 3 | 3 | 3503, 3749, 4600 |
| `collectionItems` | 3 | 3 | 1764, 4853, 4889 |
| `defaultCardBackground` | 3 | 3 | 3672, 6193, 6292 |
| `endsAt` | 3 | 3 | 1857, 4547, 7136 |
| `formDialogFooterItem` | 3 | 3 | 3427, 3708, 3846 |
| `formDialogHeader` | 3 | 3 | 3931, 7541, 7612 |
| `iconOsd` | 3 | 3 | 5942, 7541, 7612 |
| `live_tv` | 3 | 3 | 1993, 2501, 3965 |
| `mediaInfoOfficialRating` | 3 | 3 | 1857, 4547, 7136 |
| `myPreferencesMenuPage` | 3 | 3 | 381, 4663, 4977 |
| `playerStats` | 3 | 3 | 5942, 7612, 7648 |
| `readOnlyContent` | 3 | 3 | 3973, 6052, 6738 |
| `sectionTitle-cards` | 3 | 3 | 1732, 5046, 5128 |
| `sectionTitleContainer` | 3 | 3 | 1764, 1822, 4889 |
| `splide` | 3 | 3 | 6798, 7914, 7963 |
| `tsx` | 3 | 3 | 1104, 4377, 4422 |
| `itemExternalLinks` | 13 | 2 | 3078–3156, 3307 |
| `checkboxOutline` | 12 | 2 | 3480–3521, 3552–3605 |
| `mdl-slider` | 11 | 2 | 2859, 2914–2989 |
| `itemBackdrop` | 9 | 2 | 1959–2018, 2206 |
| `cardOverlayButton-br` | 8 | 2 | 1020, 1049–1115 |
| `detail-clamp-text` | 7 | 2 | 3243–3269, 3295–3299 |
| `divUsers` | 7 | 2 | 6063–6067, 7339–7366 |
| `homePage` | 7 | 2 | 4377–4418, 6722 |
| `countIndicator` | 6 | 2 | 767–797, 7612–7636 |
| `detailPagePrimaryContainer` | 6 | 2 | 1612–1654, 2408 |
| `detailsGroupItem` | 6 | 2 | 4716, 4787–4824 |
| `headerLeft` | 6 | 2 | 1682–1719, 6833 |
| `itemDetailsGroup` | 6 | 2 | 4771–4808, 4848–4853 |
| `selectionCommandsPanel` | 6 | 2 | 3437–3471, 7541 |
| `trackSelections` | 6 | 2 | 4685–4716, 4848–4853 |
| `withBackdrop` | 6 | 2 | 2580, 2621–2639 |
| `detailSection` | 5 | 2 | 4672–4681, 4833–4853 |
| `emby-textarea` | 5 | 2 | 5416–5435, 5463–5481 |
| `fullSyncIndicator` | 5 | 2 | 767–790, 7612–7636 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3038, 7239–7256 |
| `manualLoginForm` | 5 | 2 | 6034–6078, 6123 |
| `overview-expand` | 5 | 2 | 3275–3299, 4754 |
| `videoIndicator` | 5 | 2 | 3640–3668, 7612 |
| `visualLoginForm` | 5 | 2 | 6034–6078, 6123 |
| `withSectionTabs` | 5 | 2 | 2630–2647, 6428 |
| `alphaPickerButton` | 4 | 2 | 641, 4904–4916 |
| `editorsChoiceHeight-500` | 4 | 2 | 7963–7982, 8011 |
| `emby-input` | 4 | 2 | 5425–5435, 5463–5481 |
| `guideProgramName` | 4 | 2 | 5707–5718, 5761–5766 |
| `mediaSourceIndicator` | 4 | 2 | 767–790, 7612 |
| `play_arrow` | 4 | 2 | 3677–3693, 3869 |
| `programCell` | 4 | 2 | 5698, 5757–5766 |
| `sectionTitleContainer-cards` | 4 | 2 | 5041–5071, 5128 |
| `cardOverlayButton` | 3 | 2 | 1034, 1077–1082 |
| `cardOverlayButtonIcon` | 3 | 2 | 1020–1032, 1115 |
| `castCollapsible` | 3 | 2 | 829, 3521–3530 |
| `detailPageSecondaryContainer` | 3 | 2 | 1633–1658, 1754 |
| `emby-scrollbuttons-button` | 3 | 2 | 1826, 7947–7954 |
| `guestCastContent` | 3 | 2 | 829, 3521–3530 |
| `guide-channelHeaderCell` | 3 | 2 | 641, 5732–5748 |
| `guide-date-tab-button` | 3 | 2 | 641, 3905–3913 |
| `headerUserButton` | 3 | 2 | 561–574, 4981 |
| `noHeaderRight` | 3 | 2 | 1667, 5964–5968 |
| `overview` | 3 | 2 | 3295–3299, 4764 |
| `backdropImageFadeIn` | 2 | 2 | 2723, 7652 |
| `book` | 2 | 2 | 1993, 2501 |
| `btnDeleteImage` | 2 | 2 | 3697, 3919 |
| `cardContent` | 2 | 2 | 829, 861 |
| `cardOverlayButton-hover` | 2 | 2 | 921, 1049 |
| `chevron_right` | 2 | 2 | 5098, 5140 |
| `collapseContent` | 2 | 2 | 3432, 3929 |
| `collectionItemsContainer` | 2 | 2 | 1764, 4893 |
| `content-primary` | 2 | 2 | 4963, 5012 |
| `editorsChoiceContainer` | 2 | 2 | 6798, 7865 |
| `editorsChoiceItemBanner` | 2 | 2 | 6798, 7560 |
| `editorsChoiceItemLogo` | 2 | 2 | 7883, 7982 |
| `editorsChoiceItemOverview` | 2 | 2 | 7865, 7958 |
| `f5f5f5` | 2 | 2 | 5250, 5289 |
| `formDialogFooter-clear` | 2 | 2 | 3427, 3931 |
| `guide-programNameCaret` | 2 | 2 | 292, 5714 |
| `headroom` | 2 | 2 | 6416, 6453 |
| `indicator` | 2 | 2 | 797, 3628 |
| `jellyseerr-card` | 2 | 2 | 7328, 7839 |
| `mc-row` | 2 | 2 | 427, 7452 |
| `navMenuOption-selected` | 2 | 2 | 4668, 7250 |
| `nowPlayingInfoContainer` | 2 | 2 | 3069, 6223 |
| `org` | 2 | 2 | 3105, 3135 |
| `page` | 2 | 2 | 2663, 7038 |
| `paperList` | 2 | 2 | 838, 3942 |
| `playlist` | 2 | 2 | 4474, 6201 |
| `programSecondaryTitle` | 2 | 2 | 292, 5766 |
| `queue` | 2 | 2 | 1993, 2501 |
| `recordingFields` | 2 | 2 | 4708, 4848 |
| `runtime` | 2 | 2 | 6135, 6163 |
| `sidebarHeader` | 2 | 2 | 4057, 7256 |
| `tagline` | 2 | 2 | 2571, 4764 |
| `upNextDialog-title` | 2 | 2 | 5180, 5214 |
| `vertical-list` | 2 | 2 | 1799, 7767 |
| `vertical-wrap` | 2 | 2 | 763, 1764 |
| `videoOsdBottom` | 2 | 2 | 3061, 6396 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3061, 6396 |
| `x` | 2 | 2 | 5631, 7136 |
| `userPreferencesPage` | 12 | 1 | 7663–7747 |
| `xfusionEpisodes` | 10 | 1 | 8111–8164 |
| `checkboxContainer` | 7 | 1 | 3509–3546 |
| `itemProgressBar` | 6 | 1 | 2773–2807 |
| `streaming-lookup-container` | 6 | 1 | 3163–3208 |
| `trackSelectionFieldContainer` | 6 | 1 | 4727–4750 |
| `xfSeason` | 6 | 1 | 8111–8136 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7914–7954 |
| `emby-select-withcolor` | 5 | 1 | 5425–5489 |
| `innerCardFooter` | 5 | 1 | 3322–3351 |
| `chapterCardImageContainer` | 4 | 1 | 3322–3351 |
| `endTimeText` | 4 | 1 | 6135–6163 |
| `overview-controls` | 4 | 1 | 3295–3307 |
| `startTimeText` | 4 | 1 | 6135–6157 |
| `xfEp` | 4 | 1 | 8145–8164 |
| `backgroundProgress` | 3 | 1 | 2784–2796 |
| `button-flat` | 3 | 1 | 3042–3052 |
| `cardIndicators` | 3 | 1 | 3613–3623 |
| `cardOverlayFab-primary` | 3 | 1 | 1012–1034 |
| `com` | 3 | 1 | 3111–3129 |
| `content` | 3 | 1 | 4793–4824 |
| `emby-select` | 3 | 1 | 5425–5446 |
| `fab` | 3 | 1 | 3717–3730 |
| `listChildrenCollapsible` | 3 | 1 | 4838–4853 |
| `mainDetailButtons` | 3 | 1 | 3869–3882 |
| `mdl-slider-background-flex` | 3 | 1 | 2883–2896 |
| `mediaInfoCriticRating` | 3 | 1 | 1898–1907 |
| `nextUpSection` | 3 | 1 | 4833–4853 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6187–6197 |
| `playbackProgress` | 3 | 1 | 2784–2796 |
| `serverInfo` | 3 | 1 | 3946–3955 |
| `transcodingProgress` | 3 | 1 | 2784–2796 |
