# Index des composants — ElegantFin Cinema Edition v1.6.1

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.1.css` — 7926 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 38 | 15 | 387–475, 713, 823, 1488–1508, 2038–2071, 2098–2102, 2339–2357, 2393, 6673, 6703–6713, 6849, 6925–6944, 7054–7073, 7112–7119, 7276 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 773–813, 839–878, 2357, 3424, 3546, 3620, 5737, 6687–6713, 6786, 6925, 7081–7119, 7718 |
| `cardImageContainer` | 21 | 13 | 398, 458, 791, 819–848, 878, 936–961, 5887–5891, 5971, 6679, 6786, 6823, 6925–6944, 7103 |
| `material-icons` | 17 | 12 | 324–343, 1665, 1758, 1811, 3381, 3620–3626, 3745, 3882, 4367, 4905, 4935–4954, 5573 |
| `js` | 12 | 11 | 285–297, 1608, 1674, 2190, 2752, 3185, 3529, 5573, 6528, 6868, 7129 |
| `skinHeader` | 20 | 10 | 260, 1608, 3864–3878, 4209–4247, 5745–5749, 6212–6220, 6286–6318, 6770, 6900, 7658 |
| `itemDetailPage` | 22 | 9 | 1541, 1674–1696, 1920–1994, 2023–2027, 2119, 2406, 4492, 4783, 7547–7598 |
| `emby-button` | 12 | 9 | 579, 606–638, 3153–3160, 3568, 3601, 3703, 4393, 5088, 5140 |
| `nameContainer` | 29 | 8 | 650, 2126–2149, 2190, 2229–2276, 2313, 2344–2348, 5333–5386, 7547–7598 |
| `subtitle` | 19 | 8 | 1920–1930, 2023–2027, 2131, 2190, 2285–2295, 2406, 5394–5427, 7547–7598 |
| `backdropCard` | 12 | 8 | 923–929, 1055, 1920–1930, 2050, 2119, 2348–2357, 2384, 2691 |
| `parentName` | 25 | 7 | 650, 2131–2149, 2190, 2229–2276, 5339–5386, 5455, 7547–7598 |
| `card-hoverable` | 22 | 7 | 475, 839–929, 5891, 6697, 6823–6858, 6925, 7337 |
| `loginPage` | 21 | 7 | 3696–3713, 5749–5776, 5813–5832, 5866–5891, 6720, 6766, 7092–7119 |
| `btnPlay` | 19 | 7 | 484–504, 543–579, 606, 3630–3675, 3722–3745, 5088, 7411–7416 |
| `detailPageWrapperContainer` | 17 | 7 | 650, 1519–1529, 1958, 2107–2149, 2190, 2229–2276, 2344 |
| `cardBox` | 12 | 7 | 387–464, 713, 861, 966, 6673, 6925, 7337 |
| `navMenuOption` | 12 | 7 | 606, 698–708, 3924, 4354, 4384, 4474–4479, 6999–7010 |
| `paper-icon-button-light` | 11 | 7 | 543–579, 606, 1665, 1758, 3321–3341, 5088, 5224 |
| `nowPlayingBar` | 7 | 7 | 285, 2952, 6023, 6736, 6817, 6886, 7281 |
| `detailLogo` | 20 | 6 | 650, 1947–2027, 2119–2149, 2190, 2229–2276, 2344 |
| `listItem` | 18 | 6 | 269, 606, 2361, 4287–4313, 4344–4384, 7314–7331 |
| `detailButton` | 15 | 6 | 543–579, 606, 3611–3675, 3745, 5088, 7411–7416 |
| `emby-tab-button` | 11 | 6 | 606, 660–669, 1041, 6359–6370, 6420–6437, 7670 |
| `verticalSection` | 11 | 6 | 1669, 2576–2581, 4783, 6567, 6779, 7129 |
| `sectionTabs` | 10 | 6 | 1041, 1727, 4247, 6192–6197, 6376, 6420–6442 |
| `person` | 8 | 6 | 1920–1943, 2119, 2348, 2393–2402, 3828, 7542 |
| `mainDrawer` | 7 | 6 | 2917, 3892, 4222, 6720–6736, 6986, 7025 |
| `sectionTitle` | 7 | 6 | 1669, 1737–1744, 4105, 4856, 4883, 5808 |
| `osdHeader` | 14 | 5 | 1642–1656, 6164–6220, 6286–6318, 6770, 7281 |
| `cardOverlayContainer` | 12 | 5 | 897–929, 970–990, 1073, 7281, 7314 |
| `cardImageIcon` | 8 | 5 | 379–383, 2348–2357, 2416, 3408, 5971 |
| `headerTop` | 8 | 5 | 2027, 4209–4222, 6187, 6278–6295, 6329–6333 |
| `semiTransparent` | 7 | 5 | 1604, 3864–3878, 5745, 6180–6201, 6237 |
| `portraitCard` | 6 | 5 | 1055, 1139, 1849–1854, 2098, 2691 |
| `raised` | 6 | 5 | 606, 679–690, 3568, 3601, 7888 |
| `skinHeader-withBackground` | 5 | 5 | 1604, 3864, 5745, 6164, 6201 |
| `detailImageContainer` | 20 | 4 | 1920–1943, 2038–2119, 2335–2357, 2384–2402 |
| `backdropImage` | 10 | 4 | 2476–2504, 2531–2535, 6666, 6786–6794 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4839–4847, 4893–4905, 4935–4954 |
| `button-link` | 9 | 4 | 606–638, 2903–2912, 2972–2982, 7510 |
| `button-submit` | 9 | 4 | 3696–3713, 3789, 5866–5880, 7433–7448 |
| `emby-scroller` | 9 | 4 | 1674, 1707–1713, 7029–7073, 7264–7276 |
| `skip-button` | 9 | 4 | 606, 3676, 5064–5098, 5124–5142 |
| `cardText-first` | 8 | 4 | 883, 3387–3413, 5952, 7603–7622 |
| `detailRibbon` | 8 | 4 | 1566–1590, 1764, 1849–1861, 7542 |
| `mediaInfoItem` | 8 | 4 | 1768–1811, 4376, 6868, 7400–7406 |
| `headerButton` | 7 | 4 | 518–579, 606, 5088, 6311 |
| `playedIndicator` | 7 | 4 | 741–752, 3511, 6925–6944, 6981 |
| `visualCardBox` | 7 | 4 | 387, 800–813, 839–844, 966 |
| `cardText-secondary` | 6 | 4 | 269, 883, 3413–3417, 6841–6849 |
| `skinHeader-blurred` | 6 | 4 | 5745, 6180–6187, 6900, 7281–7300 |
| `squareCard` | 6 | 4 | 823, 2348, 2384–2402, 5837–5841 |
| `cardText` | 5 | 4 | 883–893, 3413, 7108, 7603 |
| `emby-scroller-container` | 5 | 4 | 1669–1674, 1707, 2564, 6779 |
| `endsAt` | 5 | 4 | 1789, 4376, 6868, 7400–7406 |
| `appfooter` | 4 | 4 | 285, 2634, 6806, 7281 |
| `itemsContainer` | 4 | 4 | 713, 1696, 1731, 4783 |
| `mediaInfoOfficialRating` | 4 | 4 | 1789, 4376, 6868, 7400 |
| `itemName` | 10 | 3 | 650, 5339–5386, 5473–5490 |
| `upNextContainer` | 10 | 3 | 4971–4989, 5015–5041, 6720–6759 |
| `itemSelectionPanel` | 9 | 3 | 852–856, 3353, 3381–3424 |
| `editorsChoiceHeroMode` | 8 | 3 | 6528–6567, 7718–7734, 7763 |
| `emby-checkbox` | 8 | 3 | 3358, 3395–3399, 3448–3483 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3395–3399, 3429–3448, 3478 |
| `pageTitle` | 8 | 3 | 1617–1656, 6212, 6318 |
| `sliderContainer` | 8 | 3 | 2752, 2778–2816, 2853–2860 |
| `backgroundContainer` | 7 | 3 | 1998, 2468, 2509–2527 |
| `detailSectionContent` | 6 | 3 | 3185, 4574–4584, 4660–4670 |
| `listItemBodyText` | 6 | 3 | 4308–4327, 4367, 7331 |
| `scrollX` | 6 | 3 | 369, 1674, 1707–1727 |
| `actionSheetMenuItem` | 5 | 3 | 4287–4298, 4344, 6751 |
| `detailPagePrimaryContent` | 5 | 3 | 1579–1595, 2300, 6908 |
| `emby-tab-button-active` | 5 | 3 | 1041, 3770, 6428–6442 |
| `noHomeButtonHeader` | 5 | 3 | 1608, 6212, 6359–6370 |
| `overflowBackdropCard` | 5 | 3 | 923–929, 3391, 5947–5952 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4308–4313, 6060–6066, 6652 |
| `secondary` | 5 | 3 | 269, 4317–4327, 4367 |
| `album` | 4 | 3 | 2119, 2353–2357, 2393 |
| `cardPadder` | 4 | 3 | 383, 966, 3404–3408 |
| `folder` | 4 | 3 | 1849–1854, 3529, 3584 |
| `formDialogFooter` | 4 | 3 | 3305, 3795, 7348–7372 |
| `infoWrapper` | 4 | 3 | 2077–2082, 2300, 2328 |
| `listItemImage` | 4 | 3 | 2668–2673, 4281, 7331 |
| `musicParentName` | 4 | 3 | 1920, 2406, 5455–5464 |
| `programGuideSection` | 4 | 3 | 2361–2376, 4670, 4697 |
| `cardFooter` | 3 | 3 | 3424, 6823, 6858 |
| `collectionItems` | 3 | 3 | 1696, 4670, 4706 |
| `defaultCardBackground` | 3 | 3 | 3546, 5967, 6066 |
| `editorsChoiceContainer` | 3 | 3 | 6528, 6567, 7629 |
| `editorsChoiceItemBanner` | 3 | 3 | 6528, 6561, 7300 |
| `formDialogFooterItem` | 3 | 3 | 3305, 3579, 3722 |
| `formDialogHeader` | 3 | 3 | 3795, 7281, 7348 |
| `iconOsd` | 3 | 3 | 5723, 7281, 7348 |
| `live_tv` | 3 | 3 | 1920, 2393, 3828 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4483, 4791 |
| `playerStats` | 3 | 3 | 5723, 7348, 7384 |
| `readOnlyContent` | 3 | 3 | 3836, 5826, 6468 |
| `sectionTitle-cards` | 3 | 3 | 1669, 4856, 4942 |
| `sectionTitleContainer` | 3 | 3 | 1696, 1754, 4706 |
| `splide` | 3 | 3 | 6528, 7678, 7718 |
| `tsx` | 3 | 3 | 1055, 4209, 4251 |
| `itemExternalLinks` | 13 | 2 | 2965–3040, 3185 |
| `checkboxOutline` | 12 | 2 | 3358–3399, 3430–3483 |
| `mdl-slider` | 11 | 2 | 2748, 2801–2876 |
| `itemBackdrop` | 9 | 2 | 1891–1943, 2107 |
| `detail-clamp-text` | 7 | 2 | 3120–3147, 3173–3177 |
| `divUsers` | 7 | 2 | 5837–5841, 7092–7119 |
| `homePage` | 7 | 2 | 4209–4247, 6459 |
| `countIndicator` | 6 | 2 | 732–759, 7348–7372 |
| `detailPagePrimaryContainer` | 6 | 2 | 1553–1595, 2300 |
| `detailsGroupItem` | 6 | 2 | 4536, 4607–4641 |
| `headerLeft` | 6 | 2 | 1623–1656, 6583 |
| `itemDetailsGroup` | 6 | 2 | 4591–4625, 4665–4670 |
| `selectionCommandsPanel` | 6 | 2 | 3315–3349, 7281 |
| `trackSelections` | 6 | 2 | 4505–4536, 4665–4670 |
| `withBackdrop` | 6 | 2 | 2468, 2509–2527 |
| `actionSheetContent` | 5 | 2 | 4421–4425, 6720–6759 |
| `detailSection` | 5 | 2 | 4492–4501, 4650–4670 |
| `dialog` | 5 | 2 | 3237–3247, 6720–6759 |
| `dialog-fullscreen` | 5 | 2 | 3247, 6720–6759 |
| `emby-textarea` | 5 | 2 | 5229–5248, 5274–5292 |
| `fullSyncIndicator` | 5 | 2 | 732–752, 7348–7372 |
| `mainDetailButtons` | 5 | 2 | 3745–3758, 7411–7416 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2925, 6999–7016 |
| `manualLoginForm` | 5 | 2 | 5808–5852, 5897 |
| `overview-expand` | 5 | 2 | 3153–3177, 4574 |
| `videoIndicator` | 5 | 2 | 3518–3542, 7348 |
| `visualLoginForm` | 5 | 2 | 5808–5852, 5897 |
| `withSectionTabs` | 5 | 2 | 2518–2535, 6187 |
| `alphaPickerButton` | 4 | 2 | 606, 4721–4733 |
| `editorsChoiceHeight-500` | 4 | 2 | 7718–7734, 7763 |
| `emby-input` | 4 | 2 | 5238–5248, 5274–5292 |
| `guideProgramName` | 4 | 2 | 5514–5525, 5568–5573 |
| `mediaSourceIndicator` | 4 | 2 | 732–752, 7348 |
| `play_arrow` | 4 | 2 | 3551–3564, 3745 |
| `programCell` | 4 | 2 | 5505, 5564–5573 |
| `sectionTitleContainer-cards` | 4 | 2 | 4851–4878, 4942 |
| `toast` | 4 | 2 | 4964, 6720–6759 |
| `cardOverlayButtonIcon` | 3 | 2 | 978–990, 1066 |
| `castCollapsible` | 3 | 2 | 791, 3399–3408 |
| `chevron_right` | 3 | 2 | 4905, 4935–4954 |
| `detailPageSecondaryContainer` | 3 | 2 | 1574–1599, 1686 |
| `emby-scrollbuttons` | 3 | 2 | 1749–1754, 7695 |
| `emby-scrollbuttons-button` | 3 | 2 | 1758, 7702–7709 |
| `guestCastContent` | 3 | 2 | 791, 3399–3408 |
| `guide-channelHeaderCell` | 3 | 2 | 606, 5539–5555 |
| `guide-date-tab-button` | 3 | 2 | 606, 3770–3778 |
| `headerUserButton` | 3 | 2 | 518–531, 4795 |
| `itemMiscInfo` | 3 | 2 | 3195, 7400–7406 |
| `listItemIcon` | 3 | 2 | 3824–3828, 4483 |
| `noHeaderRight` | 3 | 2 | 1608, 5745–5749 |
| `overview` | 3 | 2 | 3173–3177, 4584 |
| `backdropImageFadeIn` | 2 | 2 | 2611, 7388 |
| `book` | 2 | 2 | 1920, 2393 |
| `btnDeleteImage` | 2 | 2 | 3568, 3784 |
| `cardContent` | 2 | 2 | 791, 823 |
| `cardOverlayButton-hover` | 2 | 2 | 878, 1000 |
| `check` | 2 | 2 | 3381, 3620 |
| `collapseContent` | 2 | 2 | 3310, 3794 |
| `collectionItemsContainer` | 2 | 2 | 1696, 4710 |
| `editorsChoiceItemLogo` | 2 | 2 | 7647, 7734 |
| `editorsChoiceItemOverview` | 2 | 2 | 7629, 7713 |
| `formDialogFooter-clear` | 2 | 2 | 3305, 3795 |
| `guide-programNameCaret` | 2 | 2 | 269, 5521 |
| `headroom` | 2 | 2 | 6175, 6212 |
| `indicator` | 2 | 2 | 759, 3506 |
| `jellyseerr-card` | 2 | 2 | 7081, 7603 |
| `mc-row` | 2 | 2 | 398, 7199 |
| `navMenuOption-selected` | 2 | 2 | 4488, 7010 |
| `nowPlayingInfoContainer` | 2 | 2 | 2956, 5997 |
| `org` | 2 | 2 | 2992, 3022 |
| `page` | 2 | 2 | 2551, 6779 |
| `paperList` | 2 | 2 | 800, 3805 |
| `playlist` | 2 | 2 | 4303, 5975 |
| `programSecondaryTitle` | 2 | 2 | 269, 5573 |
| `queue` | 2 | 2 | 1920, 2393 |
| `reactRoot` | 2 | 2 | 5749, 6589 |
| `recordingFields` | 2 | 2 | 4528, 4665 |
| `runtime` | 2 | 2 | 5909, 5937 |
| `scss` | 2 | 2 | 3430, 3930 |
| `sidebarHeader` | 2 | 2 | 3911, 7016 |
| `tagline` | 2 | 2 | 2459, 4584 |
| `upNextDialog-title` | 2 | 2 | 4994, 5028 |
| `vertical-list` | 2 | 2 | 1731, 7537 |
| `vertical-wrap` | 2 | 2 | 728, 1696 |
| `videoOsdBottom` | 2 | 2 | 2948, 6155 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2948, 6155 |
| `userPreferencesPage` | 12 | 1 | 7433–7517 |
| `xfusionEpisodes` | 10 | 1 | 7863–7916 |
| `cardOverlayButton-br` | 8 | 1 | 978–1066 |
| `checkboxContainer` | 7 | 1 | 3387–3424 |
| `streaming-lookup-container` | 6 | 1 | 3047–3089 |
| `trackSelectionFieldContainer` | 6 | 1 | 4547–4570 |
| `xfSeason` | 6 | 1 | 7863–7888 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7678–7709 |
| `emby-select-withcolor` | 5 | 1 | 5238–5300 |
| `innerCardFooter` | 5 | 1 | 3200–3229 |
| `itemProgressBar` | 5 | 1 | 2668–2691 |
| `chapterCardImageContainer` | 4 | 1 | 3200–3229 |
| `endTimeText` | 4 | 1 | 5909–5937 |
| `overview-controls` | 4 | 1 | 3173–3185 |
| `startTimeText` | 4 | 1 | 5909–5931 |
| `unairedIndicator` | 4 | 1 | 6949–6970 |
| `xfEp` | 4 | 1 | 7897–7916 |
| `backgroundProgress` | 3 | 1 | 2679–2691 |
| `button-flat` | 3 | 1 | 2929–2939 |
| `cardIndicators` | 3 | 1 | 3491–3501 |
| `cardOverlayFab-primary` | 3 | 1 | 970–990 |
| `com` | 3 | 1 | 2998–3016 |
| `content` | 3 | 1 | 4613–4641 |
| `emby-select` | 3 | 1 | 5238–5258 |
| `fab` | 3 | 1 | 3588–3601 |
| `listChildrenCollapsible` | 3 | 1 | 4655–4670 |
| `mdl-slider-background-flex` | 3 | 1 | 2770–2783 |
| `mediaInfoCriticRating` | 3 | 1 | 1830–1839 |
| `missingIndicator` | 3 | 1 | 6949–6966 |
| `nextUpSection` | 3 | 1 | 4650–4670 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5961–5971 |
| `playbackProgress` | 3 | 1 | 2679–2691 |
| `serverInfo` | 3 | 1 | 3809–3818 |
| `transcodingProgress` | 3 | 1 | 2679–2691 |
