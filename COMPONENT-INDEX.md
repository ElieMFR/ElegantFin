# Index des composants — ElegantFin Cinema Edition v1.6.15

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.15.css` — 8327 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 42 | 19 | 389–477, 705, 775, 823, 1487–1507, 2040–2073, 2100–2104, 2360–2378, 2414, 6098, 6820, 6850–6860, 6996, 7073–7092, 7202–7221, 7260–7267, 7587, 8264, 8310 |
| `cardScalable` | 32 | 15 | 389, 419, 465–477, 765–813, 839–878, 2378, 3454, 3576, 3650, 5743, 6834–6860, 6933, 7073, 7229–7267, 8038 |
| `cardImageContainer` | 21 | 13 | 400, 460, 791, 819–848, 878, 936–960, 5893–5897, 5977, 6826, 6933, 6970, 7073–7092, 7251 |
| `material-icons` | 17 | 12 | 326–345, 1664, 1757, 1810, 3411, 3650–3656, 3775, 3897, 4382, 4912, 4942–4961, 5579 |
| `js` | 12 | 11 | 287–299, 1607, 1673, 2211, 2771, 3215, 3559, 5579, 6672, 7015, 7277 |
| `itemDetailPage` | 26 | 10 | 1540, 1673–1695, 1919–1993, 2025–2029, 2121–2139, 2427, 2993, 4507, 4798, 7858–7918 |
| `skinHeader` | 20 | 10 | 262, 1607, 3879–3893, 4224–4262, 5751–5755, 6356–6364, 6430–6462, 6917, 7048, 7978 |
| `cardBox` | 15 | 10 | 389–466, 705, 775, 861, 965, 6820, 7073, 7648, 8264, 8310 |
| `nameContainer` | 31 | 9 | 642, 2147–2170, 2211, 2250–2297, 2334, 2365–2369, 5339–5392, 7858–7918, 8277 |
| `backdropCard` | 15 | 9 | 923–929, 1054, 1919–1929, 2052, 2121–2139, 2369–2378, 2405, 2710, 7908 |
| `subtitle` | 22 | 8 | 1919–1929, 2025–2029, 2127–2152, 2211, 2306–2316, 2427, 5400–5433, 7858–7918 |
| `detailPageWrapperContainer` | 17 | 8 | 642, 1518–1528, 1957, 2109, 2147–2170, 2211, 2250–2297, 2365 |
| `emby-button` | 12 | 8 | 581–630, 3183–3190, 3598, 3631, 3733, 4408, 5095, 5147 |
| `parentName` | 26 | 7 | 642, 2152–2170, 2211, 2250–2297, 5345–5392, 5461, 7858–7918 |
| `card-hoverable` | 22 | 7 | 477, 839–929, 5897, 6844, 6970–7005, 7073, 7648 |
| `loginPage` | 21 | 7 | 3726–3743, 5755–5782, 5819–5838, 5872–5897, 6867, 6913, 7240–7267 |
| `listItem` | 20 | 7 | 271, 598, 2382, 4302–4328, 4359–4399, 7625–7642, 8283–8289 |
| `navMenuOption` | 12 | 7 | 598, 690–700, 3939, 4369, 4399, 4489–4494, 7147–7158 |
| `paper-icon-button-light` | 12 | 7 | 545–598, 1664, 1757, 3351–3371, 5095, 5231, 6079 |
| `nowPlayingBar` | 7 | 7 | 287, 2980, 6167, 6883, 6964, 7033, 7592 |
| `detailLogo` | 22 | 6 | 642, 1946–2029, 2121–2170, 2211, 2250–2297, 2365 |
| `btnPlay` | 19 | 6 | 486–506, 545–598, 3660–3705, 3752–3775, 5095, 7722–7727 |
| `emby-tab-button` | 11 | 6 | 598, 652–661, 1040, 6503–6514, 6564–6581, 7990 |
| `verticalSection` | 11 | 6 | 1668, 2597–2602, 4798, 6712, 6926, 7277 |
| `sectionTabs` | 10 | 6 | 1040, 1726, 4262, 6336–6341, 6520, 6564–6586 |
| `person` | 9 | 6 | 1919–1942, 2121–2139, 2369, 2414–2423, 3843, 7853 |
| `mainDrawer` | 7 | 6 | 2945, 3907, 4237, 6867–6883, 7134, 7173 |
| `sectionTitle` | 7 | 6 | 1668, 1736–1743, 4120, 4863, 4890, 5814 |
| `detailImageContainer` | 23 | 5 | 1919–1942, 2040–2139, 2356–2378, 2405–2423, 7908 |
| `detailButton` | 15 | 5 | 545–598, 3641–3705, 3775, 5095, 7722–7727 |
| `osdHeader` | 14 | 5 | 1641–1655, 6308–6364, 6430–6462, 6917, 7592 |
| `cardOverlayContainer` | 12 | 5 | 897–929, 969–989, 1072, 7592, 7625 |
| `cardText-first` | 9 | 5 | 883, 3417–3443, 5958, 6098, 7923–7942 |
| `visualCardBox` | 9 | 5 | 389, 775–813, 839–844, 965, 8264 |
| `cardImageIcon` | 8 | 5 | 381–385, 2369–2378, 2437, 3438, 5977 |
| `headerTop` | 8 | 5 | 2029, 4224–4237, 6331, 6422–6439, 6473–6477 |
| `semiTransparent` | 7 | 5 | 1603, 3879–3893, 5751, 6324–6345, 6381 |
| `portraitCard` | 6 | 5 | 1054, 1138, 1848–1853, 2100, 2710 |
| `raised` | 6 | 5 | 598, 671–682, 3598, 3631, 8208 |
| `skinHeader-withBackground` | 5 | 5 | 1603, 3879, 5751, 6308, 6345 |
| `mc-row` | 12 | 4 | 400, 7347, 7427–7482, 8310 |
| `itemName` | 11 | 4 | 642, 5345–5392, 5479–5496, 8277 |
| `backdropImage` | 10 | 4 | 2497–2525, 2552–2556, 6811, 6933–6941 |
| `sectionTitleTextButton` | 10 | 4 | 411, 4846–4854, 4900–4912, 4942–4961 |
| `button-link` | 9 | 4 | 598–630, 2931–2940, 3002–3012, 7821 |
| `button-submit` | 9 | 4 | 3726–3743, 3819, 5872–5886, 7744–7759 |
| `emby-scroller` | 9 | 4 | 1673, 1706–1712, 7177–7221, 7575–7587 |
| `skip-button` | 9 | 4 | 598, 3706, 5071–5105, 5131–5149 |
| `backgroundContainer` | 8 | 4 | 1997, 2139, 2489, 2530–2548 |
| `detailRibbon` | 8 | 4 | 1565–1589, 1763, 1848–1860, 7853 |
| `mediaInfoItem` | 8 | 4 | 1767–1810, 4391, 7015, 7711–7717 |
| `playedIndicator` | 7 | 4 | 733–744, 3541, 7073–7092, 7129 |
| `cardText-secondary` | 6 | 4 | 271, 883, 3443–3447, 6988–6996 |
| `skinHeader-blurred` | 6 | 4 | 5751, 6324–6331, 7048, 7592–7611 |
| `squareCard` | 6 | 4 | 823, 2369, 2405–2423, 5843–5847 |
| `cardText` | 5 | 4 | 883–893, 3443, 7256, 7923 |
| `emby-scroller-container` | 5 | 4 | 1668–1673, 1706, 2585, 6926 |
| `endsAt` | 5 | 4 | 1788, 4391, 7015, 7711–7717 |
| `musicParentName` | 5 | 4 | 1919, 2139, 2427, 5461–5470 |
| `myPreferencesMenuPage` | 5 | 4 | 354, 4498, 4806, 8316–8324 |
| `appfooter` | 4 | 4 | 287, 2653, 6953, 7592 |
| `itemsContainer` | 4 | 4 | 705, 1695, 1730, 4798 |
| `mediaInfoOfficialRating` | 4 | 4 | 1788, 4391, 7015, 7711 |
| `nowPlayingInfoContainer` | 13 | 3 | 2984, 6003, 6029–6084 |
| `upNextContainer` | 10 | 3 | 4978–4996, 5022–5048, 6867–6906 |
| `itemSelectionPanel` | 9 | 3 | 852–856, 3383, 3411–3454 |
| `detail-clamp-text` | 8 | 3 | 3150–3177, 3203–3207, 8247 |
| `editorsChoiceHeroMode` | 8 | 3 | 6672–6712, 8038–8054, 8083 |
| `emby-checkbox` | 8 | 3 | 3388, 3425–3429, 3478–3513 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3425–3429, 3459–3478, 3508 |
| `pageTitle` | 8 | 3 | 1616–1655, 6356, 6462 |
| `sliderContainer` | 8 | 3 | 2771, 2797–2835, 2881–2888 |
| `headerButton` | 7 | 3 | 520–598, 5095, 6455 |
| `withBackdrop` | 7 | 3 | 2139, 2489, 2530–2548 |
| `album` | 6 | 3 | 2121–2139, 2374–2378, 2414 |
| `detailSectionContent` | 6 | 3 | 3215, 4589–4599, 4675–4685 |
| `dialog` | 6 | 3 | 3267–3277, 6811, 6867–6906 |
| `listItemBodyText` | 6 | 3 | 4323–4342, 4382, 7642 |
| `scrollX` | 6 | 3 | 371, 1673, 1706–1726 |
| `actionSheetMenuItem` | 5 | 3 | 4302–4313, 4359, 6898 |
| `detailPagePrimaryContent` | 5 | 3 | 1578–1594, 2321, 7056 |
| `emby-tab-button-active` | 5 | 3 | 1040, 3800, 6572–6586 |
| `guideProgramName` | 5 | 3 | 5520–5531, 5574–5579, 8259 |
| `noHomeButtonHeader` | 5 | 3 | 1607, 6356, 6503–6514 |
| `overflowBackdropCard` | 5 | 3 | 923–929, 3421, 5953–5958 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4323–4328, 6204–6210, 6797 |
| `secondary` | 5 | 3 | 271, 4332–4342, 4382 |
| `cardPadder` | 4 | 3 | 385, 965, 3434–3438 |
| `folder` | 4 | 3 | 1848–1853, 3559, 3614 |
| `formDialogFooter` | 4 | 3 | 3335, 3825, 7659–7683 |
| `infoWrapper` | 4 | 3 | 2079–2084, 2321, 2349 |
| `listItemImage` | 4 | 3 | 2687–2692, 4296, 7642 |
| `overview` | 4 | 3 | 3203–3207, 4599, 6090 |
| `programGuideSection` | 4 | 3 | 2382–2397, 4685, 4712 |
| `cardFooter` | 3 | 3 | 3454, 6970, 7005 |
| `collectionItems` | 3 | 3 | 1695, 4685, 4721 |
| `defaultCardBackground` | 3 | 3 | 3576, 5973, 6210 |
| `editorsChoiceContainer` | 3 | 3 | 6672, 6712, 7949 |
| `editorsChoiceItemBanner` | 3 | 3 | 6672, 6706, 7611 |
| `formDialogFooterItem` | 3 | 3 | 3335, 3609, 3752 |
| `formDialogHeader` | 3 | 3 | 3825, 7592, 7659 |
| `iconOsd` | 3 | 3 | 5729, 7592, 7659 |
| `live_tv` | 3 | 3 | 1919, 2414, 3843 |
| `playerStats` | 3 | 3 | 5729, 7659, 7695 |
| `readOnlyContent` | 3 | 3 | 3851, 5832, 6612 |
| `sectionTitle-cards` | 3 | 3 | 1668, 4863, 4949 |
| `sectionTitleContainer` | 3 | 3 | 1695, 1753, 4721 |
| `splide` | 3 | 3 | 6672, 7998, 8038 |
| `tsx` | 3 | 3 | 1054, 4224, 4266 |
| `itemExternalLinks` | 13 | 2 | 2993–3070, 3215 |
| `checkboxOutline` | 12 | 2 | 3388–3429, 3460–3513 |
| `mdl-slider` | 12 | 2 | 2767, 2820–2904 |
| `mc-strip-wrap` | 10 | 2 | 7347, 7427–7482 |
| `itemBackdrop` | 9 | 2 | 1890–1942, 2109 |
| `divUsers` | 7 | 2 | 5843–5847, 7240–7267 |
| `homePage` | 7 | 2 | 4224–4262, 6603 |
| `countIndicator` | 6 | 2 | 724–751, 7659–7683 |
| `detailPagePrimaryContainer` | 6 | 2 | 1552–1594, 2321 |
| `detailsGroupItem` | 6 | 2 | 4551, 4622–4656 |
| `headerLeft` | 6 | 2 | 1622–1655, 6728 |
| `itemDetailsGroup` | 6 | 2 | 4606–4640, 4680–4685 |
| `selectionCommandsPanel` | 6 | 2 | 3345–3379, 7592 |
| `trackSelections` | 6 | 2 | 4520–4551, 4680–4685 |
| `actionSheetContent` | 5 | 2 | 4436–4440, 6867–6906 |
| `detailSection` | 5 | 2 | 4507–4516, 4665–4685 |
| `dialog-fullscreen` | 5 | 2 | 3277, 6867–6906 |
| `emby-textarea` | 5 | 2 | 5236–5255, 5281–5298 |
| `fullSyncIndicator` | 5 | 2 | 724–744, 7659–7683 |
| `mainDetailButtons` | 5 | 2 | 3775–3788, 7722–7727 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2953, 7147–7164 |
| `manualLoginForm` | 5 | 2 | 5814–5858, 5903 |
| `mc-arrow` | 5 | 2 | 7347, 7427–7477 |
| `overview-expand` | 5 | 2 | 3183–3207, 4589 |
| `videoIndicator` | 5 | 2 | 3548–3572, 7659 |
| `visualLoginForm` | 5 | 2 | 5814–5858, 5903 |
| `withSectionTabs` | 5 | 2 | 2539–2556, 6331 |
| `alphaPickerButton` | 4 | 2 | 598, 4736–4748 |
| `com` | 4 | 2 | 1, 3028–3046 |
| `editorsChoiceHeight-500` | 4 | 2 | 8038–8054, 8083 |
| `emby-input` | 4 | 2 | 5245–5255, 5281–5298 |
| `listViewUserDataButtons` | 4 | 2 | 1076–1080, 8283–8289 |
| `mdl-radio__button` | 4 | 2 | 591, 8296–8306 |
| `mdl-radio__circles` | 4 | 2 | 591, 8296–8306 |
| `mediaSourceIndicator` | 4 | 2 | 724–744, 7659 |
| `play_arrow` | 4 | 2 | 3581–3594, 3775 |
| `programCell` | 4 | 2 | 5511, 5570–5579 |
| `sectionTitleContainer-cards` | 4 | 2 | 4858–4885, 4949 |
| `toast` | 4 | 2 | 4971, 6867–6906 |
| `cardOverlayButtonIcon` | 3 | 2 | 977–989, 1065 |
| `castCollapsible` | 3 | 2 | 791, 3429–3438 |
| `chevron_right` | 3 | 2 | 4912, 4942–4961 |
| `detailPageSecondaryContainer` | 3 | 2 | 1573–1598, 1685 |
| `emby-scrollbuttons` | 3 | 2 | 1748–1753, 8015 |
| `emby-scrollbuttons-button` | 3 | 2 | 1757, 8022–8029 |
| `guestCastContent` | 3 | 2 | 791, 3429–3438 |
| `guide-channelHeaderCell` | 3 | 2 | 598, 5545–5561 |
| `guide-date-tab-button` | 3 | 2 | 598, 3800–3808 |
| `headerUserButton` | 3 | 2 | 520–533, 4810 |
| `itemMiscInfo` | 3 | 2 | 3225, 7711–7717 |
| `listItemIcon` | 3 | 2 | 3839–3843, 4498 |
| `noHeaderRight` | 3 | 2 | 1607, 5751–5755 |
| `nowPlayingButtonsContainer` | 3 | 2 | 5963, 6068–6079 |
| `show-animation` | 3 | 2 | 775, 6805–6820 |
| `backdropImageFadeIn` | 2 | 2 | 2630, 7699 |
| `book` | 2 | 2 | 1919, 2414 |
| `btnDeleteImage` | 2 | 2 | 3598, 3814 |
| `cardContent` | 2 | 2 | 791, 823 |
| `cardOverlayButton-hover` | 2 | 2 | 878, 999 |
| `check` | 2 | 2 | 3411, 3650 |
| `collapseContent` | 2 | 2 | 3340, 3824 |
| `collectionItemsContainer` | 2 | 2 | 1695, 4725 |
| `css` | 2 | 2 | 775, 3058 |
| `editorsChoiceItemLogo` | 2 | 2 | 7967, 8054 |
| `editorsChoiceItemOverview` | 2 | 2 | 7949, 8033 |
| `formDialogFooter-clear` | 2 | 2 | 3335, 3825 |
| `guide-programNameCaret` | 2 | 2 | 271, 5527 |
| `headroom` | 2 | 2 | 6319, 6356 |
| `indicator` | 2 | 2 | 751, 3536 |
| `jellyseerr-card` | 2 | 2 | 7229, 7923 |
| `listItemButton` | 2 | 2 | 999, 8289 |
| `mdl-radio__focus-circle` | 2 | 2 | 591, 8306 |
| `mdl-radio__inner-circle` | 2 | 2 | 591, 8301 |
| `mdl-radio__outer-circle` | 2 | 2 | 591, 8301 |
| `navMenuOption-selected` | 2 | 2 | 4503, 7158 |
| `nowPlayingAlbum` | 2 | 2 | 6054, 6195 |
| `nowPlayingArtist` | 2 | 2 | 6054, 6200 |
| `nowPlayingInfoControls` | 2 | 2 | 6018, 6063 |
| `nowPlayingSongName` | 2 | 2 | 6049, 6189 |
| `org` | 2 | 2 | 3022, 3052 |
| `page` | 2 | 2 | 2572, 6926 |
| `paperList` | 2 | 2 | 800, 3835 |
| `playlist` | 2 | 2 | 4318, 5981 |
| `programCell-active` | 2 | 2 | 5531, 8259 |
| `programSecondaryTitle` | 2 | 2 | 271, 5579 |
| `py` | 2 | 2 | 1, 8316 |
| `queue` | 2 | 2 | 1919, 2414 |
| `reactRoot` | 2 | 2 | 5755, 6734 |
| `recordingFields` | 2 | 2 | 4543, 4680 |
| `runtime` | 2 | 2 | 5915, 5943 |
| `scss` | 2 | 2 | 3460, 3945 |
| `sidebarHeader` | 2 | 2 | 3926, 7164 |
| `tagline` | 2 | 2 | 2480, 4599 |
| `upNextDialog-title` | 2 | 2 | 5001, 5035 |
| `vertical-list` | 2 | 2 | 1730, 7848 |
| `vertical-wrap` | 2 | 2 | 720, 1695 |
| `videoOsdBottom` | 2 | 2 | 2976, 6299 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2976, 6299 |
| `userPreferencesPage` | 12 | 1 | 7744–7828 |
| `nowPlayingPageImageAudio` | 11 | 1 | 6029–6084 |
| `xfusionEpisodes` | 10 | 1 | 8183–8236 |
| `cardOverlayButton-br` | 8 | 1 | 977–1065 |
| `checkboxContainer` | 7 | 1 | 3417–3454 |
| `mc-strip` | 7 | 1 | 7433–7477 |
| `overflowPortraitCard` | 7 | 1 | 7433–7477 |
| `streaming-lookup-container` | 6 | 1 | 3077–3119 |
| `trackSelectionFieldContainer` | 6 | 1 | 4562–4585 |
| `xfSeason` | 6 | 1 | 8183–8208 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7998–8029 |
| `emby-select-withcolor` | 5 | 1 | 5245–5306 |
| `innerCardFooter` | 5 | 1 | 3230–3259 |
| `itemProgressBar` | 5 | 1 | 2687–2710 |
| `chapterCardImageContainer` | 4 | 1 | 3230–3259 |
| `endTimeText` | 4 | 1 | 5915–5943 |
| `overview-controls` | 4 | 1 | 3203–3215 |
| `startTimeText` | 4 | 1 | 5915–5937 |
| `unairedIndicator` | 4 | 1 | 7097–7118 |
| `xfEp` | 4 | 1 | 8217–8236 |
| `backgroundProgress` | 3 | 1 | 2698–2710 |
| `button-flat` | 3 | 1 | 2957–2967 |
| `cardIndicators` | 3 | 1 | 3521–3531 |
| `cardOverlayFab-primary` | 3 | 1 | 969–989 |
| `content` | 3 | 1 | 4628–4656 |
| `emby-select` | 3 | 1 | 5245–5265 |
| `fab` | 3 | 1 | 3618–3631 |
| `listChildrenCollapsible` | 3 | 1 | 4670–4685 |
| `mc-arrow-prev` | 3 | 1 | 7448–7482 |
| `mdl-slider-background-flex` | 3 | 1 | 2789–2802 |
| `mediaInfoCriticRating` | 3 | 1 | 1829–1838 |
| `missingIndicator` | 3 | 1 | 7097–7114 |
| `nextUpSection` | 3 | 1 | 4665–4685 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5967–5977 |
| `playbackProgress` | 3 | 1 | 2698–2710 |
| `transcodingProgress` | 3 | 1 | 2698–2710 |
