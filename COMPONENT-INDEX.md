# Index des composants — ElegantFin Cinema Edition v1.6.6

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.6.css` — 7991 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 40 | 17 | 387–475, 703, 773, 821, 1485–1505, 2035–2068, 2095–2099, 2355–2373, 2409, 6665, 6695–6705, 6841, 6918–6937, 7047–7066, 7105–7112, 7269, 7946 |
| `cardScalable` | 32 | 15 | 387, 417, 463–475, 763–811, 837–876, 2373, 3440, 3562, 3636, 5729, 6679–6705, 6778, 6918, 7074–7112, 7720 |
| `cardImageContainer` | 21 | 13 | 398, 458, 789, 817–846, 876, 934–958, 5879–5883, 5963, 6671, 6778, 6815, 6918–6937, 7096 |
| `material-icons` | 17 | 12 | 324–343, 1662, 1755, 1808, 3397, 3636–3642, 3761, 3883, 4368, 4898, 4928–4947, 5565 |
| `js` | 12 | 11 | 285–297, 1605, 1671, 2206, 2766, 3201, 3545, 5565, 6520, 6860, 7122 |
| `itemDetailPage` | 26 | 10 | 1538, 1671–1693, 1917–1991, 2020–2024, 2116–2134, 2422, 2979, 4493, 4784, 7540–7600 |
| `skinHeader` | 20 | 10 | 260, 1605, 3865–3879, 4210–4248, 5737–5741, 6204–6212, 6278–6310, 6762, 6893, 7660 |
| `nameContainer` | 31 | 9 | 640, 2142–2165, 2206, 2245–2292, 2329, 2360–2364, 5325–5378, 7540–7600, 7959 |
| `backdropCard` | 15 | 9 | 921–927, 1052, 1917–1927, 2047, 2116–2134, 2364–2373, 2400, 2705, 7590 |
| `cardBox` | 14 | 9 | 387–464, 703, 773, 859, 963, 6665, 6918, 7330, 7946 |
| `subtitle` | 22 | 8 | 1917–1927, 2020–2024, 2122–2147, 2206, 2301–2311, 2422, 5386–5419, 7540–7600 |
| `detailPageWrapperContainer` | 17 | 8 | 640, 1516–1526, 1955, 2104, 2142–2165, 2206, 2245–2292, 2360 |
| `emby-button` | 12 | 8 | 579–628, 3169–3176, 3584, 3617, 3719, 4394, 5081, 5133 |
| `parentName` | 26 | 7 | 640, 2147–2165, 2206, 2245–2292, 5331–5378, 5447, 7540–7600 |
| `card-hoverable` | 22 | 7 | 475, 837–927, 5883, 6689, 6815–6850, 6918, 7330 |
| `loginPage` | 21 | 7 | 3712–3729, 5741–5768, 5805–5824, 5858–5883, 6712, 6758, 7085–7112 |
| `listItem` | 20 | 7 | 269, 596, 2377, 4288–4314, 4345–4385, 7307–7324, 7965–7971 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3925, 4355, 4385, 4475–4480, 6992–7003 |
| `nowPlayingBar` | 7 | 7 | 285, 2966, 6015, 6728, 6809, 6878, 7274 |
| `detailLogo` | 22 | 6 | 640, 1944–2024, 2116–2165, 2206, 2245–2292, 2360 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3646–3691, 3738–3761, 5081, 7404–7409 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1038, 6351–6362, 6412–6429, 7672 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1662, 1755, 3337–3357, 5081, 5217 |
| `verticalSection` | 11 | 6 | 1666, 2592–2597, 4784, 6559, 6771, 7122 |
| `sectionTabs` | 10 | 6 | 1038, 1724, 4248, 6184–6189, 6368, 6412–6434 |
| `person` | 9 | 6 | 1917–1940, 2116–2134, 2364, 2409–2418, 3829, 7535 |
| `mainDrawer` | 7 | 6 | 2931, 3893, 4223, 6712–6728, 6979, 7018 |
| `sectionTitle` | 7 | 6 | 1666, 1734–1741, 4106, 4849, 4876, 5800 |
| `detailImageContainer` | 23 | 5 | 1917–1940, 2035–2134, 2351–2373, 2400–2418, 7590 |
| `detailButton` | 15 | 5 | 543–596, 3627–3691, 3761, 5081, 7404–7409 |
| `osdHeader` | 14 | 5 | 1639–1653, 6156–6212, 6278–6310, 6762, 7274 |
| `cardOverlayContainer` | 12 | 5 | 895–927, 967–987, 1070, 7274, 7307 |
| `visualCardBox` | 9 | 5 | 387, 773–811, 837–842, 963, 7946 |
| `cardImageIcon` | 8 | 5 | 379–383, 2364–2373, 2432, 3424, 5963 |
| `headerTop` | 8 | 5 | 2024, 4210–4223, 6179, 6270–6287, 6321–6325 |
| `semiTransparent` | 7 | 5 | 1601, 3865–3879, 5737, 6172–6193, 6229 |
| `portraitCard` | 6 | 5 | 1052, 1136, 1846–1851, 2095, 2705 |
| `raised` | 6 | 5 | 596, 669–680, 3584, 3617, 7890 |
| `skinHeader-withBackground` | 5 | 5 | 1601, 3865, 5737, 6156, 6193 |
| `itemName` | 11 | 4 | 640, 5331–5378, 5465–5482, 7959 |
| `backdropImage` | 10 | 4 | 2492–2520, 2547–2551, 6658, 6778–6786 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4832–4840, 4886–4898, 4928–4947 |
| `button-link` | 9 | 4 | 596–628, 2917–2926, 2988–2998, 7503 |
| `button-submit` | 9 | 4 | 3712–3729, 3805, 5858–5872, 7426–7441 |
| `emby-scroller` | 9 | 4 | 1671, 1704–1710, 7022–7066, 7257–7269 |
| `skip-button` | 9 | 4 | 596, 3692, 5057–5091, 5117–5135 |
| `backgroundContainer` | 8 | 4 | 1995, 2134, 2484, 2525–2543 |
| `cardText-first` | 8 | 4 | 881, 3403–3429, 5944, 7605–7624 |
| `detailRibbon` | 8 | 4 | 1563–1587, 1761, 1846–1858, 7535 |
| `mediaInfoItem` | 8 | 4 | 1765–1808, 4377, 6860, 7393–7399 |
| `playedIndicator` | 7 | 4 | 731–742, 3527, 6918–6937, 6974 |
| `cardText-secondary` | 6 | 4 | 269, 881, 3429–3433, 6833–6841 |
| `skinHeader-blurred` | 6 | 4 | 5737, 6172–6179, 6893, 7274–7293 |
| `squareCard` | 6 | 4 | 821, 2364, 2400–2418, 5829–5833 |
| `cardText` | 5 | 4 | 881–891, 3429, 7101, 7605 |
| `emby-scroller-container` | 5 | 4 | 1666–1671, 1704, 2580, 6771 |
| `endsAt` | 5 | 4 | 1786, 4377, 6860, 7393–7399 |
| `musicParentName` | 5 | 4 | 1917, 2134, 2422, 5447–5456 |
| `appfooter` | 4 | 4 | 285, 2648, 6798, 7274 |
| `itemsContainer` | 4 | 4 | 703, 1693, 1728, 4784 |
| `mediaInfoOfficialRating` | 4 | 4 | 1786, 4377, 6860, 7393 |
| `upNextContainer` | 10 | 3 | 4964–4982, 5008–5034, 6712–6751 |
| `itemSelectionPanel` | 9 | 3 | 850–854, 3369, 3397–3440 |
| `detail-clamp-text` | 8 | 3 | 3136–3163, 3189–3193, 7929 |
| `editorsChoiceHeroMode` | 8 | 3 | 6520–6559, 7720–7736, 7765 |
| `emby-checkbox` | 8 | 3 | 3374, 3411–3415, 3464–3499 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3411–3415, 3445–3464, 3494 |
| `pageTitle` | 8 | 3 | 1614–1653, 6204, 6310 |
| `sliderContainer` | 8 | 3 | 2766, 2792–2830, 2867–2874 |
| `headerButton` | 7 | 3 | 518–596, 5081, 6303 |
| `withBackdrop` | 7 | 3 | 2134, 2484, 2525–2543 |
| `album` | 6 | 3 | 2116–2134, 2369–2373, 2409 |
| `detailSectionContent` | 6 | 3 | 3201, 4575–4585, 4661–4671 |
| `listItemBodyText` | 6 | 3 | 4309–4328, 4368, 7324 |
| `scrollX` | 6 | 3 | 369, 1671, 1704–1724 |
| `actionSheetMenuItem` | 5 | 3 | 4288–4299, 4345, 6743 |
| `detailPagePrimaryContent` | 5 | 3 | 1576–1592, 2316, 6901 |
| `emby-tab-button-active` | 5 | 3 | 1038, 3786, 6420–6434 |
| `guideProgramName` | 5 | 3 | 5506–5517, 5560–5565, 7941 |
| `noHomeButtonHeader` | 5 | 3 | 1605, 6204, 6351–6362 |
| `overflowBackdropCard` | 5 | 3 | 921–927, 3407, 5939–5944 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4309–4314, 6052–6058, 6644 |
| `secondary` | 5 | 3 | 269, 4318–4328, 4368 |
| `cardPadder` | 4 | 3 | 383, 963, 3420–3424 |
| `folder` | 4 | 3 | 1846–1851, 3545, 3600 |
| `formDialogFooter` | 4 | 3 | 3321, 3811, 7341–7365 |
| `infoWrapper` | 4 | 3 | 2074–2079, 2316, 2344 |
| `listItemImage` | 4 | 3 | 2682–2687, 4282, 7324 |
| `programGuideSection` | 4 | 3 | 2377–2392, 4671, 4698 |
| `cardFooter` | 3 | 3 | 3440, 6815, 6850 |
| `collectionItems` | 3 | 3 | 1693, 4671, 4707 |
| `defaultCardBackground` | 3 | 3 | 3562, 5959, 6058 |
| `editorsChoiceContainer` | 3 | 3 | 6520, 6559, 7631 |
| `editorsChoiceItemBanner` | 3 | 3 | 6520, 6553, 7293 |
| `formDialogFooterItem` | 3 | 3 | 3321, 3595, 3738 |
| `formDialogHeader` | 3 | 3 | 3811, 7274, 7341 |
| `iconOsd` | 3 | 3 | 5715, 7274, 7341 |
| `live_tv` | 3 | 3 | 1917, 2409, 3829 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4484, 4792 |
| `playerStats` | 3 | 3 | 5715, 7341, 7377 |
| `readOnlyContent` | 3 | 3 | 3837, 5818, 6460 |
| `sectionTitle-cards` | 3 | 3 | 1666, 4849, 4935 |
| `sectionTitleContainer` | 3 | 3 | 1693, 1751, 4707 |
| `splide` | 3 | 3 | 6520, 7680, 7720 |
| `tsx` | 3 | 3 | 1052, 4210, 4252 |
| `itemExternalLinks` | 13 | 2 | 2979–3056, 3201 |
| `checkboxOutline` | 12 | 2 | 3374–3415, 3446–3499 |
| `mdl-slider` | 11 | 2 | 2762, 2815–2890 |
| `itemBackdrop` | 9 | 2 | 1888–1940, 2104 |
| `divUsers` | 7 | 2 | 5829–5833, 7085–7112 |
| `homePage` | 7 | 2 | 4210–4248, 6451 |
| `countIndicator` | 6 | 2 | 722–749, 7341–7365 |
| `detailPagePrimaryContainer` | 6 | 2 | 1550–1592, 2316 |
| `detailsGroupItem` | 6 | 2 | 4537, 4608–4642 |
| `headerLeft` | 6 | 2 | 1620–1653, 6575 |
| `itemDetailsGroup` | 6 | 2 | 4592–4626, 4666–4671 |
| `selectionCommandsPanel` | 6 | 2 | 3331–3365, 7274 |
| `trackSelections` | 6 | 2 | 4506–4537, 4666–4671 |
| `actionSheetContent` | 5 | 2 | 4422–4426, 6712–6751 |
| `detailSection` | 5 | 2 | 4493–4502, 4651–4671 |
| `dialog` | 5 | 2 | 3253–3263, 6712–6751 |
| `dialog-fullscreen` | 5 | 2 | 3263, 6712–6751 |
| `emby-textarea` | 5 | 2 | 5222–5241, 5267–5284 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7341–7365 |
| `mainDetailButtons` | 5 | 2 | 3761–3774, 7404–7409 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2939, 6992–7009 |
| `manualLoginForm` | 5 | 2 | 5800–5844, 5889 |
| `overview-expand` | 5 | 2 | 3169–3193, 4575 |
| `videoIndicator` | 5 | 2 | 3534–3558, 7341 |
| `visualLoginForm` | 5 | 2 | 5800–5844, 5889 |
| `withSectionTabs` | 5 | 2 | 2534–2551, 6179 |
| `alphaPickerButton` | 4 | 2 | 596, 4722–4734 |
| `editorsChoiceHeight-500` | 4 | 2 | 7720–7736, 7765 |
| `emby-input` | 4 | 2 | 5231–5241, 5267–5284 |
| `listViewUserDataButtons` | 4 | 2 | 1074–1078, 7965–7971 |
| `mdl-radio__button` | 4 | 2 | 589, 7978–7988 |
| `mdl-radio__circles` | 4 | 2 | 589, 7978–7988 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7341 |
| `play_arrow` | 4 | 2 | 3567–3580, 3761 |
| `programCell` | 4 | 2 | 5497, 5556–5565 |
| `sectionTitleContainer-cards` | 4 | 2 | 4844–4871, 4935 |
| `toast` | 4 | 2 | 4957, 6712–6751 |
| `cardOverlayButtonIcon` | 3 | 2 | 975–987, 1063 |
| `castCollapsible` | 3 | 2 | 789, 3415–3424 |
| `chevron_right` | 3 | 2 | 4898, 4928–4947 |
| `detailPageSecondaryContainer` | 3 | 2 | 1571–1596, 1683 |
| `emby-scrollbuttons` | 3 | 2 | 1746–1751, 7697 |
| `emby-scrollbuttons-button` | 3 | 2 | 1755, 7704–7711 |
| `guestCastContent` | 3 | 2 | 789, 3415–3424 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5531–5547 |
| `guide-date-tab-button` | 3 | 2 | 596, 3786–3794 |
| `headerUserButton` | 3 | 2 | 518–531, 4796 |
| `itemMiscInfo` | 3 | 2 | 3211, 7393–7399 |
| `listItemIcon` | 3 | 2 | 3825–3829, 4484 |
| `noHeaderRight` | 3 | 2 | 1605, 5737–5741 |
| `overview` | 3 | 2 | 3189–3193, 4585 |
| `show-animation` | 3 | 2 | 773, 6652–6665 |
| `backdropImageFadeIn` | 2 | 2 | 2625, 7381 |
| `book` | 2 | 2 | 1917, 2409 |
| `btnDeleteImage` | 2 | 2 | 3584, 3800 |
| `cardContent` | 2 | 2 | 789, 821 |
| `cardOverlayButton-hover` | 2 | 2 | 876, 997 |
| `check` | 2 | 2 | 3397, 3636 |
| `collapseContent` | 2 | 2 | 3326, 3810 |
| `collectionItemsContainer` | 2 | 2 | 1693, 4711 |
| `css` | 2 | 2 | 773, 3044 |
| `editorsChoiceItemLogo` | 2 | 2 | 7649, 7736 |
| `editorsChoiceItemOverview` | 2 | 2 | 7631, 7715 |
| `formDialogFooter-clear` | 2 | 2 | 3321, 3811 |
| `guide-programNameCaret` | 2 | 2 | 269, 5513 |
| `headroom` | 2 | 2 | 6167, 6204 |
| `indicator` | 2 | 2 | 749, 3522 |
| `jellyseerr-card` | 2 | 2 | 7074, 7605 |
| `listItemButton` | 2 | 2 | 997, 7971 |
| `mc-row` | 2 | 2 | 398, 7192 |
| `mdl-radio__focus-circle` | 2 | 2 | 589, 7988 |
| `mdl-radio__inner-circle` | 2 | 2 | 589, 7983 |
| `mdl-radio__outer-circle` | 2 | 2 | 589, 7983 |
| `navMenuOption-selected` | 2 | 2 | 4489, 7003 |
| `nowPlayingInfoContainer` | 2 | 2 | 2970, 5989 |
| `org` | 2 | 2 | 3008, 3038 |
| `page` | 2 | 2 | 2567, 6771 |
| `paperList` | 2 | 2 | 798, 3821 |
| `playlist` | 2 | 2 | 4304, 5967 |
| `programCell-active` | 2 | 2 | 5517, 7941 |
| `programSecondaryTitle` | 2 | 2 | 269, 5565 |
| `queue` | 2 | 2 | 1917, 2409 |
| `reactRoot` | 2 | 2 | 5741, 6581 |
| `recordingFields` | 2 | 2 | 4529, 4666 |
| `runtime` | 2 | 2 | 5901, 5929 |
| `scss` | 2 | 2 | 3446, 3931 |
| `sidebarHeader` | 2 | 2 | 3912, 7009 |
| `tagline` | 2 | 2 | 2475, 4585 |
| `upNextDialog-title` | 2 | 2 | 4987, 5021 |
| `vertical-list` | 2 | 2 | 1728, 7530 |
| `vertical-wrap` | 2 | 2 | 718, 1693 |
| `videoOsdBottom` | 2 | 2 | 2962, 6147 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2962, 6147 |
| `userPreferencesPage` | 12 | 1 | 7426–7510 |
| `xfusionEpisodes` | 10 | 1 | 7865–7918 |
| `cardOverlayButton-br` | 8 | 1 | 975–1063 |
| `checkboxContainer` | 7 | 1 | 3403–3440 |
| `streaming-lookup-container` | 6 | 1 | 3063–3105 |
| `trackSelectionFieldContainer` | 6 | 1 | 4548–4571 |
| `xfSeason` | 6 | 1 | 7865–7890 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7680–7711 |
| `emby-select-withcolor` | 5 | 1 | 5231–5292 |
| `innerCardFooter` | 5 | 1 | 3216–3245 |
| `itemProgressBar` | 5 | 1 | 2682–2705 |
| `chapterCardImageContainer` | 4 | 1 | 3216–3245 |
| `endTimeText` | 4 | 1 | 5901–5929 |
| `overview-controls` | 4 | 1 | 3189–3201 |
| `startTimeText` | 4 | 1 | 5901–5923 |
| `unairedIndicator` | 4 | 1 | 6942–6963 |
| `xfEp` | 4 | 1 | 7899–7918 |
| `backgroundProgress` | 3 | 1 | 2693–2705 |
| `button-flat` | 3 | 1 | 2943–2953 |
| `cardIndicators` | 3 | 1 | 3507–3517 |
| `cardOverlayFab-primary` | 3 | 1 | 967–987 |
| `com` | 3 | 1 | 3014–3032 |
| `content` | 3 | 1 | 4614–4642 |
| `emby-select` | 3 | 1 | 5231–5251 |
| `fab` | 3 | 1 | 3604–3617 |
| `listChildrenCollapsible` | 3 | 1 | 4656–4671 |
| `mdl-slider-background-flex` | 3 | 1 | 2784–2797 |
| `mediaInfoCriticRating` | 3 | 1 | 1827–1836 |
| `missingIndicator` | 3 | 1 | 6942–6959 |
| `nextUpSection` | 3 | 1 | 4651–4671 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5953–5963 |
| `playbackProgress` | 3 | 1 | 2693–2705 |
| `transcodingProgress` | 3 | 1 | 2693–2705 |
