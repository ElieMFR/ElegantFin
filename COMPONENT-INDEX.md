# Index des composants — ElegantFin Cinema Edition v1.5.18

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.18.css` — 8394 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 451–481, 512–549, 796, 909, 1585–1605, 2214–2247, 2274–2278, 2555–2573, 2609, 7115, 7151–7161, 7309, 7405–7424, 7502–7528, 7567–7574, 7744 |
| `cardScalable` | 31 | 15 | 451, 481, 537–549, 859–899, 925–969, 2573, 3667, 3793, 3870, 6138, 7129–7161, 7237, 7405, 7536–7574, 8183 |
| `cardImageContainer` | 21 | 13 | 462, 532, 877, 905–934, 969, 1027–1051, 6295–6299, 6379, 7121, 7237, 7279, 7405–7424, 7558 |
| `material-icons` | 17 | 13 | 393–412, 1805, 1903, 1956, 3624, 3798, 3870–3876, 3989, 4153, 4720, 5280, 5314–5322, 5948 |
| `itemDetailPage` | 23 | 12 | 1648, 1729, 1814, 1841, 2070–2110, 2145–2160, 2196–2200, 2310, 2622, 4854, 5151, 7997–8054 |
| `js` | 13 | 12 | 330, 360, 1715–1729, 1814, 2381, 2984, 3428, 3772, 5948, 6981, 7328, 7584 |
| `skinHeader` | 20 | 11 | 296, 1729, 4133–4149, 4527, 4573–4600, 6146–6150, 6635–6643, 6713–6745, 7221, 7376, 8114 |
| `emby-button` | 14 | 11 | 659–676, 703–721, 3262, 3396–3403, 3818, 3851, 3956, 4014, 4746, 5456, 5509 |
| `nameContainer` | 30 | 9 | 733, 2317–2340, 2381, 2410, 2445–2492, 2529, 2560–2564, 5704–5757, 7997–8054 |
| `parentName` | 26 | 8 | 733, 2322–2340, 2381, 2410, 2445–2492, 5710–5757, 5830, 7997–8054 |
| `detailLogo` | 20 | 8 | 733, 2099–2110, 2145–2160, 2187–2200, 2310–2340, 2410, 2445–2492, 2560 |
| `subtitle` | 19 | 8 | 2070–2080, 2196–2200, 2322, 2381, 2501–2511, 2622, 5765–5798, 7997–8054 |
| `detailPageWrapperContainer` | 17 | 8 | 733, 1616–1626, 2110, 2283, 2317–2340, 2410, 2445–2492, 2560 |
| `cardBox` | 13 | 8 | 451–481, 512–538, 796, 947–951, 1056, 7115, 7405, 7809 |
| `backdropCard` | 12 | 8 | 1014–1020, 1152, 2070–2080, 2226, 2310, 2564–2573, 2600, 2917 |
| `card-hoverable` | 22 | 7 | 549, 925–1020, 6299, 7139, 7279–7318, 7405, 7809 |
| `loginPage` | 20 | 7 | 3950–3956, 6150–6184, 6221–6240, 6274–6299, 7168, 7217, 7547–7574 |
| `listItem` | 19 | 7 | 314, 676, 2577, 4640–4666, 4697–4737, 4782, 7786–7803 |
| `navMenuOption` | 12 | 7 | 676, 781–791, 4202, 4707, 4737, 4836–4841, 7447–7458 |
| `paper-icon-button-light` | 12 | 7 | 621–676, 1729, 1805, 1903, 3564–3584, 5456, 5593 |
| `nowPlayingBar` | 7 | 7 | 330, 3186, 6431, 7184, 7273, 7362, 7749 |
| `emby-tab-button` | 11 | 6 | 676, 743–752, 1138, 6796–6807, 6865–6882, 8126 |
| `sectionTabs` | 11 | 6 | 1138, 1872, 4600, 6615–6620, 6813–6814, 6865–6887 |
| `verticalSection` | 11 | 6 | 1809, 2809–2814, 5151, 7230, 7328, 7584 |
| `button-link` | 10 | 6 | 676, 703–721, 3137–3146, 3206–3216, 3262, 7960 |
| `headerTop` | 8 | 6 | 2200, 4527, 4573, 6610, 6705–6722, 6756–6760 |
| `person` | 8 | 6 | 2070–2095, 2310, 2564, 2609–2618, 4085, 7992 |
| `mainDrawer` | 7 | 6 | 3151, 4167, 4573, 7168–7184, 7434, 7473 |
| `sectionTitle` | 7 | 6 | 1809, 1882–1889, 4420, 5228, 5258, 6216 |
| `scss` | 6 | 6 | 296, 824, 1082, 3673, 4208, 7328 |
| `detailImageContainer` | 20 | 5 | 2070–2095, 2214–2278, 2310, 2551–2573, 2600–2618 |
| `btnPlay` | 18 | 5 | 558–582, 621–676, 3880–3929, 3966–3989, 5456 |
| `osdHeader` | 14 | 5 | 1778–1796, 6587–6643, 6713–6745, 7221, 7749 |
| `cardOverlayContainer` | 12 | 5 | 988–1020, 1060–1082, 1170, 7749, 7786 |
| `cardImageIcon` | 8 | 5 | 443–447, 2564–2573, 2636, 3651, 6379 |
| `semiTransparent` | 7 | 5 | 1711, 4133–4149, 6146, 6603–6624, 6660 |
| `emby-scroller-container` | 6 | 5 | 1809–1814, 1852, 2797, 7230, 7328 |
| `portraitCard` | 6 | 5 | 1152, 1236, 1994–1999, 2274, 2917 |
| `raised` | 6 | 5 | 676, 762–773, 3818, 3851, 8356 |
| `appfooter` | 5 | 5 | 330, 2860, 6770, 7262, 7749 |
| `skinHeader-withBackground` | 5 | 5 | 1711, 4133, 6146, 6587, 6624 |
| `detailButton` | 14 | 4 | 621–676, 3861–3929, 3989, 5456 |
| `itemName` | 11 | 4 | 733, 2381, 5710–5757, 5848–5865 |
| `backdropImage` | 10 | 4 | 2696–2724, 2751–2755, 7108, 7237–7245 |
| `emby-scroller` | 10 | 4 | 1814, 1852–1858, 7477–7528, 7728–7744 |
| `upNextContainer` | 10 | 4 | 5339–5357, 5383–5409, 7168–7184, 7210 |
| `sectionTitleTextButton` | 9 | 4 | 473, 5211–5219, 5268–5280, 5314–5322 |
| `skip-button` | 9 | 4 | 676, 3930, 5432–5466, 5493–5511 |
| `backgroundContainer` | 8 | 4 | 2164, 2688, 2729–2747, 2779 |
| `button-submit` | 8 | 4 | 3950–3956, 4044, 6274–6288, 7871–7886 |
| `cardText-first` | 8 | 4 | 974, 3630–3656, 6360, 8059–8078 |
| `detailRibbon` | 8 | 4 | 1673–1697, 1909, 1994–2006, 7992 |
| `visualCardBox` | 7 | 4 | 451, 886–899, 925–930, 1056 |
| `actionSheetMenuItem` | 6 | 4 | 676, 4640–4651, 4697, 7202 |
| `cardText-secondary` | 6 | 4 | 314, 974, 3656–3660, 7301–7309 |
| `skinHeader-blurred` | 6 | 4 | 6146, 6603–6610, 7376, 7749–7768 |
| `squareCard` | 6 | 4 | 909, 2564, 2600–2618, 6245–6249 |
| `cardText` | 5 | 4 | 974–984, 3656, 7563, 8059 |
| `itemsContainer` | 4 | 4 | 796, 1841, 1876, 5151 |
| `tsx` | 4 | 4 | 1152, 1729, 4527, 4604 |
| `x` | 4 | 4 | 2381, 4208, 5813, 7328 |
| `itemSelectionPanel` | 9 | 3 | 938–942, 3596, 3624–3667 |
| `emby-checkbox` | 8 | 3 | 3601, 3638–3642, 3691–3726 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3638–3642, 3672–3691, 3721 |
| `pageTitle` | 8 | 3 | 1753–1796, 6635, 6745 |
| `sliderContainer` | 8 | 3 | 2984, 3012–3050, 3087–3094 |
| `headerButton` | 7 | 3 | 596–676, 5456, 6738 |
| `homePage` | 7 | 3 | 4527, 4573–4600, 6904 |
| `playedIndicator` | 7 | 3 | 824–838, 3754, 7405–7429 |
| `detailSectionContent` | 6 | 3 | 3428, 4936–4946, 5025–5035 |
| `editorsChoiceHeroMode` | 6 | 3 | 6980–6981, 8183–8202, 8231 |
| `listItemBodyText` | 6 | 3 | 4661–4680, 4720, 7803 |
| `mediaInfoItem` | 6 | 3 | 1913–1956, 4729, 7328 |
| `actionSheetContent` | 5 | 3 | 4774–4778, 7168–7184, 7210 |
| `detailPagePrimaryContent` | 5 | 3 | 1686–1702, 2516, 7388 |
| `dialog` | 5 | 3 | 3480–3490, 7168–7184, 7210 |
| `dialog-fullscreen` | 5 | 3 | 3490, 7168–7184, 7210 |
| `emby-input` | 5 | 3 | 5607–5617, 5645–5663, 7886 |
| `emby-tab-button-active` | 5 | 3 | 1138, 4025, 6873–6887 |
| `guideProgramName` | 5 | 3 | 676, 5889–5900, 5943–5948 |
| `noHomeButtonHeader` | 5 | 3 | 1729, 6635, 6796–6807 |
| `overflowBackdropCard` | 5 | 3 | 1014–1020, 3634, 6355–6360 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4661–4666, 6468–6474, 7094 |
| `secondary` | 5 | 3 | 314, 4670–4680, 4720 |
| `album` | 4 | 3 | 2310, 2569–2573, 2609 |
| `cardPadder` | 4 | 3 | 447, 1056, 3647–3651 |
| `emby-scrollbuttons` | 4 | 3 | 1894–1899, 7584, 8160 |
| `folder` | 4 | 3 | 1994–1999, 3772, 3834 |
| `formDialogFooter` | 4 | 3 | 3548, 4051, 7820–7844 |
| `infoWrapper` | 4 | 3 | 2253–2258, 2516, 2544 |
| `listItemIcon` | 4 | 3 | 4081–4085, 4782, 4845 |
| `listItemImage` | 4 | 3 | 2894–2899, 4634, 7803 |
| `musicParentName` | 4 | 3 | 2070, 2622, 5830–5839 |
| `programGuideSection` | 4 | 3 | 2577–2592, 5035, 5062 |
| `toast` | 4 | 3 | 5332, 7168–7184, 7210 |
| `cardFooter` | 3 | 3 | 3667, 7279, 7318 |
| `check` | 3 | 3 | 3624, 3870, 4782 |
| `collectionItems` | 3 | 3 | 1841, 5035, 5071 |
| `defaultCardBackground` | 3 | 3 | 3793, 6375, 6474 |
| `endsAt` | 3 | 3 | 1934, 4729, 7328 |
| `formDialogFooterItem` | 3 | 3 | 3548, 3829, 3966 |
| `formDialogHeader` | 3 | 3 | 4051, 7749, 7820 |
| `iconOsd` | 3 | 3 | 6124, 7749, 7820 |
| `live_tv` | 3 | 3 | 2070, 2609, 4085 |
| `mediaInfoOfficialRating` | 3 | 3 | 1934, 4729, 7328 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4845, 5159 |
| `playerStats` | 3 | 3 | 6124, 7820, 7856 |
| `readOnlyContent` | 3 | 3 | 4093, 6234, 6920 |
| `sectionTitle-cards` | 3 | 3 | 1809, 5228, 5310 |
| `sectionTitleContainer` | 3 | 3 | 1841, 1899, 5071 |
| `splide` | 3 | 3 | 6981, 8134, 8183 |
| `itemExternalLinks` | 13 | 2 | 3199–3277, 3428 |
| `checkboxOutline` | 12 | 2 | 3601–3642, 3673–3726 |
| `mdl-slider` | 11 | 2 | 2980, 3035–3110 |
| `itemBackdrop` | 9 | 2 | 2036–2095, 2283 |
| `cardOverlayButton-br` | 8 | 2 | 1068, 1097–1163 |
| `detail-clamp-text` | 7 | 2 | 3364–3390, 3416–3420 |
| `divUsers` | 7 | 2 | 6245–6249, 7547–7574 |
| `countIndicator` | 6 | 2 | 815–845, 7820–7844 |
| `detailPagePrimaryContainer` | 6 | 2 | 1660–1702, 2516 |
| `detailsGroupItem` | 6 | 2 | 4898, 4969–5006 |
| `headerLeft` | 6 | 2 | 1759–1796, 7025 |
| `itemDetailsGroup` | 6 | 2 | 4953–4990, 5030–5035 |
| `selectionCommandsPanel` | 6 | 2 | 3558–3592, 7749 |
| `trackSelections` | 6 | 2 | 4867–4898, 5030–5035 |
| `withBackdrop` | 6 | 2 | 2688, 2729–2747 |
| `detailSection` | 5 | 2 | 4854–4863, 5015–5035 |
| `emby-textarea` | 5 | 2 | 5598–5617, 5645–5663 |
| `fullSyncIndicator` | 5 | 2 | 815–838, 7820–7844 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3159, 7447–7464 |
| `manualLoginForm` | 5 | 2 | 6216–6260, 6305 |
| `overview-expand` | 5 | 2 | 3396–3420, 4936 |
| `scrollX` | 5 | 2 | 1814, 1852–1872 |
| `videoIndicator` | 5 | 2 | 3761–3789, 7820 |
| `visualLoginForm` | 5 | 2 | 6216–6260, 6305 |
| `withSectionTabs` | 5 | 2 | 2738–2755, 6610 |
| `alphaPickerButton` | 4 | 2 | 676, 5086–5098 |
| `editorsChoiceHeight-500` | 4 | 2 | 8183–8202, 8231 |
| `emby-select` | 4 | 2 | 5607–5628, 7886 |
| `mediaSourceIndicator` | 4 | 2 | 815–838, 7820 |
| `play_arrow` | 4 | 2 | 3798–3814, 3989 |
| `programCell` | 4 | 2 | 5880, 5939–5948 |
| `sectionTitleContainer-cards` | 4 | 2 | 5223–5253, 5310 |
| `alphaPicker-fixed-right` | 3 | 2 | 2779, 5098–5109 |
| `cardOverlayButton` | 3 | 2 | 1082, 1125–1130 |
| `cardOverlayButtonIcon` | 3 | 2 | 1068–1080, 1163 |
| `castCollapsible` | 3 | 2 | 877, 3642–3651 |
| `detailPageSecondaryContainer` | 3 | 2 | 1681–1706, 1831 |
| `emby-scrollbuttons-button` | 3 | 2 | 1903, 8167–8174 |
| `guestCastContent` | 3 | 2 | 877, 3642–3651 |
| `guide-channelHeaderCell` | 3 | 2 | 676, 5914–5930 |
| `guide-date-tab-button` | 3 | 2 | 676, 4025–4033 |
| `headerUserButton` | 3 | 2 | 596–609, 5163 |
| `noHeaderRight` | 3 | 2 | 1729, 6146–6150 |
| `overview` | 3 | 2 | 3416–3420, 4946 |
| `add` | 2 | 2 | 1814, 7328 |
| `backdropImageFadeIn` | 2 | 2 | 2844, 7860 |
| `book` | 2 | 2 | 2070, 2609 |
| `btnDeleteImage` | 2 | 2 | 3818, 4039 |
| `cardContent` | 2 | 2 | 877, 909 |
| `cardOverlayButton-hover` | 2 | 2 | 969, 1097 |
| `chevron_right` | 2 | 2 | 5280, 5322 |
| `classList` | 2 | 2 | 1814, 7328 |
| `collapseContent` | 2 | 2 | 3553, 4049 |
| `collectionItemsContainer` | 2 | 2 | 1841, 5075 |
| `content-primary` | 2 | 2 | 5145, 5194 |
| `editorsChoiceContainer` | 2 | 2 | 6981, 8085 |
| `editorsChoiceItemBanner` | 2 | 2 | 6981, 7768 |
| `editorsChoiceItemLogo` | 2 | 2 | 8103, 8202 |
| `editorsChoiceItemOverview` | 2 | 2 | 8085, 8178 |
| `f5f5f5` | 2 | 2 | 5432, 5471 |
| `fieldDescription` | 2 | 2 | 314, 7886 |
| `formDialogFooter-clear` | 2 | 2 | 3548, 4051 |
| `guide-programNameCaret` | 2 | 2 | 314, 5896 |
| `headroom` | 2 | 2 | 6598, 6635 |
| `indicator` | 2 | 2 | 845, 3749 |
| `jellyseerr-card` | 2 | 2 | 7536, 8059 |
| `mc-row` | 2 | 2 | 462, 7660 |
| `navMenuOption-selected` | 2 | 2 | 4850, 7458 |
| `nowPlayingInfoContainer` | 2 | 2 | 3190, 6405 |
| `org` | 2 | 2 | 3226, 3256 |
| `page` | 2 | 2 | 2779, 7230 |
| `paperList` | 2 | 2 | 886, 4062 |
| `playlist` | 2 | 2 | 4656, 6383 |
| `programSecondaryTitle` | 2 | 2 | 314, 5948 |
| `queue` | 2 | 2 | 2070, 2609 |
| `reactRoot` | 2 | 2 | 4527, 7031 |
| `recordingFields` | 2 | 2 | 4890, 5030 |
| `runtime` | 2 | 2 | 6317, 6345 |
| `sidebarHeader` | 2 | 2 | 4189, 7464 |
| `tagline` | 2 | 2 | 2679, 4946 |
| `upNextDialog-title` | 2 | 2 | 5362, 5396 |
| `vertical-list` | 2 | 2 | 1876, 7987 |
| `vertical-wrap` | 2 | 2 | 811, 1841 |
| `videoOsdBottom` | 2 | 2 | 3182, 6578 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3182, 6578 |
| `userPreferencesPage` | 12 | 1 | 7871–7967 |
| `xfusionEpisodes` | 10 | 1 | 8331–8384 |
| `checkboxContainer` | 7 | 1 | 3630–3667 |
| `itemProgressBar` | 6 | 1 | 2894–2928 |
| `streaming-lookup-container` | 6 | 1 | 3284–3329 |
| `trackSelectionFieldContainer` | 6 | 1 | 4909–4932 |
| `xfSeason` | 6 | 1 | 8331–8356 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8134–8174 |
| `emby-select-withcolor` | 5 | 1 | 5607–5671 |
| `innerCardFooter` | 5 | 1 | 3443–3472 |
| `chapterCardImageContainer` | 4 | 1 | 3443–3472 |
| `endTimeText` | 4 | 1 | 6317–6345 |
| `overview-controls` | 4 | 1 | 3416–3428 |
| `startTimeText` | 4 | 1 | 6317–6339 |
| `xfEp` | 4 | 1 | 8365–8384 |
| `backgroundProgress` | 3 | 1 | 2905–2917 |
| `button-flat` | 3 | 1 | 3163–3173 |
| `cardIndicators` | 3 | 1 | 3734–3744 |
| `cardOverlayFab-primary` | 3 | 1 | 1060–1082 |
| `com` | 3 | 1 | 3232–3250 |
| `content` | 3 | 1 | 4975–5006 |
| `fab` | 3 | 1 | 3838–3851 |
| `listChildrenCollapsible` | 3 | 1 | 5020–5035 |
| `mainDetailButtons` | 3 | 1 | 3989–4002 |
| `mdl-slider-background-flex` | 3 | 1 | 3004–3017 |
| `mediaInfoCriticRating` | 3 | 1 | 1975–1984 |
| `nextUpSection` | 3 | 1 | 5015–5035 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6369–6379 |
| `playbackProgress` | 3 | 1 | 2905–2917 |
| `serverInfo` | 3 | 1 | 4066–4075 |
| `transcodingProgress` | 3 | 1 | 2905–2917 |
