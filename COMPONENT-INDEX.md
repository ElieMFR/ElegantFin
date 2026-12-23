# Index des composants — ElegantFin Cinema Edition v1.6.4

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.4.css` — 7974 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2347–2365, 2401, 6657, 6687–6697, 6833, 6910–6929, 7039–7058, 7097–7104, 7261, 7929 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2365, 3432, 3554, 3628, 5721, 6671–6697, 6770, 6910, 7066–7104, 7703 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5871–5875, 5955, 6663, 6770, 6807, 6910–6929, 7088 |
| `material-icons` | 17 | 12 | 324–343, 1654, 1747, 1800, 3389, 3628–3634, 3753, 3875, 4360, 4890, 4920–4939, 5557 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2198, 2758, 3193, 3537, 5557, 6512, 6852, 7114 |
| `itemDetailPage` | 25 | 10 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108–2126, 2414, 2971, 4485, 4776, 7532–7583 |
| `skinHeader` | 20 | 10 | 260, 1597, 3857–3871, 4202–4240, 5729–5733, 6196–6204, 6270–6302, 6754, 6885, 7643 |
| `nameContainer` | 30 | 9 | 640, 2134–2157, 2198, 2237–2284, 2321, 2352–2356, 5317–5370, 7532–7583, 7942 |
| `subtitle` | 21 | 8 | 1909–1919, 2012–2016, 2114–2139, 2198, 2293–2303, 2414, 5378–5411, 7532–7583 |
| `detailPageWrapperContainer` | 17 | 8 | 640, 1508–1518, 1947, 2096, 2134–2157, 2198, 2237–2284, 2352 |
| `backdropCard` | 14 | 8 | 913–919, 1044, 1909–1919, 2039, 2108–2126, 2356–2365, 2392, 2697 |
| `cardBox` | 13 | 8 | 387–464, 703, 851, 955, 6657, 6910, 7322, 7929 |
| `emby-button` | 12 | 8 | 579–628, 3161–3168, 3576, 3609, 3711, 4386, 5073, 5125 |
| `parentName` | 25 | 7 | 640, 2139–2157, 2198, 2237–2284, 5323–5370, 5439, 7532–7583 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5875, 6681, 6807–6842, 6910, 7322 |
| `loginPage` | 21 | 7 | 3704–3721, 5733–5760, 5797–5816, 5850–5875, 6704, 6750, 7077–7104 |
| `listItem` | 20 | 7 | 269, 596, 2369, 4280–4306, 4337–4377, 7299–7316, 7948–7954 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3917, 4347, 4377, 4467–4472, 6984–6995 |
| `nowPlayingBar` | 7 | 7 | 285, 2958, 6007, 6720, 6801, 6870, 7266 |
| `detailLogo` | 22 | 6 | 640, 1936–2016, 2108–2157, 2198, 2237–2284, 2352 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3638–3683, 3730–3753, 5073, 7396–7401 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6343–6354, 6404–6421, 7655 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3329–3349, 5073, 5209 |
| `verticalSection` | 11 | 6 | 1658, 2584–2589, 4776, 6551, 6763, 7114 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4240, 6176–6181, 6360, 6404–6426 |
| `person` | 9 | 6 | 1909–1932, 2108–2126, 2356, 2401–2410, 3821, 7527 |
| `mainDrawer` | 7 | 6 | 2923, 3885, 4215, 6704–6720, 6971, 7010 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4098, 4841, 4868, 5792 |
| `detailButton` | 15 | 5 | 543–596, 3619–3683, 3753, 5073, 7396–7401 |
| `osdHeader` | 14 | 5 | 1631–1645, 6148–6204, 6270–6302, 6754, 7266 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7266, 7299 |
| `cardImageIcon` | 8 | 5 | 379–383, 2356–2365, 2424, 3416, 5955 |
| `headerTop` | 8 | 5 | 2016, 4202–4215, 6171, 6262–6279, 6313–6317 |
| `visualCardBox` | 8 | 5 | 387, 790–803, 829–834, 955, 7929 |
| `semiTransparent` | 7 | 5 | 1593, 3857–3871, 5729, 6164–6185, 6221 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2697 |
| `raised` | 6 | 5 | 596, 669–680, 3576, 3609, 7873 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3857, 5729, 6148, 6185 |
| `detailImageContainer` | 22 | 4 | 1909–1932, 2027–2126, 2343–2365, 2392–2410 |
| `itemName` | 11 | 4 | 640, 5323–5370, 5457–5474, 7942 |
| `backdropImage` | 10 | 4 | 2484–2512, 2539–2543, 6650, 6770–6778 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4824–4832, 4878–4890, 4920–4939 |
| `button-link` | 9 | 4 | 596–628, 2909–2918, 2980–2990, 7495 |
| `button-submit` | 9 | 4 | 3704–3721, 3797, 5850–5864, 7418–7433 |
| `emby-scroller` | 9 | 4 | 1663, 1696–1702, 7014–7058, 7249–7261 |
| `skip-button` | 9 | 4 | 596, 3684, 5049–5083, 5109–5127 |
| `backgroundContainer` | 8 | 4 | 1987, 2126, 2476, 2517–2535 |
| `cardText-first` | 8 | 4 | 873, 3395–3421, 5936, 7588–7607 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7527 |
| `mediaInfoItem` | 8 | 4 | 1757–1800, 4369, 6852, 7385–7391 |
| `playedIndicator` | 7 | 4 | 731–742, 3519, 6910–6929, 6966 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3421–3425, 6825–6833 |
| `skinHeader-blurred` | 6 | 4 | 5729, 6164–6171, 6885, 7266–7285 |
| `squareCard` | 6 | 4 | 813, 2356, 2392–2410, 5821–5825 |
| `cardText` | 5 | 4 | 873–883, 3421, 7093, 7588 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2572, 6763 |
| `endsAt` | 5 | 4 | 1778, 4369, 6852, 7385–7391 |
| `musicParentName` | 5 | 4 | 1909, 2126, 2414, 5439–5448 |
| `appfooter` | 4 | 4 | 285, 2640, 6790, 7266 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4776 |
| `mediaInfoOfficialRating` | 4 | 4 | 1778, 4369, 6852, 7385 |
| `upNextContainer` | 10 | 3 | 4956–4974, 5000–5026, 6704–6743 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3361, 3389–3432 |
| `detail-clamp-text` | 8 | 3 | 3128–3155, 3181–3185, 7912 |
| `editorsChoiceHeroMode` | 8 | 3 | 6512–6551, 7703–7719, 7748 |
| `emby-checkbox` | 8 | 3 | 3366, 3403–3407, 3456–3491 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3403–3407, 3437–3456, 3486 |
| `pageTitle` | 8 | 3 | 1606–1645, 6196, 6302 |
| `sliderContainer` | 8 | 3 | 2758, 2784–2822, 2859–2866 |
| `headerButton` | 7 | 3 | 518–596, 5073, 6295 |
| `withBackdrop` | 7 | 3 | 2126, 2476, 2517–2535 |
| `album` | 6 | 3 | 2108–2126, 2361–2365, 2401 |
| `detailSectionContent` | 6 | 3 | 3193, 4567–4577, 4653–4663 |
| `listItemBodyText` | 6 | 3 | 4301–4320, 4360, 7316 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4280–4291, 4337, 6735 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2308, 6893 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3778, 6412–6426 |
| `guideProgramName` | 5 | 3 | 5498–5509, 5552–5557, 7924 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6196, 6343–6354 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3399, 5931–5936 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4301–4306, 6044–6050, 6636 |
| `secondary` | 5 | 3 | 269, 4310–4320, 4360 |
| `cardPadder` | 4 | 3 | 383, 955, 3412–3416 |
| `folder` | 4 | 3 | 1838–1843, 3537, 3592 |
| `formDialogFooter` | 4 | 3 | 3313, 3803, 7333–7357 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2308, 2336 |
| `listItemImage` | 4 | 3 | 2674–2679, 4274, 7316 |
| `programGuideSection` | 4 | 3 | 2369–2384, 4663, 4690 |
| `cardFooter` | 3 | 3 | 3432, 6807, 6842 |
| `collectionItems` | 3 | 3 | 1685, 4663, 4699 |
| `defaultCardBackground` | 3 | 3 | 3554, 5951, 6050 |
| `editorsChoiceContainer` | 3 | 3 | 6512, 6551, 7614 |
| `editorsChoiceItemBanner` | 3 | 3 | 6512, 6545, 7285 |
| `formDialogFooterItem` | 3 | 3 | 3313, 3587, 3730 |
| `formDialogHeader` | 3 | 3 | 3803, 7266, 7333 |
| `iconOsd` | 3 | 3 | 5707, 7266, 7333 |
| `live_tv` | 3 | 3 | 1909, 2401, 3821 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4476, 4784 |
| `playerStats` | 3 | 3 | 5707, 7333, 7369 |
| `readOnlyContent` | 3 | 3 | 3829, 5810, 6452 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4841, 4927 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4699 |
| `splide` | 3 | 3 | 6512, 7663, 7703 |
| `tsx` | 3 | 3 | 1044, 4202, 4244 |
| `itemExternalLinks` | 13 | 2 | 2971–3048, 3193 |
| `checkboxOutline` | 12 | 2 | 3366–3407, 3438–3491 |
| `mdl-slider` | 11 | 2 | 2754, 2807–2882 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `divUsers` | 7 | 2 | 5821–5825, 7077–7104 |
| `homePage` | 7 | 2 | 4202–4240, 6443 |
| `countIndicator` | 6 | 2 | 722–749, 7333–7357 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2308 |
| `detailsGroupItem` | 6 | 2 | 4529, 4600–4634 |
| `headerLeft` | 6 | 2 | 1612–1645, 6567 |
| `itemDetailsGroup` | 6 | 2 | 4584–4618, 4658–4663 |
| `selectionCommandsPanel` | 6 | 2 | 3323–3357, 7266 |
| `trackSelections` | 6 | 2 | 4498–4529, 4658–4663 |
| `actionSheetContent` | 5 | 2 | 4414–4418, 6704–6743 |
| `detailSection` | 5 | 2 | 4485–4494, 4643–4663 |
| `dialog` | 5 | 2 | 3245–3255, 6704–6743 |
| `dialog-fullscreen` | 5 | 2 | 3255, 6704–6743 |
| `emby-textarea` | 5 | 2 | 5214–5233, 5259–5276 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7333–7357 |
| `mainDetailButtons` | 5 | 2 | 3753–3766, 7396–7401 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2931, 6984–7001 |
| `manualLoginForm` | 5 | 2 | 5792–5836, 5881 |
| `overview-expand` | 5 | 2 | 3161–3185, 4567 |
| `videoIndicator` | 5 | 2 | 3526–3550, 7333 |
| `visualLoginForm` | 5 | 2 | 5792–5836, 5881 |
| `withSectionTabs` | 5 | 2 | 2526–2543, 6171 |
| `alphaPickerButton` | 4 | 2 | 596, 4714–4726 |
| `editorsChoiceHeight-500` | 4 | 2 | 7703–7719, 7748 |
| `emby-input` | 4 | 2 | 5223–5233, 5259–5276 |
| `listViewUserDataButtons` | 4 | 2 | 1066–1070, 7948–7954 |
| `mdl-radio__button` | 4 | 2 | 589, 7961–7971 |
| `mdl-radio__circles` | 4 | 2 | 589, 7961–7971 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7333 |
| `play_arrow` | 4 | 2 | 3559–3572, 3753 |
| `programCell` | 4 | 2 | 5489, 5548–5557 |
| `sectionTitleContainer-cards` | 4 | 2 | 4836–4863, 4927 |
| `toast` | 4 | 2 | 4949, 6704–6743 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3407–3416 |
| `chevron_right` | 3 | 2 | 4890, 4920–4939 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7680 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7687–7694 |
| `guestCastContent` | 3 | 2 | 781, 3407–3416 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5523–5539 |
| `guide-date-tab-button` | 3 | 2 | 596, 3778–3786 |
| `headerUserButton` | 3 | 2 | 518–531, 4788 |
| `itemMiscInfo` | 3 | 2 | 3203, 7385–7391 |
| `listItemIcon` | 3 | 2 | 3817–3821, 4476 |
| `noHeaderRight` | 3 | 2 | 1597, 5729–5733 |
| `overview` | 3 | 2 | 3181–3185, 4577 |
| `backdropImageFadeIn` | 2 | 2 | 2617, 7373 |
| `book` | 2 | 2 | 1909, 2401 |
| `btnDeleteImage` | 2 | 2 | 3576, 3792 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3389, 3628 |
| `collapseContent` | 2 | 2 | 3318, 3802 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4703 |
| `editorsChoiceItemLogo` | 2 | 2 | 7632, 7719 |
| `editorsChoiceItemOverview` | 2 | 2 | 7614, 7698 |
| `formDialogFooter-clear` | 2 | 2 | 3313, 3803 |
| `guide-programNameCaret` | 2 | 2 | 269, 5505 |
| `headroom` | 2 | 2 | 6159, 6196 |
| `indicator` | 2 | 2 | 749, 3514 |
| `jellyseerr-card` | 2 | 2 | 7066, 7588 |
| `listItemButton` | 2 | 2 | 989, 7954 |
| `mc-row` | 2 | 2 | 398, 7184 |
| `mdl-radio__focus-circle` | 2 | 2 | 589, 7971 |
| `mdl-radio__inner-circle` | 2 | 2 | 589, 7966 |
| `mdl-radio__outer-circle` | 2 | 2 | 589, 7966 |
| `navMenuOption-selected` | 2 | 2 | 4481, 6995 |
| `nowPlayingInfoContainer` | 2 | 2 | 2962, 5981 |
| `org` | 2 | 2 | 3000, 3030 |
| `page` | 2 | 2 | 2559, 6763 |
| `paperList` | 2 | 2 | 790, 3813 |
| `playlist` | 2 | 2 | 4296, 5959 |
| `programCell-active` | 2 | 2 | 5509, 7924 |
| `programSecondaryTitle` | 2 | 2 | 269, 5557 |
| `queue` | 2 | 2 | 1909, 2401 |
| `reactRoot` | 2 | 2 | 5733, 6573 |
| `recordingFields` | 2 | 2 | 4521, 4658 |
| `runtime` | 2 | 2 | 5893, 5921 |
| `scss` | 2 | 2 | 3438, 3923 |
| `sidebarHeader` | 2 | 2 | 3904, 7001 |
| `tagline` | 2 | 2 | 2467, 4577 |
| `upNextDialog-title` | 2 | 2 | 4979, 5013 |
| `vertical-list` | 2 | 2 | 1720, 7522 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2954, 6139 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2954, 6139 |
| `userPreferencesPage` | 12 | 1 | 7418–7502 |
| `xfusionEpisodes` | 10 | 1 | 7848–7901 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3395–3432 |
| `streaming-lookup-container` | 6 | 1 | 3055–3097 |
| `trackSelectionFieldContainer` | 6 | 1 | 4540–4563 |
| `xfSeason` | 6 | 1 | 7848–7873 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7663–7694 |
| `emby-select-withcolor` | 5 | 1 | 5223–5284 |
| `innerCardFooter` | 5 | 1 | 3208–3237 |
| `itemProgressBar` | 5 | 1 | 2674–2697 |
| `chapterCardImageContainer` | 4 | 1 | 3208–3237 |
| `endTimeText` | 4 | 1 | 5893–5921 |
| `overview-controls` | 4 | 1 | 3181–3193 |
| `startTimeText` | 4 | 1 | 5893–5915 |
| `unairedIndicator` | 4 | 1 | 6934–6955 |
| `xfEp` | 4 | 1 | 7882–7901 |
| `backgroundProgress` | 3 | 1 | 2685–2697 |
| `button-flat` | 3 | 1 | 2935–2945 |
| `cardIndicators` | 3 | 1 | 3499–3509 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 3006–3024 |
| `content` | 3 | 1 | 4606–4634 |
| `emby-select` | 3 | 1 | 5223–5243 |
| `fab` | 3 | 1 | 3596–3609 |
| `listChildrenCollapsible` | 3 | 1 | 4648–4663 |
| `mdl-slider-background-flex` | 3 | 1 | 2776–2789 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `missingIndicator` | 3 | 1 | 6934–6951 |
| `nextUpSection` | 3 | 1 | 4643–4663 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5945–5955 |
| `playbackProgress` | 3 | 1 | 2685–2697 |
| `transcodingProgress` | 3 | 1 | 2685–2697 |
