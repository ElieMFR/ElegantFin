# Index des composants — ElegantFin Cinema Edition v1.6.3

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.3.css` — 7970 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2345–2363, 2399, 6653, 6683–6693, 6829, 6906–6925, 7035–7054, 7093–7100, 7257, 7925 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2363, 3428, 3550, 3624, 5717, 6667–6693, 6766, 6906, 7062–7100, 7699 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5867–5871, 5951, 6659, 6766, 6803, 6906–6925, 7084 |
| `material-icons` | 17 | 12 | 324–343, 1654, 1747, 1800, 3385, 3624–3630, 3749, 3871, 4356, 4886, 4916–4935, 5553 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2196, 2756, 3189, 3533, 5553, 6508, 6848, 7110 |
| `skinHeader` | 20 | 10 | 260, 1597, 3853–3867, 4198–4236, 5725–5729, 6192–6200, 6266–6298, 6750, 6881, 7639 |
| `nameContainer` | 30 | 9 | 640, 2132–2155, 2196, 2235–2282, 2319, 2350–2354, 5313–5366, 7528–7579, 7938 |
| `itemDetailPage` | 24 | 9 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108–2124, 2412, 4481, 4772, 7528–7579 |
| `subtitle` | 21 | 8 | 1909–1919, 2012–2016, 2114–2137, 2196, 2291–2301, 2412, 5374–5407, 7528–7579 |
| `detailPageWrapperContainer` | 17 | 8 | 640, 1508–1518, 1947, 2096, 2132–2155, 2196, 2235–2282, 2350 |
| `backdropCard` | 14 | 8 | 913–919, 1044, 1909–1919, 2039, 2108–2124, 2354–2363, 2390, 2695 |
| `cardBox` | 13 | 8 | 387–464, 703, 851, 955, 6653, 6906, 7318, 7925 |
| `emby-button` | 12 | 8 | 579–628, 3157–3164, 3572, 3605, 3707, 4382, 5069, 5121 |
| `parentName` | 25 | 7 | 640, 2137–2155, 2196, 2235–2282, 5319–5366, 5435, 7528–7579 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5871, 6677, 6803–6838, 6906, 7318 |
| `loginPage` | 21 | 7 | 3700–3717, 5729–5756, 5793–5812, 5846–5871, 6700, 6746, 7073–7100 |
| `listItem` | 20 | 7 | 269, 596, 2367, 4276–4302, 4333–4373, 7295–7312, 7944–7950 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3913, 4343, 4373, 4463–4468, 6980–6991 |
| `nowPlayingBar` | 7 | 7 | 285, 2956, 6003, 6716, 6797, 6866, 7262 |
| `detailLogo` | 22 | 6 | 640, 1936–2016, 2108–2155, 2196, 2235–2282, 2350 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3634–3679, 3726–3749, 5069, 7392–7397 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6339–6350, 6400–6417, 7651 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3325–3345, 5069, 5205 |
| `verticalSection` | 11 | 6 | 1658, 2582–2587, 4772, 6547, 6759, 7110 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4236, 6172–6177, 6356, 6400–6422 |
| `person` | 9 | 6 | 1909–1932, 2108–2124, 2354, 2399–2408, 3817, 7523 |
| `mainDrawer` | 7 | 6 | 2921, 3881, 4211, 6700–6716, 6967, 7006 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4094, 4837, 4864, 5788 |
| `detailButton` | 15 | 5 | 543–596, 3615–3679, 3749, 5069, 7392–7397 |
| `osdHeader` | 14 | 5 | 1631–1645, 6144–6200, 6266–6298, 6750, 7262 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7262, 7295 |
| `cardImageIcon` | 8 | 5 | 379–383, 2354–2363, 2422, 3412, 5951 |
| `headerTop` | 8 | 5 | 2016, 4198–4211, 6167, 6258–6275, 6309–6313 |
| `visualCardBox` | 8 | 5 | 387, 790–803, 829–834, 955, 7925 |
| `semiTransparent` | 7 | 5 | 1593, 3853–3867, 5725, 6160–6181, 6217 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2695 |
| `raised` | 6 | 5 | 596, 669–680, 3572, 3605, 7869 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3853, 5725, 6144, 6181 |
| `detailImageContainer` | 22 | 4 | 1909–1932, 2027–2124, 2341–2363, 2390–2408 |
| `itemName` | 11 | 4 | 640, 5319–5366, 5453–5470, 7938 |
| `backdropImage` | 10 | 4 | 2482–2510, 2537–2541, 6646, 6766–6774 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4820–4828, 4874–4886, 4916–4935 |
| `button-link` | 9 | 4 | 596–628, 2907–2916, 2976–2986, 7491 |
| `button-submit` | 9 | 4 | 3700–3717, 3793, 5846–5860, 7414–7429 |
| `emby-scroller` | 9 | 4 | 1663, 1696–1702, 7010–7054, 7245–7257 |
| `skip-button` | 9 | 4 | 596, 3680, 5045–5079, 5105–5123 |
| `backgroundContainer` | 8 | 4 | 1987, 2124, 2474, 2515–2533 |
| `cardText-first` | 8 | 4 | 873, 3391–3417, 5932, 7584–7603 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7523 |
| `mediaInfoItem` | 8 | 4 | 1757–1800, 4365, 6848, 7381–7387 |
| `playedIndicator` | 7 | 4 | 731–742, 3515, 6906–6925, 6962 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3417–3421, 6821–6829 |
| `skinHeader-blurred` | 6 | 4 | 5725, 6160–6167, 6881, 7262–7281 |
| `squareCard` | 6 | 4 | 813, 2354, 2390–2408, 5817–5821 |
| `cardText` | 5 | 4 | 873–883, 3417, 7089, 7584 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2570, 6759 |
| `endsAt` | 5 | 4 | 1778, 4365, 6848, 7381–7387 |
| `musicParentName` | 5 | 4 | 1909, 2124, 2412, 5435–5444 |
| `appfooter` | 4 | 4 | 285, 2638, 6786, 7262 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4772 |
| `mediaInfoOfficialRating` | 4 | 4 | 1778, 4365, 6848, 7381 |
| `upNextContainer` | 10 | 3 | 4952–4970, 4996–5022, 6700–6739 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3357, 3385–3428 |
| `detail-clamp-text` | 8 | 3 | 3124–3151, 3177–3181, 7908 |
| `editorsChoiceHeroMode` | 8 | 3 | 6508–6547, 7699–7715, 7744 |
| `emby-checkbox` | 8 | 3 | 3362, 3399–3403, 3452–3487 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3399–3403, 3433–3452, 3482 |
| `pageTitle` | 8 | 3 | 1606–1645, 6192, 6298 |
| `sliderContainer` | 8 | 3 | 2756, 2782–2820, 2857–2864 |
| `headerButton` | 7 | 3 | 518–596, 5069, 6291 |
| `withBackdrop` | 7 | 3 | 2124, 2474, 2515–2533 |
| `detailSectionContent` | 6 | 3 | 3189, 4563–4573, 4649–4659 |
| `listItemBodyText` | 6 | 3 | 4297–4316, 4356, 7312 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4276–4287, 4333, 6731 |
| `album` | 5 | 3 | 2108–2124, 2359–2363, 2399 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2306, 6889 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3774, 6408–6422 |
| `guideProgramName` | 5 | 3 | 5494–5505, 5548–5553, 7920 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6192, 6339–6350 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3395, 5927–5932 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4297–4302, 6040–6046, 6632 |
| `secondary` | 5 | 3 | 269, 4306–4316, 4356 |
| `cardPadder` | 4 | 3 | 383, 955, 3408–3412 |
| `folder` | 4 | 3 | 1838–1843, 3533, 3588 |
| `formDialogFooter` | 4 | 3 | 3309, 3799, 7329–7353 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2306, 2334 |
| `listItemImage` | 4 | 3 | 2672–2677, 4270, 7312 |
| `programGuideSection` | 4 | 3 | 2367–2382, 4659, 4686 |
| `cardFooter` | 3 | 3 | 3428, 6803, 6838 |
| `collectionItems` | 3 | 3 | 1685, 4659, 4695 |
| `defaultCardBackground` | 3 | 3 | 3550, 5947, 6046 |
| `editorsChoiceContainer` | 3 | 3 | 6508, 6547, 7610 |
| `editorsChoiceItemBanner` | 3 | 3 | 6508, 6541, 7281 |
| `formDialogFooterItem` | 3 | 3 | 3309, 3583, 3726 |
| `formDialogHeader` | 3 | 3 | 3799, 7262, 7329 |
| `iconOsd` | 3 | 3 | 5703, 7262, 7329 |
| `live_tv` | 3 | 3 | 1909, 2399, 3817 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4472, 4780 |
| `playerStats` | 3 | 3 | 5703, 7329, 7365 |
| `readOnlyContent` | 3 | 3 | 3825, 5806, 6448 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4837, 4923 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4695 |
| `splide` | 3 | 3 | 6508, 7659, 7699 |
| `tsx` | 3 | 3 | 1044, 4198, 4240 |
| `itemExternalLinks` | 13 | 2 | 2969–3044, 3189 |
| `checkboxOutline` | 12 | 2 | 3362–3403, 3434–3487 |
| `mdl-slider` | 11 | 2 | 2752, 2805–2880 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `divUsers` | 7 | 2 | 5817–5821, 7073–7100 |
| `homePage` | 7 | 2 | 4198–4236, 6439 |
| `countIndicator` | 6 | 2 | 722–749, 7329–7353 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2306 |
| `detailsGroupItem` | 6 | 2 | 4525, 4596–4630 |
| `headerLeft` | 6 | 2 | 1612–1645, 6563 |
| `itemDetailsGroup` | 6 | 2 | 4580–4614, 4654–4659 |
| `selectionCommandsPanel` | 6 | 2 | 3319–3353, 7262 |
| `trackSelections` | 6 | 2 | 4494–4525, 4654–4659 |
| `actionSheetContent` | 5 | 2 | 4410–4414, 6700–6739 |
| `detailSection` | 5 | 2 | 4481–4490, 4639–4659 |
| `dialog` | 5 | 2 | 3241–3251, 6700–6739 |
| `dialog-fullscreen` | 5 | 2 | 3251, 6700–6739 |
| `emby-textarea` | 5 | 2 | 5210–5229, 5255–5272 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7329–7353 |
| `mainDetailButtons` | 5 | 2 | 3749–3762, 7392–7397 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2929, 6980–6997 |
| `manualLoginForm` | 5 | 2 | 5788–5832, 5877 |
| `overview-expand` | 5 | 2 | 3157–3181, 4563 |
| `videoIndicator` | 5 | 2 | 3522–3546, 7329 |
| `visualLoginForm` | 5 | 2 | 5788–5832, 5877 |
| `withSectionTabs` | 5 | 2 | 2524–2541, 6167 |
| `alphaPickerButton` | 4 | 2 | 596, 4710–4722 |
| `editorsChoiceHeight-500` | 4 | 2 | 7699–7715, 7744 |
| `emby-input` | 4 | 2 | 5219–5229, 5255–5272 |
| `listViewUserDataButtons` | 4 | 2 | 1066–1070, 7944–7950 |
| `mdl-radio__button` | 4 | 2 | 589, 7957–7967 |
| `mdl-radio__circles` | 4 | 2 | 589, 7957–7967 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7329 |
| `play_arrow` | 4 | 2 | 3555–3568, 3749 |
| `programCell` | 4 | 2 | 5485, 5544–5553 |
| `sectionTitleContainer-cards` | 4 | 2 | 4832–4859, 4923 |
| `toast` | 4 | 2 | 4945, 6700–6739 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3403–3412 |
| `chevron_right` | 3 | 2 | 4886, 4916–4935 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7676 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7683–7690 |
| `guestCastContent` | 3 | 2 | 781, 3403–3412 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5519–5535 |
| `guide-date-tab-button` | 3 | 2 | 596, 3774–3782 |
| `headerUserButton` | 3 | 2 | 518–531, 4784 |
| `itemMiscInfo` | 3 | 2 | 3199, 7381–7387 |
| `listItemIcon` | 3 | 2 | 3813–3817, 4472 |
| `noHeaderRight` | 3 | 2 | 1597, 5725–5729 |
| `overview` | 3 | 2 | 3177–3181, 4573 |
| `backdropImageFadeIn` | 2 | 2 | 2615, 7369 |
| `book` | 2 | 2 | 1909, 2399 |
| `btnDeleteImage` | 2 | 2 | 3572, 3788 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3385, 3624 |
| `collapseContent` | 2 | 2 | 3314, 3798 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4699 |
| `editorsChoiceItemLogo` | 2 | 2 | 7628, 7715 |
| `editorsChoiceItemOverview` | 2 | 2 | 7610, 7694 |
| `formDialogFooter-clear` | 2 | 2 | 3309, 3799 |
| `guide-programNameCaret` | 2 | 2 | 269, 5501 |
| `headroom` | 2 | 2 | 6155, 6192 |
| `indicator` | 2 | 2 | 749, 3510 |
| `jellyseerr-card` | 2 | 2 | 7062, 7584 |
| `listItemButton` | 2 | 2 | 989, 7950 |
| `mc-row` | 2 | 2 | 398, 7180 |
| `mdl-radio__focus-circle` | 2 | 2 | 589, 7967 |
| `mdl-radio__inner-circle` | 2 | 2 | 589, 7962 |
| `mdl-radio__outer-circle` | 2 | 2 | 589, 7962 |
| `navMenuOption-selected` | 2 | 2 | 4477, 6991 |
| `nowPlayingInfoContainer` | 2 | 2 | 2960, 5977 |
| `org` | 2 | 2 | 2996, 3026 |
| `page` | 2 | 2 | 2557, 6759 |
| `paperList` | 2 | 2 | 790, 3809 |
| `playlist` | 2 | 2 | 4292, 5955 |
| `programCell-active` | 2 | 2 | 5505, 7920 |
| `programSecondaryTitle` | 2 | 2 | 269, 5553 |
| `queue` | 2 | 2 | 1909, 2399 |
| `reactRoot` | 2 | 2 | 5729, 6569 |
| `recordingFields` | 2 | 2 | 4517, 4654 |
| `runtime` | 2 | 2 | 5889, 5917 |
| `scss` | 2 | 2 | 3434, 3919 |
| `sidebarHeader` | 2 | 2 | 3900, 6997 |
| `tagline` | 2 | 2 | 2465, 4573 |
| `upNextDialog-title` | 2 | 2 | 4975, 5009 |
| `vertical-list` | 2 | 2 | 1720, 7518 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2952, 6135 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2952, 6135 |
| `userPreferencesPage` | 12 | 1 | 7414–7498 |
| `xfusionEpisodes` | 10 | 1 | 7844–7897 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3391–3428 |
| `streaming-lookup-container` | 6 | 1 | 3051–3093 |
| `trackSelectionFieldContainer` | 6 | 1 | 4536–4559 |
| `xfSeason` | 6 | 1 | 7844–7869 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7659–7690 |
| `emby-select-withcolor` | 5 | 1 | 5219–5280 |
| `innerCardFooter` | 5 | 1 | 3204–3233 |
| `itemProgressBar` | 5 | 1 | 2672–2695 |
| `chapterCardImageContainer` | 4 | 1 | 3204–3233 |
| `endTimeText` | 4 | 1 | 5889–5917 |
| `overview-controls` | 4 | 1 | 3177–3189 |
| `startTimeText` | 4 | 1 | 5889–5911 |
| `unairedIndicator` | 4 | 1 | 6930–6951 |
| `xfEp` | 4 | 1 | 7878–7897 |
| `backgroundProgress` | 3 | 1 | 2683–2695 |
| `button-flat` | 3 | 1 | 2933–2943 |
| `cardIndicators` | 3 | 1 | 3495–3505 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 3002–3020 |
| `content` | 3 | 1 | 4602–4630 |
| `emby-select` | 3 | 1 | 5219–5239 |
| `fab` | 3 | 1 | 3592–3605 |
| `listChildrenCollapsible` | 3 | 1 | 4644–4659 |
| `mdl-slider-background-flex` | 3 | 1 | 2774–2787 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `missingIndicator` | 3 | 1 | 6930–6947 |
| `nextUpSection` | 3 | 1 | 4639–4659 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5941–5951 |
| `playbackProgress` | 3 | 1 | 2683–2695 |
| `transcodingProgress` | 3 | 1 | 2683–2695 |
