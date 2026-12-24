# Index des composants — ElegantFin Cinema Edition v1.6.4

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.4.css` — 7979 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 392–480, 708, 818, 1482–1502, 2032–2065, 2092–2096, 2352–2370, 2406, 6662, 6692–6702, 6838, 6915–6934, 7044–7063, 7102–7109, 7266, 7934 |
| `cardScalable` | 31 | 15 | 392, 422, 468–480, 768–808, 834–873, 2370, 3437, 3559, 3633, 5726, 6676–6702, 6775, 6915, 7071–7109, 7708 |
| `cardImageContainer` | 21 | 13 | 403, 463, 786, 814–843, 873, 931–955, 5876–5880, 5960, 6668, 6775, 6812, 6915–6934, 7093 |
| `material-icons` | 17 | 12 | 329–348, 1659, 1752, 1805, 3394, 3633–3639, 3758, 3880, 4365, 4895, 4925–4944, 5562 |
| `js` | 12 | 11 | 290–302, 1602, 1668, 2203, 2763, 3198, 3542, 5562, 6517, 6857, 7119 |
| `itemDetailPage` | 25 | 10 | 1535, 1668–1690, 1914–1988, 2017–2021, 2113–2131, 2419, 2976, 4490, 4781, 7537–7588 |
| `skinHeader` | 20 | 10 | 265, 1602, 3862–3876, 4207–4245, 5734–5738, 6201–6209, 6275–6307, 6759, 6890, 7648 |
| `nameContainer` | 30 | 9 | 645, 2139–2162, 2203, 2242–2289, 2326, 2357–2361, 5322–5375, 7537–7588, 7947 |
| `subtitle` | 21 | 8 | 1914–1924, 2017–2021, 2119–2144, 2203, 2298–2308, 2419, 5383–5416, 7537–7588 |
| `detailPageWrapperContainer` | 17 | 8 | 645, 1513–1523, 1952, 2101, 2139–2162, 2203, 2242–2289, 2357 |
| `backdropCard` | 14 | 8 | 918–924, 1049, 1914–1924, 2044, 2113–2131, 2361–2370, 2397, 2702 |
| `cardBox` | 13 | 8 | 392–469, 708, 856, 960, 6662, 6915, 7327, 7934 |
| `emby-button` | 12 | 8 | 584–633, 3166–3173, 3581, 3614, 3716, 4391, 5078, 5130 |
| `parentName` | 25 | 7 | 645, 2144–2162, 2203, 2242–2289, 5328–5375, 5444, 7537–7588 |
| `card-hoverable` | 22 | 7 | 480, 834–924, 5880, 6686, 6812–6847, 6915, 7327 |
| `loginPage` | 21 | 7 | 3709–3726, 5738–5765, 5802–5821, 5855–5880, 6709, 6755, 7082–7109 |
| `listItem` | 20 | 7 | 274, 601, 2374, 4285–4311, 4342–4382, 7304–7321, 7953–7959 |
| `navMenuOption` | 12 | 7 | 601, 693–703, 3922, 4352, 4382, 4472–4477, 6989–7000 |
| `nowPlayingBar` | 7 | 7 | 290, 2963, 6012, 6725, 6806, 6875, 7271 |
| `detailLogo` | 22 | 6 | 645, 1941–2021, 2113–2162, 2203, 2242–2289, 2357 |
| `btnPlay` | 19 | 6 | 489–509, 548–601, 3643–3688, 3735–3758, 5078, 7401–7406 |
| `emby-tab-button` | 11 | 6 | 601, 655–664, 1035, 6348–6359, 6409–6426, 7660 |
| `paper-icon-button-light` | 11 | 6 | 548–601, 1659, 1752, 3334–3354, 5078, 5214 |
| `verticalSection` | 11 | 6 | 1663, 2589–2594, 4781, 6556, 6768, 7119 |
| `sectionTabs` | 10 | 6 | 1035, 1721, 4245, 6181–6186, 6365, 6409–6431 |
| `person` | 9 | 6 | 1914–1937, 2113–2131, 2361, 2406–2415, 3826, 7532 |
| `mainDrawer` | 7 | 6 | 2928, 3890, 4220, 6709–6725, 6976, 7015 |
| `sectionTitle` | 7 | 6 | 1663, 1731–1738, 4103, 4846, 4873, 5797 |
| `detailButton` | 15 | 5 | 548–601, 3624–3688, 3758, 5078, 7401–7406 |
| `osdHeader` | 14 | 5 | 1636–1650, 6153–6209, 6275–6307, 6759, 7271 |
| `cardOverlayContainer` | 12 | 5 | 892–924, 964–984, 1067, 7271, 7304 |
| `cardImageIcon` | 8 | 5 | 384–388, 2361–2370, 2429, 3421, 5960 |
| `headerTop` | 8 | 5 | 2021, 4207–4220, 6176, 6267–6284, 6318–6322 |
| `visualCardBox` | 8 | 5 | 392, 795–808, 834–839, 960, 7934 |
| `semiTransparent` | 7 | 5 | 1598, 3862–3876, 5734, 6169–6190, 6226 |
| `portraitCard` | 6 | 5 | 1049, 1133, 1843–1848, 2092, 2702 |
| `raised` | 6 | 5 | 601, 674–685, 3581, 3614, 7878 |
| `skinHeader-withBackground` | 5 | 5 | 1598, 3862, 5734, 6153, 6190 |
| `detailImageContainer` | 22 | 4 | 1914–1937, 2032–2131, 2348–2370, 2397–2415 |
| `itemName` | 11 | 4 | 645, 5328–5375, 5462–5479, 7947 |
| `backdropImage` | 10 | 4 | 2489–2517, 2544–2548, 6655, 6775–6783 |
| `sectionTitleTextButton` | 10 | 4 | 414, 4829–4837, 4883–4895, 4925–4944 |
| `button-link` | 9 | 4 | 601–633, 2914–2923, 2985–2995, 7500 |
| `button-submit` | 9 | 4 | 3709–3726, 3802, 5855–5869, 7423–7438 |
| `emby-scroller` | 9 | 4 | 1668, 1701–1707, 7019–7063, 7254–7266 |
| `skip-button` | 9 | 4 | 601, 3689, 5054–5088, 5114–5132 |
| `backgroundContainer` | 8 | 4 | 1992, 2131, 2481, 2522–2540 |
| `cardText-first` | 8 | 4 | 878, 3400–3426, 5941, 7593–7612 |
| `detailRibbon` | 8 | 4 | 1560–1584, 1758, 1843–1855, 7532 |
| `mediaInfoItem` | 8 | 4 | 1762–1805, 4374, 6857, 7390–7396 |
| `playedIndicator` | 7 | 4 | 736–747, 3524, 6915–6934, 6971 |
| `cardText-secondary` | 6 | 4 | 274, 878, 3426–3430, 6830–6838 |
| `skinHeader-blurred` | 6 | 4 | 5734, 6169–6176, 6890, 7271–7290 |
| `squareCard` | 6 | 4 | 818, 2361, 2397–2415, 5826–5830 |
| `cardText` | 5 | 4 | 878–888, 3426, 7098, 7593 |
| `emby-scroller-container` | 5 | 4 | 1663–1668, 1701, 2577, 6768 |
| `endsAt` | 5 | 4 | 1783, 4374, 6857, 7390–7396 |
| `musicParentName` | 5 | 4 | 1914, 2131, 2419, 5444–5453 |
| `appfooter` | 4 | 4 | 290, 2645, 6795, 7271 |
| `itemsContainer` | 4 | 4 | 708, 1690, 1725, 4781 |
| `mediaInfoOfficialRating` | 4 | 4 | 1783, 4374, 6857, 7390 |
| `upNextContainer` | 10 | 3 | 4961–4979, 5005–5031, 6709–6748 |
| `itemSelectionPanel` | 9 | 3 | 847–851, 3366, 3394–3437 |
| `detail-clamp-text` | 8 | 3 | 3133–3160, 3186–3190, 7917 |
| `editorsChoiceHeroMode` | 8 | 3 | 6517–6556, 7708–7724, 7753 |
| `emby-checkbox` | 8 | 3 | 3371, 3408–3412, 3461–3496 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3408–3412, 3442–3461, 3491 |
| `pageTitle` | 8 | 3 | 1611–1650, 6201, 6307 |
| `sliderContainer` | 8 | 3 | 2763, 2789–2827, 2864–2871 |
| `headerButton` | 7 | 3 | 523–601, 5078, 6300 |
| `withBackdrop` | 7 | 3 | 2131, 2481, 2522–2540 |
| `album` | 6 | 3 | 2113–2131, 2366–2370, 2406 |
| `detailSectionContent` | 6 | 3 | 3198, 4572–4582, 4658–4668 |
| `listItemBodyText` | 6 | 3 | 4306–4325, 4365, 7321 |
| `scrollX` | 6 | 3 | 374, 1668, 1701–1721 |
| `actionSheetMenuItem` | 5 | 3 | 4285–4296, 4342, 6740 |
| `detailPagePrimaryContent` | 5 | 3 | 1573–1589, 2313, 6898 |
| `emby-tab-button-active` | 5 | 3 | 1035, 3783, 6417–6431 |
| `guideProgramName` | 5 | 3 | 5503–5514, 5557–5562, 7929 |
| `noHomeButtonHeader` | 5 | 3 | 1602, 6201, 6348–6359 |
| `overflowBackdropCard` | 5 | 3 | 918–924, 3404, 5936–5941 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4306–4311, 6049–6055, 6641 |
| `secondary` | 5 | 3 | 274, 4315–4325, 4365 |
| `cardPadder` | 4 | 3 | 388, 960, 3417–3421 |
| `folder` | 4 | 3 | 1843–1848, 3542, 3597 |
| `formDialogFooter` | 4 | 3 | 3318, 3808, 7338–7362 |
| `infoWrapper` | 4 | 3 | 2071–2076, 2313, 2341 |
| `listItemImage` | 4 | 3 | 2679–2684, 4279, 7321 |
| `programGuideSection` | 4 | 3 | 2374–2389, 4668, 4695 |
| `cardFooter` | 3 | 3 | 3437, 6812, 6847 |
| `collectionItems` | 3 | 3 | 1690, 4668, 4704 |
| `defaultCardBackground` | 3 | 3 | 3559, 5956, 6055 |
| `editorsChoiceContainer` | 3 | 3 | 6517, 6556, 7619 |
| `editorsChoiceItemBanner` | 3 | 3 | 6517, 6550, 7290 |
| `formDialogFooterItem` | 3 | 3 | 3318, 3592, 3735 |
| `formDialogHeader` | 3 | 3 | 3808, 7271, 7338 |
| `iconOsd` | 3 | 3 | 5712, 7271, 7338 |
| `live_tv` | 3 | 3 | 1914, 2406, 3826 |
| `myPreferencesMenuPage` | 3 | 3 | 357, 4481, 4789 |
| `playerStats` | 3 | 3 | 5712, 7338, 7374 |
| `readOnlyContent` | 3 | 3 | 3834, 5815, 6457 |
| `sectionTitle-cards` | 3 | 3 | 1663, 4846, 4932 |
| `sectionTitleContainer` | 3 | 3 | 1690, 1748, 4704 |
| `splide` | 3 | 3 | 6517, 7668, 7708 |
| `tsx` | 3 | 3 | 1049, 4207, 4249 |
| `itemExternalLinks` | 13 | 2 | 2976–3053, 3198 |
| `checkboxOutline` | 12 | 2 | 3371–3412, 3443–3496 |
| `mdl-slider` | 11 | 2 | 2759, 2812–2887 |
| `itemBackdrop` | 9 | 2 | 1885–1937, 2101 |
| `divUsers` | 7 | 2 | 5826–5830, 7082–7109 |
| `homePage` | 7 | 2 | 4207–4245, 6448 |
| `countIndicator` | 6 | 2 | 727–754, 7338–7362 |
| `detailPagePrimaryContainer` | 6 | 2 | 1547–1589, 2313 |
| `detailsGroupItem` | 6 | 2 | 4534, 4605–4639 |
| `headerLeft` | 6 | 2 | 1617–1650, 6572 |
| `itemDetailsGroup` | 6 | 2 | 4589–4623, 4663–4668 |
| `selectionCommandsPanel` | 6 | 2 | 3328–3362, 7271 |
| `trackSelections` | 6 | 2 | 4503–4534, 4663–4668 |
| `actionSheetContent` | 5 | 2 | 4419–4423, 6709–6748 |
| `detailSection` | 5 | 2 | 4490–4499, 4648–4668 |
| `dialog` | 5 | 2 | 3250–3260, 6709–6748 |
| `dialog-fullscreen` | 5 | 2 | 3260, 6709–6748 |
| `emby-textarea` | 5 | 2 | 5219–5238, 5264–5281 |
| `fullSyncIndicator` | 5 | 2 | 727–747, 7338–7362 |
| `mainDetailButtons` | 5 | 2 | 3758–3771, 7401–7406 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2936, 6989–7006 |
| `manualLoginForm` | 5 | 2 | 5797–5841, 5886 |
| `overview-expand` | 5 | 2 | 3166–3190, 4572 |
| `videoIndicator` | 5 | 2 | 3531–3555, 7338 |
| `visualLoginForm` | 5 | 2 | 5797–5841, 5886 |
| `withSectionTabs` | 5 | 2 | 2531–2548, 6176 |
| `alphaPickerButton` | 4 | 2 | 601, 4719–4731 |
| `editorsChoiceHeight-500` | 4 | 2 | 7708–7724, 7753 |
| `emby-input` | 4 | 2 | 5228–5238, 5264–5281 |
| `listViewUserDataButtons` | 4 | 2 | 1071–1075, 7953–7959 |
| `mdl-radio__button` | 4 | 2 | 594, 7966–7976 |
| `mdl-radio__circles` | 4 | 2 | 594, 7966–7976 |
| `mediaSourceIndicator` | 4 | 2 | 727–747, 7338 |
| `play_arrow` | 4 | 2 | 3564–3577, 3758 |
| `programCell` | 4 | 2 | 5494, 5553–5562 |
| `sectionTitleContainer-cards` | 4 | 2 | 4841–4868, 4932 |
| `toast` | 4 | 2 | 4954, 6709–6748 |
| `cardOverlayButtonIcon` | 3 | 2 | 972–984, 1060 |
| `castCollapsible` | 3 | 2 | 786, 3412–3421 |
| `chevron_right` | 3 | 2 | 4895, 4925–4944 |
| `detailPageSecondaryContainer` | 3 | 2 | 1568–1593, 1680 |
| `emby-scrollbuttons` | 3 | 2 | 1743–1748, 7685 |
| `emby-scrollbuttons-button` | 3 | 2 | 1752, 7692–7699 |
| `guestCastContent` | 3 | 2 | 786, 3412–3421 |
| `guide-channelHeaderCell` | 3 | 2 | 601, 5528–5544 |
| `guide-date-tab-button` | 3 | 2 | 601, 3783–3791 |
| `headerUserButton` | 3 | 2 | 523–536, 4793 |
| `itemMiscInfo` | 3 | 2 | 3208, 7390–7396 |
| `listItemIcon` | 3 | 2 | 3822–3826, 4481 |
| `noHeaderRight` | 3 | 2 | 1602, 5734–5738 |
| `overview` | 3 | 2 | 3186–3190, 4582 |
| `backdropImageFadeIn` | 2 | 2 | 2622, 7378 |
| `book` | 2 | 2 | 1914, 2406 |
| `btnDeleteImage` | 2 | 2 | 3581, 3797 |
| `cardContent` | 2 | 2 | 786, 818 |
| `cardOverlayButton-hover` | 2 | 2 | 873, 994 |
| `check` | 2 | 2 | 3394, 3633 |
| `collapseContent` | 2 | 2 | 3323, 3807 |
| `collectionItemsContainer` | 2 | 2 | 1690, 4708 |
| `editorsChoiceItemLogo` | 2 | 2 | 7637, 7724 |
| `editorsChoiceItemOverview` | 2 | 2 | 7619, 7703 |
| `formDialogFooter-clear` | 2 | 2 | 3318, 3808 |
| `guide-programNameCaret` | 2 | 2 | 274, 5510 |
| `headroom` | 2 | 2 | 6164, 6201 |
| `indicator` | 2 | 2 | 754, 3519 |
| `jellyseerr-card` | 2 | 2 | 7071, 7593 |
| `listItemButton` | 2 | 2 | 994, 7959 |
| `mc-row` | 2 | 2 | 403, 7189 |
| `mdl-radio__focus-circle` | 2 | 2 | 594, 7976 |
| `mdl-radio__inner-circle` | 2 | 2 | 594, 7971 |
| `mdl-radio__outer-circle` | 2 | 2 | 594, 7971 |
| `navMenuOption-selected` | 2 | 2 | 4486, 7000 |
| `nowPlayingInfoContainer` | 2 | 2 | 2967, 5986 |
| `org` | 2 | 2 | 3005, 3035 |
| `page` | 2 | 2 | 2564, 6768 |
| `paperList` | 2 | 2 | 795, 3818 |
| `playlist` | 2 | 2 | 4301, 5964 |
| `programCell-active` | 2 | 2 | 5514, 7929 |
| `programSecondaryTitle` | 2 | 2 | 274, 5562 |
| `queue` | 2 | 2 | 1914, 2406 |
| `reactRoot` | 2 | 2 | 5738, 6578 |
| `recordingFields` | 2 | 2 | 4526, 4663 |
| `runtime` | 2 | 2 | 5898, 5926 |
| `scss` | 2 | 2 | 3443, 3928 |
| `sidebarHeader` | 2 | 2 | 3909, 7006 |
| `tagline` | 2 | 2 | 2472, 4582 |
| `upNextDialog-title` | 2 | 2 | 4984, 5018 |
| `vertical-list` | 2 | 2 | 1725, 7527 |
| `vertical-wrap` | 2 | 2 | 723, 1690 |
| `videoOsdBottom` | 2 | 2 | 2959, 6144 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2959, 6144 |
| `userPreferencesPage` | 12 | 1 | 7423–7507 |
| `xfusionEpisodes` | 10 | 1 | 7853–7906 |
| `cardOverlayButton-br` | 8 | 1 | 972–1060 |
| `checkboxContainer` | 7 | 1 | 3400–3437 |
| `streaming-lookup-container` | 6 | 1 | 3060–3102 |
| `trackSelectionFieldContainer` | 6 | 1 | 4545–4568 |
| `xfSeason` | 6 | 1 | 7853–7878 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7668–7699 |
| `emby-select-withcolor` | 5 | 1 | 5228–5289 |
| `innerCardFooter` | 5 | 1 | 3213–3242 |
| `itemProgressBar` | 5 | 1 | 2679–2702 |
| `chapterCardImageContainer` | 4 | 1 | 3213–3242 |
| `endTimeText` | 4 | 1 | 5898–5926 |
| `overview-controls` | 4 | 1 | 3186–3198 |
| `startTimeText` | 4 | 1 | 5898–5920 |
| `unairedIndicator` | 4 | 1 | 6939–6960 |
| `xfEp` | 4 | 1 | 7887–7906 |
| `backgroundProgress` | 3 | 1 | 2690–2702 |
| `button-flat` | 3 | 1 | 2940–2950 |
| `cardIndicators` | 3 | 1 | 3504–3514 |
| `cardOverlayFab-primary` | 3 | 1 | 964–984 |
| `com` | 3 | 1 | 3011–3029 |
| `content` | 3 | 1 | 4611–4639 |
| `emby-select` | 3 | 1 | 5228–5248 |
| `fab` | 3 | 1 | 3601–3614 |
| `listChildrenCollapsible` | 3 | 1 | 4653–4668 |
| `mdl-slider-background-flex` | 3 | 1 | 2781–2794 |
| `mediaInfoCriticRating` | 3 | 1 | 1824–1833 |
| `missingIndicator` | 3 | 1 | 6939–6956 |
| `nextUpSection` | 3 | 1 | 4648–4668 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5950–5960 |
| `playbackProgress` | 3 | 1 | 2690–2702 |
| `transcodingProgress` | 3 | 1 | 2690–2702 |
