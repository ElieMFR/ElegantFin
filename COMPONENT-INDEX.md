# Index des composants — ElegantFin Cinema Edition v1.6.16

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.16.css` — 8356 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 42 | 19 | 389–477, 705, 775, 823, 1487–1507, 2040–2073, 2100–2104, 2360–2378, 2414, 6111, 6847, 6877–6887, 7023, 7100–7119, 7229–7248, 7287–7294, 7616, 8293, 8339 |
| `cardScalable` | 34 | 15 | 389, 419, 465–477, 765–813, 839–878, 2378, 3454, 3576, 3650, 5756, 6861–6887, 6960, 7100, 7244–7294, 8067 |
| `cardImageContainer` | 21 | 13 | 400, 460, 791, 819–848, 878, 936–960, 5906–5910, 5990, 6853, 6960, 6997, 7100–7119, 7278 |
| `material-icons` | 17 | 12 | 326–345, 1664, 1757, 1810, 3411, 3650–3656, 3775, 3910, 4395, 4925, 4955–4974, 5592 |
| `js` | 12 | 11 | 287–299, 1607, 1673, 2211, 2771, 3215, 3559, 5592, 6692, 7042, 7304 |
| `itemDetailPage` | 26 | 10 | 1540, 1673–1695, 1919–1993, 2025–2029, 2121–2139, 2427, 2993, 4520, 4811, 7887–7947 |
| `skinHeader` | 20 | 10 | 262, 1607, 3892–3906, 4237–4275, 5764–5768, 6369–6377, 6443–6475, 6944, 7075, 8007 |
| `cardBox` | 15 | 10 | 389–466, 705, 775, 861, 965, 6847, 7100, 7677, 8293, 8339 |
| `nameContainer` | 31 | 9 | 642, 2147–2170, 2211, 2250–2297, 2334, 2365–2369, 5352–5405, 7887–7947, 8306 |
| `backdropCard` | 15 | 9 | 923–929, 1054, 1919–1929, 2052, 2121–2139, 2369–2378, 2405, 2710, 7937 |
| `subtitle` | 22 | 8 | 1919–1929, 2025–2029, 2127–2152, 2211, 2306–2316, 2427, 5413–5446, 7887–7947 |
| `detailPageWrapperContainer` | 17 | 8 | 642, 1518–1528, 1957, 2109, 2147–2170, 2211, 2250–2297, 2365 |
| `emby-button` | 12 | 8 | 581–630, 3183–3190, 3598, 3631, 3733, 4421, 5108, 5160 |
| `parentName` | 26 | 7 | 642, 2152–2170, 2211, 2250–2297, 5358–5405, 5474, 7887–7947 |
| `card-hoverable` | 22 | 7 | 477, 839–929, 5910, 6871, 6997–7032, 7100, 7677 |
| `loginPage` | 21 | 7 | 3726–3743, 5768–5795, 5832–5851, 5885–5910, 6894, 6940, 7267–7294 |
| `listItem` | 20 | 7 | 271, 598, 2382, 4315–4341, 4372–4412, 7654–7671, 8312–8318 |
| `navMenuOption` | 12 | 7 | 598, 690–700, 3952, 4382, 4412, 4502–4507, 7174–7185 |
| `paper-icon-button-light` | 12 | 7 | 545–598, 1664, 1757, 3351–3371, 5108, 5244, 6092 |
| `nowPlayingBar` | 7 | 7 | 287, 2980, 6180, 6910, 6991, 7060, 7621 |
| `detailLogo` | 22 | 6 | 642, 1946–2029, 2121–2170, 2211, 2250–2297, 2365 |
| `btnPlay` | 19 | 6 | 486–506, 545–598, 3660–3705, 3752–3775, 5108, 7751–7756 |
| `emby-tab-button` | 11 | 6 | 598, 652–661, 1040, 6516–6527, 6577–6594, 8019 |
| `sectionTabs` | 11 | 6 | 1040, 1726, 4275, 6349–6354, 6533, 6577–6611 |
| `verticalSection` | 11 | 6 | 1668, 2597–2602, 4811, 6739, 6953, 7304 |
| `person` | 9 | 6 | 1919–1942, 2121–2139, 2369, 2414–2423, 3856, 7882 |
| `mainDrawer` | 7 | 6 | 2945, 3920, 4250, 6894–6910, 7161, 7200 |
| `sectionTitle` | 7 | 6 | 1668, 1736–1743, 4133, 4876, 4903, 5827 |
| `detailImageContainer` | 23 | 5 | 1919–1942, 2040–2139, 2356–2378, 2405–2423, 7937 |
| `detailButton` | 15 | 5 | 545–598, 3641–3705, 3775, 5108, 7751–7756 |
| `osdHeader` | 14 | 5 | 1641–1655, 6321–6377, 6443–6475, 6944, 7621 |
| `cardOverlayContainer` | 12 | 5 | 897–929, 969–989, 1072, 7621, 7654 |
| `cardText-first` | 9 | 5 | 883, 3417–3443, 5971, 6111, 7952–7971 |
| `visualCardBox` | 9 | 5 | 389, 775–813, 839–844, 965, 8293 |
| `cardImageIcon` | 8 | 5 | 381–385, 2369–2378, 2437, 3438, 5990 |
| `headerTop` | 8 | 5 | 2029, 4237–4250, 6344, 6435–6452, 6486–6490 |
| `semiTransparent` | 7 | 5 | 1603, 3892–3906, 5764, 6337–6358, 6394 |
| `portraitCard` | 6 | 5 | 1054, 1138, 1848–1853, 2100, 2710 |
| `raised` | 6 | 5 | 598, 671–682, 3598, 3631, 8237 |
| `skinHeader-withBackground` | 5 | 5 | 1603, 3892, 5764, 6321, 6358 |
| `mc-row` | 12 | 4 | 400, 7374, 7456–7511, 8339 |
| `itemName` | 11 | 4 | 642, 5358–5405, 5492–5509, 8306 |
| `backdropImage` | 10 | 4 | 2497–2525, 2552–2556, 6838, 6960–6968 |
| `sectionTitleTextButton` | 10 | 4 | 411, 4859–4867, 4913–4925, 4955–4974 |
| `button-link` | 9 | 4 | 598–630, 2931–2940, 3002–3012, 7850 |
| `button-submit` | 9 | 4 | 3726–3743, 3825, 5885–5899, 7773–7788 |
| `emby-scroller` | 9 | 4 | 1673, 1706–1712, 7204–7248, 7604–7616 |
| `skip-button` | 9 | 4 | 598, 3706, 5084–5118, 5144–5162 |
| `backgroundContainer` | 8 | 4 | 1997, 2139, 2489, 2530–2548 |
| `detailRibbon` | 8 | 4 | 1565–1589, 1763, 1848–1860, 7882 |
| `mediaInfoItem` | 8 | 4 | 1767–1810, 4404, 7042, 7740–7746 |
| `playedIndicator` | 7 | 4 | 733–744, 3541, 7100–7119, 7156 |
| `cardText-secondary` | 6 | 4 | 271, 883, 3443–3447, 7015–7023 |
| `skinHeader-blurred` | 6 | 4 | 5764, 6337–6344, 7075, 7621–7640 |
| `squareCard` | 6 | 4 | 823, 2369, 2405–2423, 5856–5860 |
| `cardText` | 5 | 4 | 883–893, 3443, 7283, 7952 |
| `emby-scroller-container` | 5 | 4 | 1668–1673, 1706, 2585, 6953 |
| `endsAt` | 5 | 4 | 1788, 4404, 7042, 7740–7746 |
| `musicParentName` | 5 | 4 | 1919, 2139, 2427, 5474–5483 |
| `myPreferencesMenuPage` | 5 | 4 | 354, 4511, 4819, 8345–8353 |
| `appfooter` | 4 | 4 | 287, 2653, 6980, 7621 |
| `itemsContainer` | 4 | 4 | 705, 1695, 1730, 4811 |
| `mediaInfoOfficialRating` | 4 | 4 | 1788, 4404, 7042, 7740 |
| `nowPlayingInfoContainer` | 13 | 3 | 2984, 6016, 6042–6097 |
| `upNextContainer` | 10 | 3 | 4991–5009, 5035–5061, 6894–6933 |
| `itemSelectionPanel` | 9 | 3 | 852–856, 3383, 3411–3454 |
| `detail-clamp-text` | 8 | 3 | 3150–3177, 3203–3207, 8276 |
| `editorsChoiceHeroMode` | 8 | 3 | 6692–6739, 8067–8083, 8112 |
| `emby-checkbox` | 8 | 3 | 3388, 3425–3429, 3478–3513 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3425–3429, 3459–3478, 3508 |
| `pageTitle` | 8 | 3 | 1616–1655, 6369, 6475 |
| `sliderContainer` | 8 | 3 | 2771, 2797–2835, 2881–2888 |
| `emby-tab-button-active` | 7 | 3 | 1040, 3800–3815, 6585–6611 |
| `headerButton` | 7 | 3 | 520–598, 5108, 6468 |
| `withBackdrop` | 7 | 3 | 2139, 2489, 2530–2548 |
| `album` | 6 | 3 | 2121–2139, 2374–2378, 2414 |
| `detailSectionContent` | 6 | 3 | 3215, 4602–4612, 4688–4698 |
| `dialog` | 6 | 3 | 3267–3277, 6838, 6894–6933 |
| `listItemBodyText` | 6 | 3 | 4336–4355, 4395, 7671 |
| `scrollX` | 6 | 3 | 371, 1673, 1706–1726 |
| `actionSheetMenuItem` | 5 | 3 | 4315–4326, 4372, 6925 |
| `detailPagePrimaryContent` | 5 | 3 | 1578–1594, 2321, 7083 |
| `guideProgramName` | 5 | 3 | 5533–5544, 5587–5592, 8288 |
| `noHomeButtonHeader` | 5 | 3 | 1607, 6369, 6516–6527 |
| `overflowBackdropCard` | 5 | 3 | 923–929, 3421, 5966–5971 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4336–4341, 6217–6223, 6824 |
| `secondary` | 5 | 3 | 271, 4345–4355, 4395 |
| `cardPadder` | 4 | 3 | 385, 965, 3434–3438 |
| `editorsChoiceContainer` | 4 | 3 | 6692, 6732–6739, 7978 |
| `folder` | 4 | 3 | 1848–1853, 3559, 3614 |
| `formDialogFooter` | 4 | 3 | 3335, 3838, 7688–7712 |
| `infoWrapper` | 4 | 3 | 2079–2084, 2321, 2349 |
| `listItemImage` | 4 | 3 | 2687–2692, 4309, 7671 |
| `overview` | 4 | 3 | 3203–3207, 4612, 6103 |
| `programGuideSection` | 4 | 3 | 2382–2397, 4698, 4725 |
| `cardFooter` | 3 | 3 | 3454, 6997, 7032 |
| `collectionItems` | 3 | 3 | 1695, 4698, 4734 |
| `defaultCardBackground` | 3 | 3 | 3576, 5986, 6223 |
| `editorsChoiceItemBanner` | 3 | 3 | 6692, 6726, 7640 |
| `formDialogFooterItem` | 3 | 3 | 3335, 3609, 3752 |
| `formDialogHeader` | 3 | 3 | 3838, 7621, 7688 |
| `iconOsd` | 3 | 3 | 5742, 7621, 7688 |
| `live_tv` | 3 | 3 | 1919, 2414, 3856 |
| `playerStats` | 3 | 3 | 5742, 7688, 7724 |
| `readOnlyContent` | 3 | 3 | 3864, 5845, 6632 |
| `sectionTitle-cards` | 3 | 3 | 1668, 4876, 4962 |
| `sectionTitleContainer` | 3 | 3 | 1695, 1753, 4734 |
| `splide` | 3 | 3 | 6692, 8027, 8067 |
| `tsx` | 3 | 3 | 1054, 4237, 4279 |
| `itemExternalLinks` | 13 | 2 | 2993–3070, 3215 |
| `checkboxOutline` | 12 | 2 | 3388–3429, 3460–3513 |
| `mdl-slider` | 12 | 2 | 2767, 2820–2904 |
| `mc-strip-wrap` | 10 | 2 | 7374, 7456–7511 |
| `itemBackdrop` | 9 | 2 | 1890–1942, 2109 |
| `divUsers` | 7 | 2 | 5856–5860, 7267–7294 |
| `homePage` | 7 | 2 | 4237–4275, 6623 |
| `countIndicator` | 6 | 2 | 724–751, 7688–7712 |
| `detailPagePrimaryContainer` | 6 | 2 | 1552–1594, 2321 |
| `detailsGroupItem` | 6 | 2 | 4564, 4635–4669 |
| `headerLeft` | 6 | 2 | 1622–1655, 6755 |
| `itemDetailsGroup` | 6 | 2 | 4619–4653, 4693–4698 |
| `selectionCommandsPanel` | 6 | 2 | 3345–3379, 7621 |
| `trackSelections` | 6 | 2 | 4533–4564, 4693–4698 |
| `actionSheetContent` | 5 | 2 | 4449–4453, 6894–6933 |
| `detailSection` | 5 | 2 | 4520–4529, 4678–4698 |
| `dialog-fullscreen` | 5 | 2 | 3277, 6894–6933 |
| `emby-textarea` | 5 | 2 | 5249–5268, 5294–5311 |
| `fullSyncIndicator` | 5 | 2 | 724–744, 7688–7712 |
| `mainDetailButtons` | 5 | 2 | 3775–3788, 7751–7756 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2953, 7174–7191 |
| `manualLoginForm` | 5 | 2 | 5827–5871, 5916 |
| `mc-arrow` | 5 | 2 | 7374, 7456–7506 |
| `overview-expand` | 5 | 2 | 3183–3207, 4602 |
| `videoIndicator` | 5 | 2 | 3548–3572, 7688 |
| `visualLoginForm` | 5 | 2 | 5827–5871, 5916 |
| `withSectionTabs` | 5 | 2 | 2539–2556, 6344 |
| `alphaPickerButton` | 4 | 2 | 598, 4749–4761 |
| `com` | 4 | 2 | 1, 3028–3046 |
| `editorsChoiceHeight-500` | 4 | 2 | 8067–8083, 8112 |
| `emby-input` | 4 | 2 | 5258–5268, 5294–5311 |
| `guide-date-tab-button` | 4 | 2 | 598, 3800–3815 |
| `listViewUserDataButtons` | 4 | 2 | 1076–1080, 8312–8318 |
| `mdl-radio__button` | 4 | 2 | 591, 8325–8335 |
| `mdl-radio__circles` | 4 | 2 | 591, 8325–8335 |
| `mediaSourceIndicator` | 4 | 2 | 724–744, 7688 |
| `play_arrow` | 4 | 2 | 3581–3594, 3775 |
| `programCell` | 4 | 2 | 5524, 5583–5592 |
| `sectionTitleContainer-cards` | 4 | 2 | 4871–4898, 4962 |
| `toast` | 4 | 2 | 4984, 6894–6933 |
| `cardOverlayButtonIcon` | 3 | 2 | 977–989, 1065 |
| `castCollapsible` | 3 | 2 | 791, 3429–3438 |
| `chevron_right` | 3 | 2 | 4925, 4955–4974 |
| `detailPageSecondaryContainer` | 3 | 2 | 1573–1598, 1685 |
| `emby-scrollbuttons` | 3 | 2 | 1748–1753, 8044 |
| `emby-scrollbuttons-button` | 3 | 2 | 1757, 8051–8058 |
| `guestCastContent` | 3 | 2 | 791, 3429–3438 |
| `guide-channelHeaderCell` | 3 | 2 | 598, 5558–5574 |
| `headerUserButton` | 3 | 2 | 520–533, 4823 |
| `itemMiscInfo` | 3 | 2 | 3225, 7740–7746 |
| `listItemIcon` | 3 | 2 | 3852–3856, 4511 |
| `noHeaderRight` | 3 | 2 | 1607, 5764–5768 |
| `nowPlayingButtonsContainer` | 3 | 2 | 5976, 6081–6092 |
| `show-animation` | 3 | 2 | 775, 6832–6847 |
| `backdropImageFadeIn` | 2 | 2 | 2630, 7728 |
| `book` | 2 | 2 | 1919, 2414 |
| `btnDeleteImage` | 2 | 2 | 3598, 3820 |
| `cardContent` | 2 | 2 | 791, 823 |
| `cardOverlayButton-hover` | 2 | 2 | 878, 999 |
| `check` | 2 | 2 | 3411, 3650 |
| `collapseContent` | 2 | 2 | 3340, 3837 |
| `collectionItemsContainer` | 2 | 2 | 1695, 4738 |
| `css` | 2 | 2 | 775, 3058 |
| `editorsChoiceItemLogo` | 2 | 2 | 7996, 8083 |
| `editorsChoiceItemOverview` | 2 | 2 | 7978, 8062 |
| `formDialogFooter-clear` | 2 | 2 | 3335, 3838 |
| `guide-programNameCaret` | 2 | 2 | 271, 5540 |
| `headroom` | 2 | 2 | 6332, 6369 |
| `indicator` | 2 | 2 | 751, 3536 |
| `jellyseerr-card` | 2 | 2 | 7256, 7952 |
| `listItemButton` | 2 | 2 | 999, 8318 |
| `mdl-radio__focus-circle` | 2 | 2 | 591, 8335 |
| `mdl-radio__inner-circle` | 2 | 2 | 591, 8330 |
| `mdl-radio__outer-circle` | 2 | 2 | 591, 8330 |
| `navMenuOption-selected` | 2 | 2 | 4516, 7185 |
| `nowPlayingAlbum` | 2 | 2 | 6067, 6208 |
| `nowPlayingArtist` | 2 | 2 | 6067, 6213 |
| `nowPlayingInfoControls` | 2 | 2 | 6031, 6076 |
| `nowPlayingSongName` | 2 | 2 | 6062, 6202 |
| `org` | 2 | 2 | 3022, 3052 |
| `page` | 2 | 2 | 2572, 6953 |
| `paperList` | 2 | 2 | 800, 3848 |
| `playlist` | 2 | 2 | 4331, 5994 |
| `programCell-active` | 2 | 2 | 5544, 8288 |
| `programSecondaryTitle` | 2 | 2 | 271, 5592 |
| `py` | 2 | 2 | 1, 8345 |
| `queue` | 2 | 2 | 1919, 2414 |
| `reactRoot` | 2 | 2 | 5768, 6761 |
| `recordingFields` | 2 | 2 | 4556, 4693 |
| `runtime` | 2 | 2 | 5928, 5956 |
| `scss` | 2 | 2 | 3460, 3958 |
| `sidebarHeader` | 2 | 2 | 3939, 7191 |
| `tagline` | 2 | 2 | 2480, 4612 |
| `upNextDialog-title` | 2 | 2 | 5014, 5048 |
| `vertical-list` | 2 | 2 | 1730, 7877 |
| `vertical-wrap` | 2 | 2 | 720, 1695 |
| `videoOsdBottom` | 2 | 2 | 2976, 6312 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2976, 6312 |
| `userPreferencesPage` | 12 | 1 | 7773–7857 |
| `nowPlayingPageImageAudio` | 11 | 1 | 6042–6097 |
| `xfusionEpisodes` | 10 | 1 | 8212–8265 |
| `cardOverlayButton-br` | 8 | 1 | 977–1065 |
| `checkboxContainer` | 7 | 1 | 3417–3454 |
| `mc-strip` | 7 | 1 | 7462–7506 |
| `overflowPortraitCard` | 7 | 1 | 7462–7506 |
| `streaming-lookup-container` | 6 | 1 | 3077–3119 |
| `trackSelectionFieldContainer` | 6 | 1 | 4575–4598 |
| `xfSeason` | 6 | 1 | 8212–8237 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8027–8058 |
| `emby-select-withcolor` | 5 | 1 | 5258–5319 |
| `innerCardFooter` | 5 | 1 | 3230–3259 |
| `itemProgressBar` | 5 | 1 | 2687–2710 |
| `chapterCardImageContainer` | 4 | 1 | 3230–3259 |
| `endTimeText` | 4 | 1 | 5928–5956 |
| `overview-controls` | 4 | 1 | 3203–3215 |
| `startTimeText` | 4 | 1 | 5928–5950 |
| `unairedIndicator` | 4 | 1 | 7124–7145 |
| `xfEp` | 4 | 1 | 8246–8265 |
| `backgroundProgress` | 3 | 1 | 2698–2710 |
| `button-flat` | 3 | 1 | 2957–2967 |
| `cardIndicators` | 3 | 1 | 3521–3531 |
| `cardOverlayFab-primary` | 3 | 1 | 969–989 |
| `content` | 3 | 1 | 4641–4669 |
| `emby-select` | 3 | 1 | 5258–5278 |
| `fab` | 3 | 1 | 3618–3631 |
| `listChildrenCollapsible` | 3 | 1 | 4683–4698 |
| `mc-arrow-prev` | 3 | 1 | 7477–7511 |
| `mdl-slider-background-flex` | 3 | 1 | 2789–2802 |
| `mediaInfoCriticRating` | 3 | 1 | 1829–1838 |
| `missingIndicator` | 3 | 1 | 7124–7141 |
| `nextUpSection` | 3 | 1 | 4678–4698 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5980–5990 |
| `playbackProgress` | 3 | 1 | 2698–2710 |
| `transcodingProgress` | 3 | 1 | 2698–2710 |
