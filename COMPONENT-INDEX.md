# Index des composants — ElegantFin Cinema Edition v1.6.12

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.12.css` — 8295 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 41 | 18 | 387–475, 703, 773, 821, 1485–1505, 2035–2068, 2095–2099, 2355–2373, 2409, 6093, 6814, 6844–6854, 6990, 7067–7086, 7196–7215, 7254–7261, 7573, 8250 |
| `cardScalable` | 32 | 15 | 387, 417, 463–475, 763–811, 837–876, 2373, 3449, 3571, 3645, 5738, 6828–6854, 6927, 7067, 7223–7261, 8024 |
| `cardImageContainer` | 21 | 13 | 398, 458, 789, 817–846, 876, 934–958, 5888–5892, 5972, 6820, 6927, 6964, 7067–7086, 7245 |
| `material-icons` | 17 | 12 | 324–343, 1662, 1755, 1808, 3406, 3645–3651, 3770, 3892, 4377, 4907, 4937–4956, 5574 |
| `js` | 12 | 11 | 285–297, 1605, 1671, 2206, 2766, 3210, 3554, 5574, 6667, 7009, 7271 |
| `itemDetailPage` | 26 | 10 | 1538, 1671–1693, 1917–1991, 2020–2024, 2116–2134, 2422, 2988, 4502, 4793, 7844–7904 |
| `skinHeader` | 20 | 10 | 260, 1605, 3874–3888, 4219–4257, 5746–5750, 6351–6359, 6425–6457, 6911, 7042, 7964 |
| `nameContainer` | 31 | 9 | 640, 2142–2165, 2206, 2245–2292, 2329, 2360–2364, 5334–5387, 7844–7904, 8263 |
| `backdropCard` | 15 | 9 | 921–927, 1052, 1917–1927, 2047, 2116–2134, 2364–2373, 2400, 2705, 7894 |
| `cardBox` | 14 | 9 | 387–464, 703, 773, 859, 963, 6814, 7067, 7634, 8250 |
| `subtitle` | 22 | 8 | 1917–1927, 2020–2024, 2122–2147, 2206, 2301–2311, 2422, 5395–5428, 7844–7904 |
| `detailPageWrapperContainer` | 17 | 8 | 640, 1516–1526, 1955, 2104, 2142–2165, 2206, 2245–2292, 2360 |
| `emby-button` | 12 | 8 | 579–628, 3178–3185, 3593, 3626, 3728, 4403, 5090, 5142 |
| `parentName` | 26 | 7 | 640, 2147–2165, 2206, 2245–2292, 5340–5387, 5456, 7844–7904 |
| `card-hoverable` | 22 | 7 | 475, 837–927, 5892, 6838, 6964–6999, 7067, 7634 |
| `loginPage` | 21 | 7 | 3721–3738, 5750–5777, 5814–5833, 5867–5892, 6861, 6907, 7234–7261 |
| `listItem` | 20 | 7 | 269, 596, 2377, 4297–4323, 4354–4394, 7611–7628, 8269–8275 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3934, 4364, 4394, 4484–4489, 7141–7152 |
| `paper-icon-button-light` | 12 | 7 | 543–596, 1662, 1755, 3346–3366, 5090, 5226, 6074 |
| `nowPlayingBar` | 7 | 7 | 285, 2975, 6162, 6877, 6958, 7027, 7578 |
| `detailLogo` | 22 | 6 | 640, 1944–2024, 2116–2165, 2206, 2245–2292, 2360 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3655–3700, 3747–3770, 5090, 7708–7713 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1038, 6498–6509, 6559–6576, 7976 |
| `verticalSection` | 11 | 6 | 1666, 2592–2597, 4793, 6706, 6920, 7271 |
| `sectionTabs` | 10 | 6 | 1038, 1724, 4257, 6331–6336, 6515, 6559–6581 |
| `person` | 9 | 6 | 1917–1940, 2116–2134, 2364, 2409–2418, 3838, 7839 |
| `mainDrawer` | 7 | 6 | 2940, 3902, 4232, 6861–6877, 7128, 7167 |
| `sectionTitle` | 7 | 6 | 1666, 1734–1741, 4115, 4858, 4885, 5809 |
| `detailImageContainer` | 23 | 5 | 1917–1940, 2035–2134, 2351–2373, 2400–2418, 7894 |
| `detailButton` | 15 | 5 | 543–596, 3636–3700, 3770, 5090, 7708–7713 |
| `osdHeader` | 14 | 5 | 1639–1653, 6303–6359, 6425–6457, 6911, 7578 |
| `cardOverlayContainer` | 12 | 5 | 895–927, 967–987, 1070, 7578, 7611 |
| `cardText-first` | 9 | 5 | 881, 3412–3438, 5953, 6093, 7909–7928 |
| `visualCardBox` | 9 | 5 | 387, 773–811, 837–842, 963, 8250 |
| `cardImageIcon` | 8 | 5 | 379–383, 2364–2373, 2432, 3433, 5972 |
| `headerTop` | 8 | 5 | 2024, 4219–4232, 6326, 6417–6434, 6468–6472 |
| `semiTransparent` | 7 | 5 | 1601, 3874–3888, 5746, 6319–6340, 6376 |
| `portraitCard` | 6 | 5 | 1052, 1136, 1846–1851, 2095, 2705 |
| `raised` | 6 | 5 | 596, 669–680, 3593, 3626, 8194 |
| `skinHeader-withBackground` | 5 | 5 | 1601, 3874, 5746, 6303, 6340 |
| `itemName` | 11 | 4 | 640, 5340–5387, 5474–5491, 8263 |
| `backdropImage` | 10 | 4 | 2492–2520, 2547–2551, 6805, 6927–6935 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4841–4849, 4895–4907, 4937–4956 |
| `button-link` | 9 | 4 | 596–628, 2926–2935, 2997–3007, 7807 |
| `button-submit` | 9 | 4 | 3721–3738, 3814, 5867–5881, 7730–7745 |
| `emby-scroller` | 9 | 4 | 1671, 1704–1710, 7171–7215, 7561–7573 |
| `skip-button` | 9 | 4 | 596, 3701, 5066–5100, 5126–5144 |
| `backgroundContainer` | 8 | 4 | 1995, 2134, 2484, 2525–2543 |
| `detailRibbon` | 8 | 4 | 1563–1587, 1761, 1846–1858, 7839 |
| `mediaInfoItem` | 8 | 4 | 1765–1808, 4386, 7009, 7697–7703 |
| `playedIndicator` | 7 | 4 | 731–742, 3536, 7067–7086, 7123 |
| `cardText-secondary` | 6 | 4 | 269, 881, 3438–3442, 6982–6990 |
| `skinHeader-blurred` | 6 | 4 | 5746, 6319–6326, 7042, 7578–7597 |
| `squareCard` | 6 | 4 | 821, 2364, 2400–2418, 5838–5842 |
| `cardText` | 5 | 4 | 881–891, 3438, 7250, 7909 |
| `emby-scroller-container` | 5 | 4 | 1666–1671, 1704, 2580, 6920 |
| `endsAt` | 5 | 4 | 1786, 4386, 7009, 7697–7703 |
| `musicParentName` | 5 | 4 | 1917, 2134, 2422, 5456–5465 |
| `appfooter` | 4 | 4 | 285, 2648, 6947, 7578 |
| `itemsContainer` | 4 | 4 | 703, 1693, 1728, 4793 |
| `mediaInfoOfficialRating` | 4 | 4 | 1786, 4386, 7009, 7697 |
| `nowPlayingInfoContainer` | 13 | 3 | 2979, 5998, 6024–6079 |
| `mc-row` | 11 | 3 | 398, 7341, 7421–7476 |
| `upNextContainer` | 10 | 3 | 4973–4991, 5017–5043, 6861–6900 |
| `itemSelectionPanel` | 9 | 3 | 850–854, 3378, 3406–3449 |
| `detail-clamp-text` | 8 | 3 | 3145–3172, 3198–3202, 8233 |
| `editorsChoiceHeroMode` | 8 | 3 | 6667–6706, 8024–8040, 8069 |
| `emby-checkbox` | 8 | 3 | 3383, 3420–3424, 3473–3508 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3420–3424, 3454–3473, 3503 |
| `pageTitle` | 8 | 3 | 1614–1653, 6351, 6457 |
| `sliderContainer` | 8 | 3 | 2766, 2792–2830, 2876–2883 |
| `headerButton` | 7 | 3 | 518–596, 5090, 6450 |
| `withBackdrop` | 7 | 3 | 2134, 2484, 2525–2543 |
| `album` | 6 | 3 | 2116–2134, 2369–2373, 2409 |
| `detailSectionContent` | 6 | 3 | 3210, 4584–4594, 4670–4680 |
| `dialog` | 6 | 3 | 3262–3272, 6805, 6861–6900 |
| `listItemBodyText` | 6 | 3 | 4318–4337, 4377, 7628 |
| `scrollX` | 6 | 3 | 369, 1671, 1704–1724 |
| `actionSheetMenuItem` | 5 | 3 | 4297–4308, 4354, 6892 |
| `detailPagePrimaryContent` | 5 | 3 | 1576–1592, 2316, 7050 |
| `emby-tab-button-active` | 5 | 3 | 1038, 3795, 6567–6581 |
| `guideProgramName` | 5 | 3 | 5515–5526, 5569–5574, 8245 |
| `noHomeButtonHeader` | 5 | 3 | 1605, 6351, 6498–6509 |
| `overflowBackdropCard` | 5 | 3 | 921–927, 3416, 5948–5953 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4318–4323, 6199–6205, 6791 |
| `secondary` | 5 | 3 | 269, 4327–4337, 4377 |
| `cardPadder` | 4 | 3 | 383, 963, 3429–3433 |
| `folder` | 4 | 3 | 1846–1851, 3554, 3609 |
| `formDialogFooter` | 4 | 3 | 3330, 3820, 7645–7669 |
| `infoWrapper` | 4 | 3 | 2074–2079, 2316, 2344 |
| `listItemImage` | 4 | 3 | 2682–2687, 4291, 7628 |
| `overview` | 4 | 3 | 3198–3202, 4594, 6085 |
| `programGuideSection` | 4 | 3 | 2377–2392, 4680, 4707 |
| `cardFooter` | 3 | 3 | 3449, 6964, 6999 |
| `collectionItems` | 3 | 3 | 1693, 4680, 4716 |
| `defaultCardBackground` | 3 | 3 | 3571, 5968, 6205 |
| `editorsChoiceContainer` | 3 | 3 | 6667, 6706, 7935 |
| `editorsChoiceItemBanner` | 3 | 3 | 6667, 6700, 7597 |
| `formDialogFooterItem` | 3 | 3 | 3330, 3604, 3747 |
| `formDialogHeader` | 3 | 3 | 3820, 7578, 7645 |
| `iconOsd` | 3 | 3 | 5724, 7578, 7645 |
| `live_tv` | 3 | 3 | 1917, 2409, 3838 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4493, 4801 |
| `playerStats` | 3 | 3 | 5724, 7645, 7681 |
| `readOnlyContent` | 3 | 3 | 3846, 5827, 6607 |
| `sectionTitle-cards` | 3 | 3 | 1666, 4858, 4944 |
| `sectionTitleContainer` | 3 | 3 | 1693, 1751, 4716 |
| `splide` | 3 | 3 | 6667, 7984, 8024 |
| `tsx` | 3 | 3 | 1052, 4219, 4261 |
| `itemExternalLinks` | 13 | 2 | 2988–3065, 3210 |
| `checkboxOutline` | 12 | 2 | 3383–3424, 3455–3508 |
| `mdl-slider` | 12 | 2 | 2762, 2815–2899 |
| `mc-strip-wrap` | 10 | 2 | 7341, 7421–7476 |
| `itemBackdrop` | 9 | 2 | 1888–1940, 2104 |
| `divUsers` | 7 | 2 | 5838–5842, 7234–7261 |
| `homePage` | 7 | 2 | 4219–4257, 6598 |
| `countIndicator` | 6 | 2 | 722–749, 7645–7669 |
| `detailPagePrimaryContainer` | 6 | 2 | 1550–1592, 2316 |
| `detailsGroupItem` | 6 | 2 | 4546, 4617–4651 |
| `headerLeft` | 6 | 2 | 1620–1653, 6722 |
| `itemDetailsGroup` | 6 | 2 | 4601–4635, 4675–4680 |
| `selectionCommandsPanel` | 6 | 2 | 3340–3374, 7578 |
| `trackSelections` | 6 | 2 | 4515–4546, 4675–4680 |
| `actionSheetContent` | 5 | 2 | 4431–4435, 6861–6900 |
| `detailSection` | 5 | 2 | 4502–4511, 4660–4680 |
| `dialog-fullscreen` | 5 | 2 | 3272, 6861–6900 |
| `emby-textarea` | 5 | 2 | 5231–5250, 5276–5293 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7645–7669 |
| `mainDetailButtons` | 5 | 2 | 3770–3783, 7708–7713 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2948, 7141–7158 |
| `manualLoginForm` | 5 | 2 | 5809–5853, 5898 |
| `mc-arrow` | 5 | 2 | 7341, 7421–7471 |
| `overview-expand` | 5 | 2 | 3178–3202, 4584 |
| `videoIndicator` | 5 | 2 | 3543–3567, 7645 |
| `visualLoginForm` | 5 | 2 | 5809–5853, 5898 |
| `withSectionTabs` | 5 | 2 | 2534–2551, 6326 |
| `alphaPickerButton` | 4 | 2 | 596, 4731–4743 |
| `editorsChoiceHeight-500` | 4 | 2 | 8024–8040, 8069 |
| `emby-input` | 4 | 2 | 5240–5250, 5276–5293 |
| `listViewUserDataButtons` | 4 | 2 | 1074–1078, 8269–8275 |
| `mdl-radio__button` | 4 | 2 | 589, 8282–8292 |
| `mdl-radio__circles` | 4 | 2 | 589, 8282–8292 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7645 |
| `play_arrow` | 4 | 2 | 3576–3589, 3770 |
| `programCell` | 4 | 2 | 5506, 5565–5574 |
| `sectionTitleContainer-cards` | 4 | 2 | 4853–4880, 4944 |
| `toast` | 4 | 2 | 4966, 6861–6900 |
| `cardOverlayButtonIcon` | 3 | 2 | 975–987, 1063 |
| `castCollapsible` | 3 | 2 | 789, 3424–3433 |
| `chevron_right` | 3 | 2 | 4907, 4937–4956 |
| `detailPageSecondaryContainer` | 3 | 2 | 1571–1596, 1683 |
| `emby-scrollbuttons` | 3 | 2 | 1746–1751, 8001 |
| `emby-scrollbuttons-button` | 3 | 2 | 1755, 8008–8015 |
| `guestCastContent` | 3 | 2 | 789, 3424–3433 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5540–5556 |
| `guide-date-tab-button` | 3 | 2 | 596, 3795–3803 |
| `headerUserButton` | 3 | 2 | 518–531, 4805 |
| `itemMiscInfo` | 3 | 2 | 3220, 7697–7703 |
| `listItemIcon` | 3 | 2 | 3834–3838, 4493 |
| `noHeaderRight` | 3 | 2 | 1605, 5746–5750 |
| `nowPlayingButtonsContainer` | 3 | 2 | 5958, 6063–6074 |
| `show-animation` | 3 | 2 | 773, 6799–6814 |
| `backdropImageFadeIn` | 2 | 2 | 2625, 7685 |
| `book` | 2 | 2 | 1917, 2409 |
| `btnDeleteImage` | 2 | 2 | 3593, 3809 |
| `cardContent` | 2 | 2 | 789, 821 |
| `cardOverlayButton-hover` | 2 | 2 | 876, 997 |
| `check` | 2 | 2 | 3406, 3645 |
| `collapseContent` | 2 | 2 | 3335, 3819 |
| `collectionItemsContainer` | 2 | 2 | 1693, 4720 |
| `css` | 2 | 2 | 773, 3053 |
| `editorsChoiceItemLogo` | 2 | 2 | 7953, 8040 |
| `editorsChoiceItemOverview` | 2 | 2 | 7935, 8019 |
| `formDialogFooter-clear` | 2 | 2 | 3330, 3820 |
| `guide-programNameCaret` | 2 | 2 | 269, 5522 |
| `headroom` | 2 | 2 | 6314, 6351 |
| `indicator` | 2 | 2 | 749, 3531 |
| `jellyseerr-card` | 2 | 2 | 7223, 7909 |
| `listItemButton` | 2 | 2 | 997, 8275 |
| `mdl-radio__focus-circle` | 2 | 2 | 589, 8292 |
| `mdl-radio__inner-circle` | 2 | 2 | 589, 8287 |
| `mdl-radio__outer-circle` | 2 | 2 | 589, 8287 |
| `navMenuOption-selected` | 2 | 2 | 4498, 7152 |
| `nowPlayingAlbum` | 2 | 2 | 6049, 6190 |
| `nowPlayingArtist` | 2 | 2 | 6049, 6195 |
| `nowPlayingInfoControls` | 2 | 2 | 6013, 6058 |
| `nowPlayingSongName` | 2 | 2 | 6044, 6184 |
| `org` | 2 | 2 | 3017, 3047 |
| `page` | 2 | 2 | 2567, 6920 |
| `paperList` | 2 | 2 | 798, 3830 |
| `playlist` | 2 | 2 | 4313, 5976 |
| `programCell-active` | 2 | 2 | 5526, 8245 |
| `programSecondaryTitle` | 2 | 2 | 269, 5574 |
| `queue` | 2 | 2 | 1917, 2409 |
| `reactRoot` | 2 | 2 | 5750, 6728 |
| `recordingFields` | 2 | 2 | 4538, 4675 |
| `runtime` | 2 | 2 | 5910, 5938 |
| `scss` | 2 | 2 | 3455, 3940 |
| `sidebarHeader` | 2 | 2 | 3921, 7158 |
| `tagline` | 2 | 2 | 2475, 4594 |
| `upNextDialog-title` | 2 | 2 | 4996, 5030 |
| `vertical-list` | 2 | 2 | 1728, 7834 |
| `vertical-wrap` | 2 | 2 | 718, 1693 |
| `videoOsdBottom` | 2 | 2 | 2971, 6294 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2971, 6294 |
| `userPreferencesPage` | 12 | 1 | 7730–7814 |
| `nowPlayingPageImageAudio` | 11 | 1 | 6024–6079 |
| `xfusionEpisodes` | 10 | 1 | 8169–8222 |
| `cardOverlayButton-br` | 8 | 1 | 975–1063 |
| `checkboxContainer` | 7 | 1 | 3412–3449 |
| `mc-strip` | 7 | 1 | 7427–7471 |
| `overflowPortraitCard` | 7 | 1 | 7427–7471 |
| `streaming-lookup-container` | 6 | 1 | 3072–3114 |
| `trackSelectionFieldContainer` | 6 | 1 | 4557–4580 |
| `xfSeason` | 6 | 1 | 8169–8194 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7984–8015 |
| `emby-select-withcolor` | 5 | 1 | 5240–5301 |
| `innerCardFooter` | 5 | 1 | 3225–3254 |
| `itemProgressBar` | 5 | 1 | 2682–2705 |
| `chapterCardImageContainer` | 4 | 1 | 3225–3254 |
| `endTimeText` | 4 | 1 | 5910–5938 |
| `overview-controls` | 4 | 1 | 3198–3210 |
| `startTimeText` | 4 | 1 | 5910–5932 |
| `unairedIndicator` | 4 | 1 | 7091–7112 |
| `xfEp` | 4 | 1 | 8203–8222 |
| `backgroundProgress` | 3 | 1 | 2693–2705 |
| `button-flat` | 3 | 1 | 2952–2962 |
| `cardIndicators` | 3 | 1 | 3516–3526 |
| `cardOverlayFab-primary` | 3 | 1 | 967–987 |
| `com` | 3 | 1 | 3023–3041 |
| `content` | 3 | 1 | 4623–4651 |
| `emby-select` | 3 | 1 | 5240–5260 |
| `fab` | 3 | 1 | 3613–3626 |
| `listChildrenCollapsible` | 3 | 1 | 4665–4680 |
| `mc-arrow-prev` | 3 | 1 | 7442–7476 |
| `mdl-slider-background-flex` | 3 | 1 | 2784–2797 |
| `mediaInfoCriticRating` | 3 | 1 | 1827–1836 |
| `missingIndicator` | 3 | 1 | 7091–7108 |
| `nextUpSection` | 3 | 1 | 4660–4680 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5962–5972 |
| `playbackProgress` | 3 | 1 | 2693–2705 |
| `transcodingProgress` | 3 | 1 | 2693–2705 |
