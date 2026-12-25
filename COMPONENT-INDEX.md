# Index des composants — ElegantFin Cinema Edition v1.6.13

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.13.css` — 8298 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 41 | 18 | 389–477, 705, 775, 823, 1487–1507, 2037–2070, 2097–2101, 2357–2375, 2411, 6095, 6817, 6847–6857, 6993, 7070–7089, 7199–7218, 7257–7264, 7576, 8253 |
| `cardScalable` | 32 | 15 | 389, 419, 465–477, 765–813, 839–878, 2375, 3451, 3573, 3647, 5740, 6831–6857, 6930, 7070, 7226–7264, 8027 |
| `cardImageContainer` | 21 | 13 | 400, 460, 791, 819–848, 878, 936–960, 5890–5894, 5974, 6823, 6930, 6967, 7070–7089, 7248 |
| `material-icons` | 17 | 12 | 326–345, 1664, 1757, 1810, 3408, 3647–3653, 3772, 3894, 4379, 4909, 4939–4958, 5576 |
| `js` | 12 | 11 | 287–299, 1607, 1673, 2208, 2768, 3212, 3556, 5576, 6669, 7012, 7274 |
| `itemDetailPage` | 26 | 10 | 1540, 1673–1695, 1919–1993, 2022–2026, 2118–2136, 2424, 2990, 4504, 4795, 7847–7907 |
| `skinHeader` | 20 | 10 | 262, 1607, 3876–3890, 4221–4259, 5748–5752, 6353–6361, 6427–6459, 6914, 7045, 7967 |
| `nameContainer` | 31 | 9 | 642, 2144–2167, 2208, 2247–2294, 2331, 2362–2366, 5336–5389, 7847–7907, 8266 |
| `backdropCard` | 15 | 9 | 923–929, 1054, 1919–1929, 2049, 2118–2136, 2366–2375, 2402, 2707, 7897 |
| `cardBox` | 14 | 9 | 389–466, 705, 775, 861, 965, 6817, 7070, 7637, 8253 |
| `subtitle` | 22 | 8 | 1919–1929, 2022–2026, 2124–2149, 2208, 2303–2313, 2424, 5397–5430, 7847–7907 |
| `detailPageWrapperContainer` | 17 | 8 | 642, 1518–1528, 1957, 2106, 2144–2167, 2208, 2247–2294, 2362 |
| `emby-button` | 12 | 8 | 581–630, 3180–3187, 3595, 3628, 3730, 4405, 5092, 5144 |
| `parentName` | 26 | 7 | 642, 2149–2167, 2208, 2247–2294, 5342–5389, 5458, 7847–7907 |
| `card-hoverable` | 22 | 7 | 477, 839–929, 5894, 6841, 6967–7002, 7070, 7637 |
| `loginPage` | 21 | 7 | 3723–3740, 5752–5779, 5816–5835, 5869–5894, 6864, 6910, 7237–7264 |
| `listItem` | 20 | 7 | 271, 598, 2379, 4299–4325, 4356–4396, 7614–7631, 8272–8278 |
| `navMenuOption` | 12 | 7 | 598, 690–700, 3936, 4366, 4396, 4486–4491, 7144–7155 |
| `paper-icon-button-light` | 12 | 7 | 545–598, 1664, 1757, 3348–3368, 5092, 5228, 6076 |
| `nowPlayingBar` | 7 | 7 | 287, 2977, 6164, 6880, 6961, 7030, 7581 |
| `detailLogo` | 22 | 6 | 642, 1946–2026, 2118–2167, 2208, 2247–2294, 2362 |
| `btnPlay` | 19 | 6 | 486–506, 545–598, 3657–3702, 3749–3772, 5092, 7711–7716 |
| `emby-tab-button` | 11 | 6 | 598, 652–661, 1040, 6500–6511, 6561–6578, 7979 |
| `verticalSection` | 11 | 6 | 1668, 2594–2599, 4795, 6709, 6923, 7274 |
| `sectionTabs` | 10 | 6 | 1040, 1726, 4259, 6333–6338, 6517, 6561–6583 |
| `person` | 9 | 6 | 1919–1942, 2118–2136, 2366, 2411–2420, 3840, 7842 |
| `mainDrawer` | 7 | 6 | 2942, 3904, 4234, 6864–6880, 7131, 7170 |
| `sectionTitle` | 7 | 6 | 1668, 1736–1743, 4117, 4860, 4887, 5811 |
| `detailImageContainer` | 23 | 5 | 1919–1942, 2037–2136, 2353–2375, 2402–2420, 7897 |
| `detailButton` | 15 | 5 | 545–598, 3638–3702, 3772, 5092, 7711–7716 |
| `osdHeader` | 14 | 5 | 1641–1655, 6305–6361, 6427–6459, 6914, 7581 |
| `cardOverlayContainer` | 12 | 5 | 897–929, 969–989, 1072, 7581, 7614 |
| `cardText-first` | 9 | 5 | 883, 3414–3440, 5955, 6095, 7912–7931 |
| `visualCardBox` | 9 | 5 | 389, 775–813, 839–844, 965, 8253 |
| `cardImageIcon` | 8 | 5 | 381–385, 2366–2375, 2434, 3435, 5974 |
| `headerTop` | 8 | 5 | 2026, 4221–4234, 6328, 6419–6436, 6470–6474 |
| `semiTransparent` | 7 | 5 | 1603, 3876–3890, 5748, 6321–6342, 6378 |
| `portraitCard` | 6 | 5 | 1054, 1138, 1848–1853, 2097, 2707 |
| `raised` | 6 | 5 | 598, 671–682, 3595, 3628, 8197 |
| `skinHeader-withBackground` | 5 | 5 | 1603, 3876, 5748, 6305, 6342 |
| `itemName` | 11 | 4 | 642, 5342–5389, 5476–5493, 8266 |
| `backdropImage` | 10 | 4 | 2494–2522, 2549–2553, 6808, 6930–6938 |
| `sectionTitleTextButton` | 10 | 4 | 411, 4843–4851, 4897–4909, 4939–4958 |
| `button-link` | 9 | 4 | 598–630, 2928–2937, 2999–3009, 7810 |
| `button-submit` | 9 | 4 | 3723–3740, 3816, 5869–5883, 7733–7748 |
| `emby-scroller` | 9 | 4 | 1673, 1706–1712, 7174–7218, 7564–7576 |
| `skip-button` | 9 | 4 | 598, 3703, 5068–5102, 5128–5146 |
| `backgroundContainer` | 8 | 4 | 1997, 2136, 2486, 2527–2545 |
| `detailRibbon` | 8 | 4 | 1565–1589, 1763, 1848–1860, 7842 |
| `mediaInfoItem` | 8 | 4 | 1767–1810, 4388, 7012, 7700–7706 |
| `playedIndicator` | 7 | 4 | 733–744, 3538, 7070–7089, 7126 |
| `cardText-secondary` | 6 | 4 | 271, 883, 3440–3444, 6985–6993 |
| `skinHeader-blurred` | 6 | 4 | 5748, 6321–6328, 7045, 7581–7600 |
| `squareCard` | 6 | 4 | 823, 2366, 2402–2420, 5840–5844 |
| `cardText` | 5 | 4 | 883–893, 3440, 7253, 7912 |
| `emby-scroller-container` | 5 | 4 | 1668–1673, 1706, 2582, 6923 |
| `endsAt` | 5 | 4 | 1788, 4388, 7012, 7700–7706 |
| `musicParentName` | 5 | 4 | 1919, 2136, 2424, 5458–5467 |
| `appfooter` | 4 | 4 | 287, 2650, 6950, 7581 |
| `itemsContainer` | 4 | 4 | 705, 1695, 1730, 4795 |
| `mediaInfoOfficialRating` | 4 | 4 | 1788, 4388, 7012, 7700 |
| `nowPlayingInfoContainer` | 13 | 3 | 2981, 6000, 6026–6081 |
| `mc-row` | 11 | 3 | 400, 7344, 7424–7479 |
| `upNextContainer` | 10 | 3 | 4975–4993, 5019–5045, 6864–6903 |
| `itemSelectionPanel` | 9 | 3 | 852–856, 3380, 3408–3451 |
| `detail-clamp-text` | 8 | 3 | 3147–3174, 3200–3204, 8236 |
| `editorsChoiceHeroMode` | 8 | 3 | 6669–6709, 8027–8043, 8072 |
| `emby-checkbox` | 8 | 3 | 3385, 3422–3426, 3475–3510 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3422–3426, 3456–3475, 3505 |
| `pageTitle` | 8 | 3 | 1616–1655, 6353, 6459 |
| `sliderContainer` | 8 | 3 | 2768, 2794–2832, 2878–2885 |
| `headerButton` | 7 | 3 | 520–598, 5092, 6452 |
| `withBackdrop` | 7 | 3 | 2136, 2486, 2527–2545 |
| `album` | 6 | 3 | 2118–2136, 2371–2375, 2411 |
| `detailSectionContent` | 6 | 3 | 3212, 4586–4596, 4672–4682 |
| `dialog` | 6 | 3 | 3264–3274, 6808, 6864–6903 |
| `listItemBodyText` | 6 | 3 | 4320–4339, 4379, 7631 |
| `scrollX` | 6 | 3 | 371, 1673, 1706–1726 |
| `actionSheetMenuItem` | 5 | 3 | 4299–4310, 4356, 6895 |
| `detailPagePrimaryContent` | 5 | 3 | 1578–1594, 2318, 7053 |
| `emby-tab-button-active` | 5 | 3 | 1040, 3797, 6569–6583 |
| `guideProgramName` | 5 | 3 | 5517–5528, 5571–5576, 8248 |
| `noHomeButtonHeader` | 5 | 3 | 1607, 6353, 6500–6511 |
| `overflowBackdropCard` | 5 | 3 | 923–929, 3418, 5950–5955 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4320–4325, 6201–6207, 6794 |
| `secondary` | 5 | 3 | 271, 4329–4339, 4379 |
| `cardPadder` | 4 | 3 | 385, 965, 3431–3435 |
| `folder` | 4 | 3 | 1848–1853, 3556, 3611 |
| `formDialogFooter` | 4 | 3 | 3332, 3822, 7648–7672 |
| `infoWrapper` | 4 | 3 | 2076–2081, 2318, 2346 |
| `listItemImage` | 4 | 3 | 2684–2689, 4293, 7631 |
| `overview` | 4 | 3 | 3200–3204, 4596, 6087 |
| `programGuideSection` | 4 | 3 | 2379–2394, 4682, 4709 |
| `cardFooter` | 3 | 3 | 3451, 6967, 7002 |
| `collectionItems` | 3 | 3 | 1695, 4682, 4718 |
| `defaultCardBackground` | 3 | 3 | 3573, 5970, 6207 |
| `editorsChoiceContainer` | 3 | 3 | 6669, 6709, 7938 |
| `editorsChoiceItemBanner` | 3 | 3 | 6669, 6703, 7600 |
| `formDialogFooterItem` | 3 | 3 | 3332, 3606, 3749 |
| `formDialogHeader` | 3 | 3 | 3822, 7581, 7648 |
| `iconOsd` | 3 | 3 | 5726, 7581, 7648 |
| `live_tv` | 3 | 3 | 1919, 2411, 3840 |
| `myPreferencesMenuPage` | 3 | 3 | 354, 4495, 4803 |
| `playerStats` | 3 | 3 | 5726, 7648, 7684 |
| `readOnlyContent` | 3 | 3 | 3848, 5829, 6609 |
| `sectionTitle-cards` | 3 | 3 | 1668, 4860, 4946 |
| `sectionTitleContainer` | 3 | 3 | 1695, 1753, 4718 |
| `splide` | 3 | 3 | 6669, 7987, 8027 |
| `tsx` | 3 | 3 | 1054, 4221, 4263 |
| `itemExternalLinks` | 13 | 2 | 2990–3067, 3212 |
| `checkboxOutline` | 12 | 2 | 3385–3426, 3457–3510 |
| `mdl-slider` | 12 | 2 | 2764, 2817–2901 |
| `mc-strip-wrap` | 10 | 2 | 7344, 7424–7479 |
| `itemBackdrop` | 9 | 2 | 1890–1942, 2106 |
| `divUsers` | 7 | 2 | 5840–5844, 7237–7264 |
| `homePage` | 7 | 2 | 4221–4259, 6600 |
| `countIndicator` | 6 | 2 | 724–751, 7648–7672 |
| `detailPagePrimaryContainer` | 6 | 2 | 1552–1594, 2318 |
| `detailsGroupItem` | 6 | 2 | 4548, 4619–4653 |
| `headerLeft` | 6 | 2 | 1622–1655, 6725 |
| `itemDetailsGroup` | 6 | 2 | 4603–4637, 4677–4682 |
| `selectionCommandsPanel` | 6 | 2 | 3342–3376, 7581 |
| `trackSelections` | 6 | 2 | 4517–4548, 4677–4682 |
| `actionSheetContent` | 5 | 2 | 4433–4437, 6864–6903 |
| `detailSection` | 5 | 2 | 4504–4513, 4662–4682 |
| `dialog-fullscreen` | 5 | 2 | 3274, 6864–6903 |
| `emby-textarea` | 5 | 2 | 5233–5252, 5278–5295 |
| `fullSyncIndicator` | 5 | 2 | 724–744, 7648–7672 |
| `mainDetailButtons` | 5 | 2 | 3772–3785, 7711–7716 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2950, 7144–7161 |
| `manualLoginForm` | 5 | 2 | 5811–5855, 5900 |
| `mc-arrow` | 5 | 2 | 7344, 7424–7474 |
| `overview-expand` | 5 | 2 | 3180–3204, 4586 |
| `videoIndicator` | 5 | 2 | 3545–3569, 7648 |
| `visualLoginForm` | 5 | 2 | 5811–5855, 5900 |
| `withSectionTabs` | 5 | 2 | 2536–2553, 6328 |
| `alphaPickerButton` | 4 | 2 | 598, 4733–4745 |
| `com` | 4 | 2 | 1, 3025–3043 |
| `editorsChoiceHeight-500` | 4 | 2 | 8027–8043, 8072 |
| `emby-input` | 4 | 2 | 5242–5252, 5278–5295 |
| `listViewUserDataButtons` | 4 | 2 | 1076–1080, 8272–8278 |
| `mdl-radio__button` | 4 | 2 | 591, 8285–8295 |
| `mdl-radio__circles` | 4 | 2 | 591, 8285–8295 |
| `mediaSourceIndicator` | 4 | 2 | 724–744, 7648 |
| `play_arrow` | 4 | 2 | 3578–3591, 3772 |
| `programCell` | 4 | 2 | 5508, 5567–5576 |
| `sectionTitleContainer-cards` | 4 | 2 | 4855–4882, 4946 |
| `toast` | 4 | 2 | 4968, 6864–6903 |
| `cardOverlayButtonIcon` | 3 | 2 | 977–989, 1065 |
| `castCollapsible` | 3 | 2 | 791, 3426–3435 |
| `chevron_right` | 3 | 2 | 4909, 4939–4958 |
| `detailPageSecondaryContainer` | 3 | 2 | 1573–1598, 1685 |
| `emby-scrollbuttons` | 3 | 2 | 1748–1753, 8004 |
| `emby-scrollbuttons-button` | 3 | 2 | 1757, 8011–8018 |
| `guestCastContent` | 3 | 2 | 791, 3426–3435 |
| `guide-channelHeaderCell` | 3 | 2 | 598, 5542–5558 |
| `guide-date-tab-button` | 3 | 2 | 598, 3797–3805 |
| `headerUserButton` | 3 | 2 | 520–533, 4807 |
| `itemMiscInfo` | 3 | 2 | 3222, 7700–7706 |
| `listItemIcon` | 3 | 2 | 3836–3840, 4495 |
| `noHeaderRight` | 3 | 2 | 1607, 5748–5752 |
| `nowPlayingButtonsContainer` | 3 | 2 | 5960, 6065–6076 |
| `show-animation` | 3 | 2 | 775, 6802–6817 |
| `backdropImageFadeIn` | 2 | 2 | 2627, 7688 |
| `book` | 2 | 2 | 1919, 2411 |
| `btnDeleteImage` | 2 | 2 | 3595, 3811 |
| `cardContent` | 2 | 2 | 791, 823 |
| `cardOverlayButton-hover` | 2 | 2 | 878, 999 |
| `check` | 2 | 2 | 3408, 3647 |
| `collapseContent` | 2 | 2 | 3337, 3821 |
| `collectionItemsContainer` | 2 | 2 | 1695, 4722 |
| `css` | 2 | 2 | 775, 3055 |
| `editorsChoiceItemLogo` | 2 | 2 | 7956, 8043 |
| `editorsChoiceItemOverview` | 2 | 2 | 7938, 8022 |
| `formDialogFooter-clear` | 2 | 2 | 3332, 3822 |
| `guide-programNameCaret` | 2 | 2 | 271, 5524 |
| `headroom` | 2 | 2 | 6316, 6353 |
| `indicator` | 2 | 2 | 751, 3533 |
| `jellyseerr-card` | 2 | 2 | 7226, 7912 |
| `listItemButton` | 2 | 2 | 999, 8278 |
| `mdl-radio__focus-circle` | 2 | 2 | 591, 8295 |
| `mdl-radio__inner-circle` | 2 | 2 | 591, 8290 |
| `mdl-radio__outer-circle` | 2 | 2 | 591, 8290 |
| `navMenuOption-selected` | 2 | 2 | 4500, 7155 |
| `nowPlayingAlbum` | 2 | 2 | 6051, 6192 |
| `nowPlayingArtist` | 2 | 2 | 6051, 6197 |
| `nowPlayingInfoControls` | 2 | 2 | 6015, 6060 |
| `nowPlayingSongName` | 2 | 2 | 6046, 6186 |
| `org` | 2 | 2 | 3019, 3049 |
| `page` | 2 | 2 | 2569, 6923 |
| `paperList` | 2 | 2 | 800, 3832 |
| `playlist` | 2 | 2 | 4315, 5978 |
| `programCell-active` | 2 | 2 | 5528, 8248 |
| `programSecondaryTitle` | 2 | 2 | 271, 5576 |
| `queue` | 2 | 2 | 1919, 2411 |
| `reactRoot` | 2 | 2 | 5752, 6731 |
| `recordingFields` | 2 | 2 | 4540, 4677 |
| `runtime` | 2 | 2 | 5912, 5940 |
| `scss` | 2 | 2 | 3457, 3942 |
| `sidebarHeader` | 2 | 2 | 3923, 7161 |
| `tagline` | 2 | 2 | 2477, 4596 |
| `upNextDialog-title` | 2 | 2 | 4998, 5032 |
| `vertical-list` | 2 | 2 | 1730, 7837 |
| `vertical-wrap` | 2 | 2 | 720, 1695 |
| `videoOsdBottom` | 2 | 2 | 2973, 6296 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2973, 6296 |
| `userPreferencesPage` | 12 | 1 | 7733–7817 |
| `nowPlayingPageImageAudio` | 11 | 1 | 6026–6081 |
| `xfusionEpisodes` | 10 | 1 | 8172–8225 |
| `cardOverlayButton-br` | 8 | 1 | 977–1065 |
| `checkboxContainer` | 7 | 1 | 3414–3451 |
| `mc-strip` | 7 | 1 | 7430–7474 |
| `overflowPortraitCard` | 7 | 1 | 7430–7474 |
| `streaming-lookup-container` | 6 | 1 | 3074–3116 |
| `trackSelectionFieldContainer` | 6 | 1 | 4559–4582 |
| `xfSeason` | 6 | 1 | 8172–8197 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7987–8018 |
| `emby-select-withcolor` | 5 | 1 | 5242–5303 |
| `innerCardFooter` | 5 | 1 | 3227–3256 |
| `itemProgressBar` | 5 | 1 | 2684–2707 |
| `chapterCardImageContainer` | 4 | 1 | 3227–3256 |
| `endTimeText` | 4 | 1 | 5912–5940 |
| `overview-controls` | 4 | 1 | 3200–3212 |
| `startTimeText` | 4 | 1 | 5912–5934 |
| `unairedIndicator` | 4 | 1 | 7094–7115 |
| `xfEp` | 4 | 1 | 8206–8225 |
| `backgroundProgress` | 3 | 1 | 2695–2707 |
| `button-flat` | 3 | 1 | 2954–2964 |
| `cardIndicators` | 3 | 1 | 3518–3528 |
| `cardOverlayFab-primary` | 3 | 1 | 969–989 |
| `content` | 3 | 1 | 4625–4653 |
| `emby-select` | 3 | 1 | 5242–5262 |
| `fab` | 3 | 1 | 3615–3628 |
| `listChildrenCollapsible` | 3 | 1 | 4667–4682 |
| `mc-arrow-prev` | 3 | 1 | 7445–7479 |
| `mdl-slider-background-flex` | 3 | 1 | 2786–2799 |
| `mediaInfoCriticRating` | 3 | 1 | 1829–1838 |
| `missingIndicator` | 3 | 1 | 7094–7111 |
| `nextUpSection` | 3 | 1 | 4662–4682 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5964–5974 |
| `playbackProgress` | 3 | 1 | 2695–2707 |
| `transcodingProgress` | 3 | 1 | 2695–2707 |
