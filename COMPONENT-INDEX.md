# Index des composants — ElegantFin Cinema Edition v1.5.22

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.22.css` — 7942 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 38 | 15 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2328–2346, 2382, 6672, 6702–6712, 6848, 6924–6943, 7070–7089, 7128–7135, 7292 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2346, 3413, 3535, 3609, 5757, 6686–6712, 6785, 6924, 7097–7135, 7734 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5906–5910, 5990, 6678, 6785, 6822, 6924–6943, 7119 |
| `material-icons` | 17 | 12 | 324–343, 1654, 1747, 1800, 3370, 3609–3615, 3738, 3886, 4371, 4913, 4943–4962, 5581 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2179, 2741, 3174, 3518, 5581, 6547, 6867, 7145 |
| `skinHeader` | 20 | 10 | 260, 1597, 3868–3882, 4213–4251, 5765–5769, 6231–6239, 6305–6337, 6769, 6899, 7674 |
| `itemDetailPage` | 22 | 9 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108, 2395, 4496, 4787, 7563–7614 |
| `emby-button` | 13 | 9 | 579–628, 3142–3149, 3557, 3590, 3696, 3763, 4397, 5096, 5148 |
| `nameContainer` | 29 | 8 | 640, 2115–2138, 2179, 2218–2265, 2302, 2333–2337, 5341–5394, 7563–7614 |
| `subtitle` | 19 | 8 | 1909–1919, 2012–2016, 2120, 2179, 2274–2284, 2395, 5402–5435, 7563–7614 |
| `backdropCard` | 12 | 8 | 913–919, 1044, 1909–1919, 2039, 2108, 2337–2346, 2373, 2680 |
| `parentName` | 25 | 7 | 640, 2120–2138, 2179, 2218–2265, 5347–5394, 5463, 7563–7614 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5910, 6696, 6822–6857, 6924, 7353 |
| `loginPage` | 21 | 7 | 3689–3706, 5769–5795, 5832–5851, 5885–5910, 6719, 6765, 7108–7135 |
| `listItem` | 20 | 7 | 269, 596, 2350, 4291–4317, 4348–4388, 6948–6960, 7330–7347 |
| `detailPageWrapperContainer` | 17 | 7 | 640, 1508–1518, 1947, 2096–2138, 2179, 2218–2265, 2333 |
| `cardBox` | 12 | 7 | 387–464, 703, 851, 955, 6672, 6924, 7353 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3928, 4358, 4388, 4478–4483, 7015–7026 |
| `nowPlayingBar` | 7 | 7 | 285, 2941, 6042, 6735, 6816, 6885, 7297 |
| `btnPlay` | 20 | 6 | 484–504, 543–596, 3619–3668, 3715–3738, 5096, 7427–7432 |
| `detailLogo` | 20 | 6 | 640, 1936–2016, 2108–2138, 2179, 2218–2265, 2333 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6378–6389, 6439–6456, 7686 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3310–3330, 5096, 5232 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4251, 6211–6216, 6395, 6439–6461 |
| `person` | 8 | 6 | 1909–1932, 2108, 2337, 2382–2391, 3832, 7558 |
| `mainDrawer` | 7 | 6 | 2906, 3896, 4226, 6719–6735, 7002, 7041 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4109, 4864, 4891, 5827 |
| `detailButton` | 16 | 5 | 543–596, 3600–3668, 3738, 5096, 7427–7432 |
| `osdHeader` | 14 | 5 | 1631–1645, 6183–6239, 6305–6337, 6769, 7297 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7297, 7330 |
| `verticalSection` | 10 | 5 | 1658, 2565–2570, 4787, 6778, 7145 |
| `cardImageIcon` | 8 | 5 | 379–383, 2337–2346, 2405, 3397, 5990 |
| `headerTop` | 8 | 5 | 2016, 4213–4226, 6206, 6297–6314, 6348–6352 |
| `semiTransparent` | 7 | 5 | 1593, 3868–3882, 5765, 6199–6220, 6256 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2680 |
| `raised` | 6 | 5 | 596, 669–680, 3557, 3590, 7904 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3868, 5765, 6183, 6220 |
| `detailImageContainer` | 20 | 4 | 1909–1932, 2027–2108, 2324–2346, 2373–2391 |
| `backdropImage` | 10 | 4 | 2465–2493, 2520–2524, 6665, 6785–6793 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4847–4855, 4901–4913, 4943–4962 |
| `button-link` | 9 | 4 | 596–628, 2892–2901, 2961–2971, 7526 |
| `button-submit` | 9 | 4 | 3689–3706, 3793, 5885–5899, 7449–7464 |
| `emby-scroller` | 9 | 4 | 1663, 1696–1702, 7045–7089, 7280–7292 |
| `skip-button` | 9 | 4 | 596, 3669, 5072–5106, 5132–5150 |
| `cardText-first` | 8 | 4 | 873, 3376–3402, 5971, 7619–7638 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7558 |
| `mediaInfoItem` | 8 | 4 | 1757–1800, 4380, 6867, 7416–7422 |
| `playedIndicator` | 8 | 4 | 731–742, 3500, 6924–6948, 6997 |
| `visualCardBox` | 7 | 4 | 387, 790–803, 829–834, 955 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3402–3406, 6840–6848 |
| `skinHeader-blurred` | 6 | 4 | 5765, 6199–6206, 6899, 7297–7316 |
| `squareCard` | 6 | 4 | 813, 2337, 2373–2391, 5856–5860 |
| `cardText` | 5 | 4 | 873–883, 3402, 7124, 7619 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2553, 6778 |
| `endsAt` | 5 | 4 | 1778, 4380, 6867, 7416–7422 |
| `listItemImage` | 5 | 4 | 2657–2662, 4285, 6948, 7347 |
| `appfooter` | 4 | 4 | 285, 2623, 6805, 7297 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4787 |
| `mediaInfoOfficialRating` | 4 | 4 | 1778, 4380, 6867, 7416 |
| `itemName` | 10 | 3 | 640, 5347–5394, 5481–5498 |
| `upNextContainer` | 10 | 3 | 4979–4997, 5023–5049, 6719–6758 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3342, 3370–3413 |
| `emby-checkbox` | 8 | 3 | 3347, 3384–3388, 3437–3472 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3384–3388, 3418–3437, 3467 |
| `pageTitle` | 8 | 3 | 1606–1645, 6231, 6337 |
| `sliderContainer` | 8 | 3 | 2741, 2767–2805, 2842–2849 |
| `backgroundContainer` | 7 | 3 | 1987, 2457, 2498–2516 |
| `headerButton` | 7 | 3 | 518–596, 5096, 6330 |
| `detailSectionContent` | 6 | 3 | 3174, 4578–4588, 4664–4674 |
| `listItemBodyText` | 6 | 3 | 4312–4331, 4371, 7347 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4291–4302, 4348, 6750 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2289, 6907 |
| `editorsChoiceHeroMode` | 5 | 3 | 6547, 7734–7750, 7779 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3774, 6447–6461 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6231, 6378–6389 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3380, 5966–5971 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4312–4317, 6079–6085, 6651 |
| `secondary` | 5 | 3 | 269, 4321–4331, 4371 |
| `album` | 4 | 3 | 2108, 2342–2346, 2382 |
| `cardPadder` | 4 | 3 | 383, 955, 3393–3397 |
| `folder` | 4 | 3 | 1838–1843, 3518, 3573 |
| `formDialogFooter` | 4 | 3 | 3294, 3799, 7364–7388 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2289, 2317 |
| `musicParentName` | 4 | 3 | 1909, 2395, 5463–5472 |
| `programGuideSection` | 4 | 3 | 2350–2365, 4674, 4701 |
| `cardFooter` | 3 | 3 | 3413, 6822, 6857 |
| `collectionItems` | 3 | 3 | 1685, 4674, 4710 |
| `defaultCardBackground` | 3 | 3 | 3535, 5986, 6085 |
| `formDialogFooterItem` | 3 | 3 | 3294, 3568, 3715 |
| `formDialogHeader` | 3 | 3 | 3799, 7297, 7364 |
| `iconOsd` | 3 | 3 | 5743, 7297, 7364 |
| `live_tv` | 3 | 3 | 1909, 2382, 3832 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4487, 4795 |
| `playerStats` | 3 | 3 | 5743, 7364, 7400 |
| `readOnlyContent` | 3 | 3 | 3840, 5845, 6487 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4864, 4950 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4710 |
| `splide` | 3 | 3 | 6547, 7694, 7734 |
| `tsx` | 3 | 3 | 1044, 4213, 4255 |
| `itemExternalLinks` | 13 | 2 | 2954–3029, 3174 |
| `checkboxOutline` | 12 | 2 | 3347–3388, 3419–3472 |
| `mdl-slider` | 11 | 2 | 2737, 2790–2865 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `detail-clamp-text` | 7 | 2 | 3109–3136, 3162–3166 |
| `divUsers` | 7 | 2 | 5856–5860, 7108–7135 |
| `homePage` | 7 | 2 | 4213–4251, 6478 |
| `countIndicator` | 6 | 2 | 722–749, 7364–7388 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2289 |
| `detailsGroupItem` | 6 | 2 | 4540, 4611–4645 |
| `headerLeft` | 6 | 2 | 1612–1645, 6582 |
| `itemDetailsGroup` | 6 | 2 | 4595–4629, 4669–4674 |
| `selectionCommandsPanel` | 6 | 2 | 3304–3338, 7297 |
| `trackSelections` | 6 | 2 | 4509–4540, 4669–4674 |
| `withBackdrop` | 6 | 2 | 2457, 2498–2516 |
| `actionSheetContent` | 5 | 2 | 4425–4429, 6719–6758 |
| `detailSection` | 5 | 2 | 4496–4505, 4654–4674 |
| `dialog` | 5 | 2 | 3226–3236, 6719–6758 |
| `dialog-fullscreen` | 5 | 2 | 3236, 6719–6758 |
| `emby-textarea` | 5 | 2 | 5237–5256, 5282–5300 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7364–7388 |
| `mainDetailButtons` | 5 | 2 | 3738–3751, 7427–7432 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2914, 7015–7032 |
| `manualLoginForm` | 5 | 2 | 5827–5871, 5916 |
| `overview-expand` | 5 | 2 | 3142–3166, 4578 |
| `videoIndicator` | 5 | 2 | 3507–3531, 7364 |
| `visualLoginForm` | 5 | 2 | 5827–5871, 5916 |
| `withSectionTabs` | 5 | 2 | 2507–2524, 6206 |
| `alphaPickerButton` | 4 | 2 | 596, 4725–4737 |
| `editorsChoiceHeight-500` | 4 | 2 | 7734–7750, 7779 |
| `emby-input` | 4 | 2 | 5246–5256, 5282–5300 |
| `guideProgramName` | 4 | 2 | 5522–5533, 5576–5581 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7364 |
| `play_arrow` | 4 | 2 | 3540–3553, 3738 |
| `programCell` | 4 | 2 | 5513, 5572–5581 |
| `sectionTitleContainer-cards` | 4 | 2 | 4859–4886, 4950 |
| `toast` | 4 | 2 | 4972, 6719–6758 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3388–3397 |
| `chevron_right` | 3 | 2 | 4913, 4943–4962 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7711 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7718–7725 |
| `guestCastContent` | 3 | 2 | 781, 3388–3397 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5547–5563 |
| `guide-date-tab-button` | 3 | 2 | 596, 3774–3782 |
| `headerUserButton` | 3 | 2 | 518–531, 4799 |
| `itemMiscInfo` | 3 | 2 | 3184, 7416–7422 |
| `listItemIcon` | 3 | 2 | 3828–3832, 4487 |
| `noHeaderRight` | 3 | 2 | 1597, 5765–5769 |
| `overview` | 3 | 2 | 3162–3166, 4588 |
| `backdropImageFadeIn` | 2 | 2 | 2600, 7404 |
| `book` | 2 | 2 | 1909, 2382 |
| `btnDeleteImage` | 2 | 2 | 3557, 3788 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3370, 3609 |
| `collapseContent` | 2 | 2 | 3299, 3798 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4714 |
| `content-primary` | 2 | 2 | 4781, 4830 |
| `editorsChoiceContainer` | 2 | 2 | 6547, 7645 |
| `editorsChoiceItemBanner` | 2 | 2 | 6547, 7316 |
| `editorsChoiceItemLogo` | 2 | 2 | 7663, 7750 |
| `editorsChoiceItemOverview` | 2 | 2 | 7645, 7729 |
| `formDialogFooter-clear` | 2 | 2 | 3294, 3799 |
| `guide-programNameCaret` | 2 | 2 | 269, 5529 |
| `headroom` | 2 | 2 | 6194, 6231 |
| `indicator` | 2 | 2 | 749, 3495 |
| `itemProgressBarForeground` | 2 | 2 | 2686, 6960 |
| `jellyseerr-card` | 2 | 2 | 7097, 7619 |
| `mc-row` | 2 | 2 | 398, 7215 |
| `navMenuOption-selected` | 2 | 2 | 4492, 7026 |
| `nowPlayingInfoContainer` | 2 | 2 | 2945, 6016 |
| `org` | 2 | 2 | 2981, 3011 |
| `page` | 2 | 2 | 2540, 6778 |
| `paperList` | 2 | 2 | 790, 3809 |
| `playlist` | 2 | 2 | 4307, 5994 |
| `programSecondaryTitle` | 2 | 2 | 269, 5581 |
| `queue` | 2 | 2 | 1909, 2382 |
| `recordingFields` | 2 | 2 | 4532, 4669 |
| `runtime` | 2 | 2 | 5928, 5956 |
| `scss` | 2 | 2 | 3419, 3934 |
| `sidebarHeader` | 2 | 2 | 3915, 7032 |
| `tagline` | 2 | 2 | 2448, 4588 |
| `upNextDialog-title` | 2 | 2 | 5002, 5036 |
| `vertical-list` | 2 | 2 | 1720, 7553 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2937, 6174 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2937, 6174 |
| `userPreferencesPage` | 12 | 1 | 7449–7533 |
| `xfusionEpisodes` | 10 | 1 | 7879–7932 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3376–3413 |
| `streaming-lookup-container` | 6 | 1 | 3036–3078 |
| `trackSelectionFieldContainer` | 6 | 1 | 4551–4574 |
| `xfSeason` | 6 | 1 | 7879–7904 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7694–7725 |
| `emby-select-withcolor` | 5 | 1 | 5246–5308 |
| `innerCardFooter` | 5 | 1 | 3189–3218 |
| `itemProgressBar` | 5 | 1 | 2657–2680 |
| `chapterCardImageContainer` | 4 | 1 | 3189–3218 |
| `endTimeText` | 4 | 1 | 5928–5956 |
| `overview-controls` | 4 | 1 | 3162–3174 |
| `startTimeText` | 4 | 1 | 5928–5950 |
| `unairedIndicator` | 4 | 1 | 6965–6986 |
| `xfEp` | 4 | 1 | 7913–7932 |
| `backgroundProgress` | 3 | 1 | 2668–2680 |
| `button-flat` | 3 | 1 | 2918–2928 |
| `cardIndicators` | 3 | 1 | 3480–3490 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 2987–3005 |
| `content` | 3 | 1 | 4617–4645 |
| `emby-select` | 3 | 1 | 5246–5266 |
| `fab` | 3 | 1 | 3577–3590 |
| `listChildrenCollapsible` | 3 | 1 | 4659–4674 |
| `mdl-slider-background-flex` | 3 | 1 | 2759–2772 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `missingIndicator` | 3 | 1 | 6965–6982 |
| `nextUpSection` | 3 | 1 | 4654–4674 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5980–5990 |
| `playbackProgress` | 3 | 1 | 2668–2680 |
| `serverInfo` | 3 | 1 | 3813–3822 |
| `transcodingProgress` | 3 | 1 | 2668–2680 |
