# Index des composants — ElegantFin Cinema Edition v1.5.21

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.21.css` — 7837 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 15 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2328–2346, 2382, 6643, 6673–6683, 6819, 6895–6914, 6992–7018, 7057–7064, 7221 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2346, 3405, 3527, 3601, 5728, 6657–6683, 6756, 6895, 7026–7064, 7629 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5877–5881, 5961, 6649, 6756, 6793, 6895–6914, 7048 |
| `material-icons` | 16 | 12 | 324–343, 1654, 1747, 1800, 3362, 3601–3607, 3721, 3869, 4349, 4891, 4925–4933, 5552 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2179, 2734, 3166, 3510, 5552, 6518, 6838, 7074 |
| `skinHeader` | 20 | 10 | 260, 1597, 3851–3865, 4191–4229, 5736–5740, 6202–6210, 6276–6308, 6740, 6870, 7569 |
| `itemDetailPage` | 22 | 9 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108, 2395, 4474, 4765, 7458–7509 |
| `emby-button` | 13 | 9 | 579–628, 3134–3141, 3549, 3582, 3688, 3746, 4375, 5067, 5119 |
| `nameContainer` | 29 | 8 | 640, 2115–2138, 2179, 2218–2265, 2302, 2333–2337, 5312–5365, 7458–7509 |
| `subtitle` | 19 | 8 | 1909–1919, 2012–2016, 2120, 2179, 2274–2284, 2395, 5373–5406, 7458–7509 |
| `backdropCard` | 12 | 8 | 913–919, 1044, 1909–1919, 2039, 2108, 2337–2346, 2373, 2673 |
| `parentName` | 25 | 7 | 640, 2120–2138, 2179, 2218–2265, 5318–5365, 5434, 7458–7509 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5881, 6667, 6793–6828, 6895, 7282 |
| `loginPage` | 20 | 7 | 3681–3688, 5740–5766, 5803–5822, 5856–5881, 6690, 6736, 7037–7064 |
| `detailPageWrapperContainer` | 17 | 7 | 640, 1508–1518, 1947, 2096–2138, 2179, 2218–2265, 2333 |
| `cardBox` | 12 | 7 | 387–464, 703, 851, 955, 6643, 6895, 7282 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3911, 4336, 4366, 4456–4461, 6937–6948 |
| `nowPlayingBar` | 7 | 7 | 285, 2934, 6013, 6706, 6787, 6856, 7226 |
| `detailLogo` | 20 | 6 | 640, 1936–2016, 2108–2138, 2179, 2218–2265, 2333 |
| `listItem` | 18 | 6 | 269, 596, 2350, 4269–4295, 4326–4366, 7259–7276 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6349–6360, 6410–6427, 7581 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3302–3322, 5067, 5203 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4229, 6182–6187, 6366, 6410–6432 |
| `person` | 8 | 6 | 1909–1932, 2108, 2337, 2382–2391, 3815, 7453 |
| `mainDrawer` | 7 | 6 | 2899, 3879, 4204, 6690–6706, 6924, 6963 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4087, 4842, 4869, 5798 |
| `btnPlay` | 18 | 5 | 484–504, 543–596, 3611–3660, 3698–3721, 5067 |
| `osdHeader` | 14 | 5 | 1631–1645, 6154–6210, 6276–6308, 6740, 7226 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7226, 7259 |
| `verticalSection` | 10 | 5 | 1658, 2565–2570, 4765, 6749, 7074 |
| `cardImageIcon` | 8 | 5 | 379–383, 2337–2346, 2405, 3389, 5961 |
| `headerTop` | 8 | 5 | 2016, 4191–4204, 6177, 6268–6285, 6319–6323 |
| `semiTransparent` | 7 | 5 | 1593, 3851–3865, 5736, 6170–6191, 6227 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2673 |
| `raised` | 6 | 5 | 596, 669–680, 3549, 3582, 7799 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3851, 5736, 6154, 6191 |
| `detailImageContainer` | 20 | 4 | 1909–1932, 2027–2108, 2324–2346, 2373–2391 |
| `detailButton` | 14 | 4 | 543–596, 3592–3660, 3721, 5067 |
| `backdropImage` | 10 | 4 | 2465–2493, 2520–2524, 6636, 6756–6764 |
| `emby-scroller` | 10 | 4 | 1663, 1696–1702, 6967–7018, 7209–7221 |
| `button-link` | 9 | 4 | 596–628, 2885–2894, 2954–2964, 7421 |
| `sectionTitleTextButton` | 9 | 4 | 409, 4825–4833, 4879–4891, 4925–4933 |
| `skip-button` | 9 | 4 | 596, 3661, 5043–5077, 5103–5121 |
| `button-submit` | 8 | 4 | 3681–3688, 3776, 5856–5870, 7344–7359 |
| `cardText-first` | 8 | 4 | 873, 3368–3394, 5942, 7514–7533 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7453 |
| `visualCardBox` | 7 | 4 | 387, 790–803, 829–834, 955 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3394–3398, 6811–6819 |
| `skinHeader-blurred` | 6 | 4 | 5736, 6170–6177, 6870, 7226–7245 |
| `squareCard` | 6 | 4 | 813, 2337, 2373–2391, 5827–5831 |
| `cardText` | 5 | 4 | 873–883, 3394, 7053, 7514 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2553, 6749 |
| `appfooter` | 4 | 4 | 285, 2616, 6776, 7226 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4765 |
| `itemName` | 10 | 3 | 640, 5318–5365, 5452–5469 |
| `upNextContainer` | 10 | 3 | 4950–4968, 4994–5020, 6690–6729 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3334, 3362–3405 |
| `emby-checkbox` | 8 | 3 | 3339, 3376–3380, 3429–3464 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3376–3380, 3410–3429, 3459 |
| `pageTitle` | 8 | 3 | 1606–1645, 6202, 6308 |
| `sliderContainer` | 8 | 3 | 2734, 2760–2798, 2835–2842 |
| `backgroundContainer` | 7 | 3 | 1987, 2457, 2498–2516 |
| `headerButton` | 7 | 3 | 518–596, 5067, 6301 |
| `playedIndicator` | 7 | 3 | 731–742, 3492, 6895–6919 |
| `detailSectionContent` | 6 | 3 | 3166, 4556–4566, 4642–4652 |
| `listItemBodyText` | 6 | 3 | 4290–4309, 4349, 7276 |
| `mediaInfoItem` | 6 | 3 | 1757–1800, 4358, 6838 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4269–4280, 4326, 6721 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2289, 6878 |
| `editorsChoiceHeroMode` | 5 | 3 | 6518, 7629–7645, 7674 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3757, 6418–6432 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6202, 6349–6360 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3372, 5937–5942 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4290–4295, 6050–6056, 6622 |
| `secondary` | 5 | 3 | 269, 4299–4309, 4349 |
| `album` | 4 | 3 | 2108, 2342–2346, 2382 |
| `cardPadder` | 4 | 3 | 383, 955, 3385–3389 |
| `folder` | 4 | 3 | 1838–1843, 3510, 3565 |
| `formDialogFooter` | 4 | 3 | 3286, 3782, 7293–7317 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2289, 2317 |
| `listItemImage` | 4 | 3 | 2650–2655, 4263, 7276 |
| `musicParentName` | 4 | 3 | 1909, 2395, 5434–5443 |
| `programGuideSection` | 4 | 3 | 2350–2365, 4652, 4679 |
| `cardFooter` | 3 | 3 | 3405, 6793, 6828 |
| `collectionItems` | 3 | 3 | 1685, 4652, 4688 |
| `defaultCardBackground` | 3 | 3 | 3527, 5957, 6056 |
| `endsAt` | 3 | 3 | 1778, 4358, 6838 |
| `formDialogFooterItem` | 3 | 3 | 3286, 3560, 3698 |
| `formDialogHeader` | 3 | 3 | 3782, 7226, 7293 |
| `iconOsd` | 3 | 3 | 5714, 7226, 7293 |
| `live_tv` | 3 | 3 | 1909, 2382, 3815 |
| `mediaInfoOfficialRating` | 3 | 3 | 1778, 4358, 6838 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4465, 4773 |
| `playerStats` | 3 | 3 | 5714, 7293, 7329 |
| `readOnlyContent` | 3 | 3 | 3823, 5816, 6458 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4842, 4921 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4688 |
| `splide` | 3 | 3 | 6518, 7589, 7629 |
| `tsx` | 3 | 3 | 1044, 4191, 4233 |
| `itemExternalLinks` | 13 | 2 | 2947–3022, 3166 |
| `checkboxOutline` | 12 | 2 | 3339–3380, 3411–3464 |
| `mdl-slider` | 11 | 2 | 2730, 2783–2858 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `detail-clamp-text` | 7 | 2 | 3102–3128, 3154–3158 |
| `divUsers` | 7 | 2 | 5827–5831, 7037–7064 |
| `homePage` | 7 | 2 | 4191–4229, 6449 |
| `countIndicator` | 6 | 2 | 722–749, 7293–7317 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2289 |
| `detailsGroupItem` | 6 | 2 | 4518, 4589–4623 |
| `headerLeft` | 6 | 2 | 1612–1645, 6553 |
| `itemDetailsGroup` | 6 | 2 | 4573–4607, 4647–4652 |
| `selectionCommandsPanel` | 6 | 2 | 3296–3330, 7226 |
| `trackSelections` | 6 | 2 | 4487–4518, 4647–4652 |
| `withBackdrop` | 6 | 2 | 2457, 2498–2516 |
| `actionSheetContent` | 5 | 2 | 4403–4407, 6690–6729 |
| `detailSection` | 5 | 2 | 4474–4483, 4632–4652 |
| `dialog` | 5 | 2 | 3218–3228, 6690–6729 |
| `dialog-fullscreen` | 5 | 2 | 3228, 6690–6729 |
| `emby-textarea` | 5 | 2 | 5208–5227, 5253–5271 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7293–7317 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2907, 6937–6954 |
| `manualLoginForm` | 5 | 2 | 5798–5842, 5887 |
| `overview-expand` | 5 | 2 | 3134–3158, 4556 |
| `videoIndicator` | 5 | 2 | 3499–3523, 7293 |
| `visualLoginForm` | 5 | 2 | 5798–5842, 5887 |
| `withSectionTabs` | 5 | 2 | 2507–2524, 6177 |
| `alphaPickerButton` | 4 | 2 | 596, 4703–4715 |
| `editorsChoiceHeight-500` | 4 | 2 | 7629–7645, 7674 |
| `emby-input` | 4 | 2 | 5217–5227, 5253–5271 |
| `guideProgramName` | 4 | 2 | 5493–5504, 5547–5552 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7293 |
| `play_arrow` | 4 | 2 | 3532–3545, 3721 |
| `programCell` | 4 | 2 | 5484, 5543–5552 |
| `sectionTitleContainer-cards` | 4 | 2 | 4837–4864, 4921 |
| `toast` | 4 | 2 | 4943, 6690–6729 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3380–3389 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7606 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7613–7620 |
| `guestCastContent` | 3 | 2 | 781, 3380–3389 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5518–5534 |
| `guide-date-tab-button` | 3 | 2 | 596, 3757–3765 |
| `headerUserButton` | 3 | 2 | 518–531, 4777 |
| `listItemIcon` | 3 | 2 | 3811–3815, 4465 |
| `noHeaderRight` | 3 | 2 | 1597, 5736–5740 |
| `overview` | 3 | 2 | 3154–3158, 4566 |
| `backdropImageFadeIn` | 2 | 2 | 2600, 7333 |
| `book` | 2 | 2 | 1909, 2382 |
| `btnDeleteImage` | 2 | 2 | 3549, 3771 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3362, 3601 |
| `chevron_right` | 2 | 2 | 4891, 4933 |
| `collapseContent` | 2 | 2 | 3291, 3781 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4692 |
| `content-primary` | 2 | 2 | 4759, 4808 |
| `editorsChoiceContainer` | 2 | 2 | 6518, 7540 |
| `editorsChoiceItemBanner` | 2 | 2 | 6518, 7245 |
| `editorsChoiceItemLogo` | 2 | 2 | 7558, 7645 |
| `editorsChoiceItemOverview` | 2 | 2 | 7540, 7624 |
| `formDialogFooter-clear` | 2 | 2 | 3286, 3782 |
| `guide-programNameCaret` | 2 | 2 | 269, 5500 |
| `headroom` | 2 | 2 | 6165, 6202 |
| `indicator` | 2 | 2 | 749, 3487 |
| `jellyseerr-card` | 2 | 2 | 7026, 7514 |
| `mc-row` | 2 | 2 | 398, 7144 |
| `navMenuOption-selected` | 2 | 2 | 4470, 6948 |
| `nowPlayingInfoContainer` | 2 | 2 | 2938, 5987 |
| `org` | 2 | 2 | 2974, 3004 |
| `page` | 2 | 2 | 2540, 6749 |
| `paperList` | 2 | 2 | 790, 3792 |
| `playlist` | 2 | 2 | 4285, 5965 |
| `programSecondaryTitle` | 2 | 2 | 269, 5552 |
| `queue` | 2 | 2 | 1909, 2382 |
| `recordingFields` | 2 | 2 | 4510, 4647 |
| `runtime` | 2 | 2 | 5899, 5927 |
| `scss` | 2 | 2 | 3411, 3917 |
| `sidebarHeader` | 2 | 2 | 3898, 6954 |
| `tagline` | 2 | 2 | 2448, 4566 |
| `upNextDialog-title` | 2 | 2 | 4973, 5007 |
| `vertical-list` | 2 | 2 | 1720, 7448 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2930, 6145 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2930, 6145 |
| `userPreferencesPage` | 12 | 1 | 7344–7428 |
| `xfusionEpisodes` | 10 | 1 | 7774–7827 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3368–3405 |
| `streaming-lookup-container` | 6 | 1 | 3029–3071 |
| `trackSelectionFieldContainer` | 6 | 1 | 4529–4552 |
| `xfSeason` | 6 | 1 | 7774–7799 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7589–7620 |
| `emby-select-withcolor` | 5 | 1 | 5217–5279 |
| `innerCardFooter` | 5 | 1 | 3181–3210 |
| `itemProgressBar` | 5 | 1 | 2650–2673 |
| `chapterCardImageContainer` | 4 | 1 | 3181–3210 |
| `endTimeText` | 4 | 1 | 5899–5927 |
| `overview-controls` | 4 | 1 | 3154–3166 |
| `startTimeText` | 4 | 1 | 5899–5921 |
| `xfEp` | 4 | 1 | 7808–7827 |
| `backgroundProgress` | 3 | 1 | 2661–2673 |
| `button-flat` | 3 | 1 | 2911–2921 |
| `cardIndicators` | 3 | 1 | 3472–3482 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 2980–2998 |
| `content` | 3 | 1 | 4595–4623 |
| `emby-select` | 3 | 1 | 5217–5237 |
| `fab` | 3 | 1 | 3569–3582 |
| `listChildrenCollapsible` | 3 | 1 | 4637–4652 |
| `mainDetailButtons` | 3 | 1 | 3721–3734 |
| `mdl-slider-background-flex` | 3 | 1 | 2752–2765 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `nextUpSection` | 3 | 1 | 4632–4652 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5951–5961 |
| `playbackProgress` | 3 | 1 | 2661–2673 |
| `serverInfo` | 3 | 1 | 3796–3805 |
| `transcodingProgress` | 3 | 1 | 2661–2673 |
