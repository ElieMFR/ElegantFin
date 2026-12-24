# Index des composants — ElegantFin Cinema Edition v1.6.4

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.4.css` — 7986 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 40 | 17 | 392–480, 708, 778, 825, 1489–1509, 2039–2072, 2099–2103, 2359–2377, 2413, 6669, 6699–6709, 6845, 6922–6941, 7051–7070, 7109–7116, 7273, 7941 |
| `cardScalable` | 31 | 16 | 392, 422, 468–480, 768, 798–815, 841–880, 2377, 3444, 3566, 3640, 5733, 6683–6709, 6782, 6922, 7078–7116, 7715 |
| `cardImageContainer` | 21 | 13 | 403, 463, 793, 821–850, 880, 938–962, 5883–5887, 5967, 6675, 6782, 6819, 6922–6941, 7100 |
| `material-icons` | 17 | 12 | 329–348, 1666, 1759, 1812, 3401, 3640–3646, 3765, 3887, 4372, 4902, 4932–4951, 5569 |
| `js` | 12 | 11 | 290–302, 1609, 1675, 2210, 2770, 3205, 3549, 5569, 6524, 6864, 7126 |
| `itemDetailPage` | 25 | 10 | 1542, 1675–1697, 1921–1995, 2024–2028, 2120–2138, 2426, 2983, 4497, 4788, 7544–7595 |
| `skinHeader` | 20 | 10 | 265, 1609, 3869–3883, 4214–4252, 5741–5745, 6208–6216, 6282–6314, 6766, 6897, 7655 |
| `nameContainer` | 30 | 9 | 645, 2146–2169, 2210, 2249–2296, 2333, 2364–2368, 5329–5382, 7544–7595, 7954 |
| `subtitle` | 21 | 8 | 1921–1931, 2024–2028, 2126–2151, 2210, 2305–2315, 2426, 5390–5423, 7544–7595 |
| `detailPageWrapperContainer` | 17 | 8 | 645, 1520–1530, 1959, 2108, 2146–2169, 2210, 2249–2296, 2364 |
| `backdropCard` | 14 | 8 | 925–931, 1056, 1921–1931, 2051, 2120–2138, 2368–2377, 2404, 2709 |
| `cardBox` | 13 | 8 | 392–469, 708, 863, 967, 6669, 6922, 7334, 7941 |
| `emby-button` | 12 | 8 | 584–633, 3173–3180, 3588, 3621, 3723, 4398, 5085, 5137 |
| `parentName` | 25 | 7 | 645, 2151–2169, 2210, 2249–2296, 5335–5382, 5451, 7544–7595 |
| `card-hoverable` | 22 | 7 | 480, 841–931, 5887, 6693, 6819–6854, 6922, 7334 |
| `loginPage` | 21 | 7 | 3716–3733, 5745–5772, 5809–5828, 5862–5887, 6716, 6762, 7089–7116 |
| `listItem` | 20 | 7 | 274, 601, 2381, 4292–4318, 4349–4389, 7311–7328, 7960–7966 |
| `navMenuOption` | 12 | 7 | 601, 693–703, 3929, 4359, 4389, 4479–4484, 6996–7007 |
| `nowPlayingBar` | 7 | 7 | 290, 2970, 6019, 6732, 6813, 6882, 7278 |
| `detailLogo` | 22 | 6 | 645, 1948–2028, 2120–2169, 2210, 2249–2296, 2364 |
| `btnPlay` | 19 | 6 | 489–509, 548–601, 3650–3695, 3742–3765, 5085, 7408–7413 |
| `emby-tab-button` | 11 | 6 | 601, 655–664, 1042, 6355–6366, 6416–6433, 7667 |
| `paper-icon-button-light` | 11 | 6 | 548–601, 1666, 1759, 3341–3361, 5085, 5221 |
| `verticalSection` | 11 | 6 | 1670, 2596–2601, 4788, 6563, 6775, 7126 |
| `sectionTabs` | 10 | 6 | 1042, 1728, 4252, 6188–6193, 6372, 6416–6438 |
| `person` | 9 | 6 | 1921–1944, 2120–2138, 2368, 2413–2422, 3833, 7539 |
| `mainDrawer` | 7 | 6 | 2935, 3897, 4227, 6716–6732, 6983, 7022 |
| `sectionTitle` | 7 | 6 | 1670, 1738–1745, 4110, 4853, 4880, 5804 |
| `detailButton` | 15 | 5 | 548–601, 3631–3695, 3765, 5085, 7408–7413 |
| `osdHeader` | 14 | 5 | 1643–1657, 6160–6216, 6282–6314, 6766, 7278 |
| `cardOverlayContainer` | 12 | 5 | 899–931, 971–991, 1074, 7278, 7311 |
| `cardImageIcon` | 8 | 5 | 384–388, 2368–2377, 2436, 3428, 5967 |
| `headerTop` | 8 | 5 | 2028, 4214–4227, 6183, 6274–6291, 6325–6329 |
| `visualCardBox` | 8 | 5 | 392, 802–815, 841–846, 967, 7941 |
| `semiTransparent` | 7 | 5 | 1605, 3869–3883, 5741, 6176–6197, 6233 |
| `portraitCard` | 6 | 5 | 1056, 1140, 1850–1855, 2099, 2709 |
| `raised` | 6 | 5 | 601, 674–685, 3588, 3621, 7885 |
| `skinHeader-withBackground` | 5 | 5 | 1605, 3869, 5741, 6160, 6197 |
| `detailImageContainer` | 22 | 4 | 1921–1944, 2039–2138, 2355–2377, 2404–2422 |
| `itemName` | 11 | 4 | 645, 5335–5382, 5469–5486, 7954 |
| `backdropImage` | 10 | 4 | 2496–2524, 2551–2555, 6662, 6782–6790 |
| `sectionTitleTextButton` | 10 | 4 | 414, 4836–4844, 4890–4902, 4932–4951 |
| `button-link` | 9 | 4 | 601–633, 2921–2930, 2992–3002, 7507 |
| `button-submit` | 9 | 4 | 3716–3733, 3809, 5862–5876, 7430–7445 |
| `emby-scroller` | 9 | 4 | 1675, 1708–1714, 7026–7070, 7261–7273 |
| `skip-button` | 9 | 4 | 601, 3696, 5061–5095, 5121–5139 |
| `backgroundContainer` | 8 | 4 | 1999, 2138, 2488, 2529–2547 |
| `cardText-first` | 8 | 4 | 885, 3407–3433, 5948, 7600–7619 |
| `detailRibbon` | 8 | 4 | 1567–1591, 1765, 1850–1862, 7539 |
| `mediaInfoItem` | 8 | 4 | 1769–1812, 4381, 6864, 7397–7403 |
| `playedIndicator` | 7 | 4 | 736–747, 3531, 6922–6941, 6978 |
| `cardText-secondary` | 6 | 4 | 274, 885, 3433–3437, 6837–6845 |
| `skinHeader-blurred` | 6 | 4 | 5741, 6176–6183, 6897, 7278–7297 |
| `squareCard` | 6 | 4 | 825, 2368, 2404–2422, 5833–5837 |
| `cardText` | 5 | 4 | 885–895, 3433, 7105, 7600 |
| `emby-scroller-container` | 5 | 4 | 1670–1675, 1708, 2584, 6775 |
| `endsAt` | 5 | 4 | 1790, 4381, 6864, 7397–7403 |
| `musicParentName` | 5 | 4 | 1921, 2138, 2426, 5451–5460 |
| `appfooter` | 4 | 4 | 290, 2652, 6802, 7278 |
| `itemsContainer` | 4 | 4 | 708, 1697, 1732, 4788 |
| `mediaInfoOfficialRating` | 4 | 4 | 1790, 4381, 6864, 7397 |
| `upNextContainer` | 10 | 3 | 4968–4986, 5012–5038, 6716–6755 |
| `itemSelectionPanel` | 9 | 3 | 854–858, 3373, 3401–3444 |
| `detail-clamp-text` | 8 | 3 | 3140–3167, 3193–3197, 7924 |
| `editorsChoiceHeroMode` | 8 | 3 | 6524–6563, 7715–7731, 7760 |
| `emby-checkbox` | 8 | 3 | 3378, 3415–3419, 3468–3503 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3415–3419, 3449–3468, 3498 |
| `pageTitle` | 8 | 3 | 1618–1657, 6208, 6314 |
| `sliderContainer` | 8 | 3 | 2770, 2796–2834, 2871–2878 |
| `headerButton` | 7 | 3 | 523–601, 5085, 6307 |
| `withBackdrop` | 7 | 3 | 2138, 2488, 2529–2547 |
| `album` | 6 | 3 | 2120–2138, 2373–2377, 2413 |
| `detailSectionContent` | 6 | 3 | 3205, 4579–4589, 4665–4675 |
| `listItemBodyText` | 6 | 3 | 4313–4332, 4372, 7328 |
| `scrollX` | 6 | 3 | 374, 1675, 1708–1728 |
| `actionSheetMenuItem` | 5 | 3 | 4292–4303, 4349, 6747 |
| `detailPagePrimaryContent` | 5 | 3 | 1580–1596, 2320, 6905 |
| `emby-tab-button-active` | 5 | 3 | 1042, 3790, 6424–6438 |
| `guideProgramName` | 5 | 3 | 5510–5521, 5564–5569, 7936 |
| `noHomeButtonHeader` | 5 | 3 | 1609, 6208, 6355–6366 |
| `overflowBackdropCard` | 5 | 3 | 925–931, 3411, 5943–5948 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4313–4318, 6056–6062, 6648 |
| `secondary` | 5 | 3 | 274, 4322–4332, 4372 |
| `cardPadder` | 4 | 3 | 388, 967, 3424–3428 |
| `folder` | 4 | 3 | 1850–1855, 3549, 3604 |
| `formDialogFooter` | 4 | 3 | 3325, 3815, 7345–7369 |
| `infoWrapper` | 4 | 3 | 2078–2083, 2320, 2348 |
| `listItemImage` | 4 | 3 | 2686–2691, 4286, 7328 |
| `programGuideSection` | 4 | 3 | 2381–2396, 4675, 4702 |
| `cardFooter` | 3 | 3 | 3444, 6819, 6854 |
| `collectionItems` | 3 | 3 | 1697, 4675, 4711 |
| `defaultCardBackground` | 3 | 3 | 3566, 5963, 6062 |
| `editorsChoiceContainer` | 3 | 3 | 6524, 6563, 7626 |
| `editorsChoiceItemBanner` | 3 | 3 | 6524, 6557, 7297 |
| `formDialogFooterItem` | 3 | 3 | 3325, 3599, 3742 |
| `formDialogHeader` | 3 | 3 | 3815, 7278, 7345 |
| `iconOsd` | 3 | 3 | 5719, 7278, 7345 |
| `live_tv` | 3 | 3 | 1921, 2413, 3833 |
| `myPreferencesMenuPage` | 3 | 3 | 357, 4488, 4796 |
| `playerStats` | 3 | 3 | 5719, 7345, 7381 |
| `readOnlyContent` | 3 | 3 | 3841, 5822, 6464 |
| `sectionTitle-cards` | 3 | 3 | 1670, 4853, 4939 |
| `sectionTitleContainer` | 3 | 3 | 1697, 1755, 4711 |
| `splide` | 3 | 3 | 6524, 7675, 7715 |
| `tsx` | 3 | 3 | 1056, 4214, 4256 |
| `itemExternalLinks` | 13 | 2 | 2983–3060, 3205 |
| `checkboxOutline` | 12 | 2 | 3378–3419, 3450–3503 |
| `mdl-slider` | 11 | 2 | 2766, 2819–2894 |
| `itemBackdrop` | 9 | 2 | 1892–1944, 2108 |
| `divUsers` | 7 | 2 | 5833–5837, 7089–7116 |
| `homePage` | 7 | 2 | 4214–4252, 6455 |
| `countIndicator` | 6 | 2 | 727–754, 7345–7369 |
| `detailPagePrimaryContainer` | 6 | 2 | 1554–1596, 2320 |
| `detailsGroupItem` | 6 | 2 | 4541, 4612–4646 |
| `headerLeft` | 6 | 2 | 1624–1657, 6579 |
| `itemDetailsGroup` | 6 | 2 | 4596–4630, 4670–4675 |
| `selectionCommandsPanel` | 6 | 2 | 3335–3369, 7278 |
| `trackSelections` | 6 | 2 | 4510–4541, 4670–4675 |
| `actionSheetContent` | 5 | 2 | 4426–4430, 6716–6755 |
| `detailSection` | 5 | 2 | 4497–4506, 4655–4675 |
| `dialog` | 5 | 2 | 3257–3267, 6716–6755 |
| `dialog-fullscreen` | 5 | 2 | 3267, 6716–6755 |
| `emby-textarea` | 5 | 2 | 5226–5245, 5271–5288 |
| `fullSyncIndicator` | 5 | 2 | 727–747, 7345–7369 |
| `mainDetailButtons` | 5 | 2 | 3765–3778, 7408–7413 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2943, 6996–7013 |
| `manualLoginForm` | 5 | 2 | 5804–5848, 5893 |
| `overview-expand` | 5 | 2 | 3173–3197, 4579 |
| `videoIndicator` | 5 | 2 | 3538–3562, 7345 |
| `visualLoginForm` | 5 | 2 | 5804–5848, 5893 |
| `withSectionTabs` | 5 | 2 | 2538–2555, 6183 |
| `alphaPickerButton` | 4 | 2 | 601, 4726–4738 |
| `editorsChoiceHeight-500` | 4 | 2 | 7715–7731, 7760 |
| `emby-input` | 4 | 2 | 5235–5245, 5271–5288 |
| `listViewUserDataButtons` | 4 | 2 | 1078–1082, 7960–7966 |
| `mdl-radio__button` | 4 | 2 | 594, 7973–7983 |
| `mdl-radio__circles` | 4 | 2 | 594, 7973–7983 |
| `mediaSourceIndicator` | 4 | 2 | 727–747, 7345 |
| `play_arrow` | 4 | 2 | 3571–3584, 3765 |
| `programCell` | 4 | 2 | 5501, 5560–5569 |
| `sectionTitleContainer-cards` | 4 | 2 | 4848–4875, 4939 |
| `toast` | 4 | 2 | 4961, 6716–6755 |
| `cardOverlayButtonIcon` | 3 | 2 | 979–991, 1067 |
| `castCollapsible` | 3 | 2 | 793, 3419–3428 |
| `chevron_right` | 3 | 2 | 4902, 4932–4951 |
| `detailPageSecondaryContainer` | 3 | 2 | 1575–1600, 1687 |
| `emby-scrollbuttons` | 3 | 2 | 1750–1755, 7692 |
| `emby-scrollbuttons-button` | 3 | 2 | 1759, 7699–7706 |
| `guestCastContent` | 3 | 2 | 793, 3419–3428 |
| `guide-channelHeaderCell` | 3 | 2 | 601, 5535–5551 |
| `guide-date-tab-button` | 3 | 2 | 601, 3790–3798 |
| `headerUserButton` | 3 | 2 | 523–536, 4800 |
| `itemMiscInfo` | 3 | 2 | 3215, 7397–7403 |
| `listItemIcon` | 3 | 2 | 3829–3833, 4488 |
| `noHeaderRight` | 3 | 2 | 1609, 5741–5745 |
| `overview` | 3 | 2 | 3193–3197, 4589 |
| `show-animation` | 3 | 2 | 778, 6656–6669 |
| `backdropImageFadeIn` | 2 | 2 | 2629, 7385 |
| `book` | 2 | 2 | 1921, 2413 |
| `btnDeleteImage` | 2 | 2 | 3588, 3804 |
| `cardContent` | 2 | 2 | 793, 825 |
| `cardOverlayButton-hover` | 2 | 2 | 880, 1001 |
| `check` | 2 | 2 | 3401, 3640 |
| `collapseContent` | 2 | 2 | 3330, 3814 |
| `collectionItemsContainer` | 2 | 2 | 1697, 4715 |
| `editorsChoiceItemLogo` | 2 | 2 | 7644, 7731 |
| `editorsChoiceItemOverview` | 2 | 2 | 7626, 7710 |
| `formDialogFooter-clear` | 2 | 2 | 3325, 3815 |
| `guide-programNameCaret` | 2 | 2 | 274, 5517 |
| `headroom` | 2 | 2 | 6171, 6208 |
| `indicator` | 2 | 2 | 754, 3526 |
| `jellyseerr-card` | 2 | 2 | 7078, 7600 |
| `listItemButton` | 2 | 2 | 1001, 7966 |
| `mc-row` | 2 | 2 | 403, 7196 |
| `mdl-radio__focus-circle` | 2 | 2 | 594, 7983 |
| `mdl-radio__inner-circle` | 2 | 2 | 594, 7978 |
| `mdl-radio__outer-circle` | 2 | 2 | 594, 7978 |
| `navMenuOption-selected` | 2 | 2 | 4493, 7007 |
| `nowPlayingInfoContainer` | 2 | 2 | 2974, 5993 |
| `org` | 2 | 2 | 3012, 3042 |
| `page` | 2 | 2 | 2571, 6775 |
| `paperList` | 2 | 2 | 802, 3825 |
| `playlist` | 2 | 2 | 4308, 5971 |
| `programCell-active` | 2 | 2 | 5521, 7936 |
| `programSecondaryTitle` | 2 | 2 | 274, 5569 |
| `queue` | 2 | 2 | 1921, 2413 |
| `reactRoot` | 2 | 2 | 5745, 6585 |
| `recordingFields` | 2 | 2 | 4533, 4670 |
| `runtime` | 2 | 2 | 5905, 5933 |
| `scss` | 2 | 2 | 3450, 3935 |
| `sidebarHeader` | 2 | 2 | 3916, 7013 |
| `tagline` | 2 | 2 | 2479, 4589 |
| `upNextDialog-title` | 2 | 2 | 4991, 5025 |
| `vertical-list` | 2 | 2 | 1732, 7534 |
| `vertical-wrap` | 2 | 2 | 723, 1697 |
| `videoOsdBottom` | 2 | 2 | 2966, 6151 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2966, 6151 |
| `userPreferencesPage` | 12 | 1 | 7430–7514 |
| `xfusionEpisodes` | 10 | 1 | 7860–7913 |
| `cardOverlayButton-br` | 8 | 1 | 979–1067 |
| `checkboxContainer` | 7 | 1 | 3407–3444 |
| `streaming-lookup-container` | 6 | 1 | 3067–3109 |
| `trackSelectionFieldContainer` | 6 | 1 | 4552–4575 |
| `xfSeason` | 6 | 1 | 7860–7885 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7675–7706 |
| `emby-select-withcolor` | 5 | 1 | 5235–5296 |
| `innerCardFooter` | 5 | 1 | 3220–3249 |
| `itemProgressBar` | 5 | 1 | 2686–2709 |
| `chapterCardImageContainer` | 4 | 1 | 3220–3249 |
| `endTimeText` | 4 | 1 | 5905–5933 |
| `overview-controls` | 4 | 1 | 3193–3205 |
| `startTimeText` | 4 | 1 | 5905–5927 |
| `unairedIndicator` | 4 | 1 | 6946–6967 |
| `xfEp` | 4 | 1 | 7894–7913 |
| `backgroundProgress` | 3 | 1 | 2697–2709 |
| `button-flat` | 3 | 1 | 2947–2957 |
| `cardIndicators` | 3 | 1 | 3511–3521 |
| `cardOverlayFab-primary` | 3 | 1 | 971–991 |
| `com` | 3 | 1 | 3018–3036 |
| `content` | 3 | 1 | 4618–4646 |
| `emby-select` | 3 | 1 | 5235–5255 |
| `fab` | 3 | 1 | 3608–3621 |
| `listChildrenCollapsible` | 3 | 1 | 4660–4675 |
| `mdl-slider-background-flex` | 3 | 1 | 2788–2801 |
| `mediaInfoCriticRating` | 3 | 1 | 1831–1840 |
| `missingIndicator` | 3 | 1 | 6946–6963 |
| `nextUpSection` | 3 | 1 | 4655–4675 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5957–5967 |
| `playbackProgress` | 3 | 1 | 2697–2709 |
| `transcodingProgress` | 3 | 1 | 2697–2709 |
