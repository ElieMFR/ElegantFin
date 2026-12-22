# Index des composants — ElegantFin Cinema Edition v1.6.1

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.1.css` — 7914 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 38 | 15 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2328–2346, 2382, 6661, 6691–6701, 6837, 6913–6932, 7042–7061, 7100–7107, 7264 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2346, 3413, 3535, 3609, 5726, 6675–6701, 6774, 6913, 7069–7107, 7706 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5875–5879, 5959, 6667, 6774, 6811, 6913–6932, 7091 |
| `material-icons` | 17 | 12 | 324–343, 1654, 1747, 1800, 3370, 3609–3615, 3734, 3871, 4356, 4894, 4924–4943, 5562 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2179, 2741, 3174, 3518, 5562, 6516, 6856, 7117 |
| `skinHeader` | 20 | 10 | 260, 1597, 3853–3867, 4198–4236, 5734–5738, 6200–6208, 6274–6306, 6758, 6888, 7646 |
| `itemDetailPage` | 22 | 9 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108, 2395, 4481, 4772, 7535–7586 |
| `nameContainer` | 29 | 8 | 640, 2115–2138, 2179, 2218–2265, 2302, 2333–2337, 5322–5375, 7535–7586 |
| `subtitle` | 19 | 8 | 1909–1919, 2012–2016, 2120, 2179, 2274–2284, 2395, 5383–5416, 7535–7586 |
| `backdropCard` | 12 | 8 | 913–919, 1044, 1909–1919, 2039, 2108, 2337–2346, 2373, 2680 |
| `emby-button` | 12 | 8 | 579–628, 3142–3149, 3557, 3590, 3692, 4382, 5077, 5129 |
| `parentName` | 25 | 7 | 640, 2120–2138, 2179, 2218–2265, 5328–5375, 5444, 7535–7586 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5879, 6685, 6811–6846, 6913, 7325 |
| `loginPage` | 21 | 7 | 3685–3702, 5738–5764, 5801–5820, 5854–5879, 6708, 6754, 7080–7107 |
| `detailPageWrapperContainer` | 17 | 7 | 640, 1508–1518, 1947, 2096–2138, 2179, 2218–2265, 2333 |
| `cardBox` | 12 | 7 | 387–464, 703, 851, 955, 6661, 6913, 7325 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3913, 4343, 4373, 4463–4468, 6987–6998 |
| `nowPlayingBar` | 7 | 7 | 285, 2941, 6011, 6724, 6805, 6874, 7269 |
| `detailLogo` | 20 | 6 | 640, 1936–2016, 2108–2138, 2179, 2218–2265, 2333 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3619–3664, 3711–3734, 5077, 7399–7404 |
| `listItem` | 18 | 6 | 269, 596, 2350, 4276–4302, 4333–4373, 7302–7319 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6347–6358, 6408–6425, 7658 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3310–3330, 5077, 5213 |
| `verticalSection` | 11 | 6 | 1658, 2565–2570, 4772, 6555, 6767, 7117 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4236, 6180–6185, 6364, 6408–6430 |
| `person` | 8 | 6 | 1909–1932, 2108, 2337, 2382–2391, 3817, 7530 |
| `mainDrawer` | 7 | 6 | 2906, 3881, 4211, 6708–6724, 6974, 7013 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4094, 4845, 4872, 5796 |
| `detailButton` | 15 | 5 | 543–596, 3600–3664, 3734, 5077, 7399–7404 |
| `osdHeader` | 14 | 5 | 1631–1645, 6152–6208, 6274–6306, 6758, 7269 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7269, 7302 |
| `cardImageIcon` | 8 | 5 | 379–383, 2337–2346, 2405, 3397, 5959 |
| `headerTop` | 8 | 5 | 2016, 4198–4211, 6175, 6266–6283, 6317–6321 |
| `semiTransparent` | 7 | 5 | 1593, 3853–3867, 5734, 6168–6189, 6225 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2680 |
| `raised` | 6 | 5 | 596, 669–680, 3557, 3590, 7876 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3853, 5734, 6152, 6189 |
| `detailImageContainer` | 20 | 4 | 1909–1932, 2027–2108, 2324–2346, 2373–2391 |
| `backdropImage` | 10 | 4 | 2465–2493, 2520–2524, 6654, 6774–6782 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4828–4836, 4882–4894, 4924–4943 |
| `button-link` | 9 | 4 | 596–628, 2892–2901, 2961–2971, 7498 |
| `button-submit` | 9 | 4 | 3685–3702, 3778, 5854–5868, 7421–7436 |
| `emby-scroller` | 9 | 4 | 1663, 1696–1702, 7017–7061, 7252–7264 |
| `skip-button` | 9 | 4 | 596, 3665, 5053–5087, 5113–5131 |
| `cardText-first` | 8 | 4 | 873, 3376–3402, 5940, 7591–7610 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7530 |
| `mediaInfoItem` | 8 | 4 | 1757–1800, 4365, 6856, 7388–7394 |
| `playedIndicator` | 7 | 4 | 731–742, 3500, 6913–6932, 6969 |
| `visualCardBox` | 7 | 4 | 387, 790–803, 829–834, 955 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3402–3406, 6829–6837 |
| `skinHeader-blurred` | 6 | 4 | 5734, 6168–6175, 6888, 7269–7288 |
| `squareCard` | 6 | 4 | 813, 2337, 2373–2391, 5825–5829 |
| `cardText` | 5 | 4 | 873–883, 3402, 7096, 7591 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2553, 6767 |
| `endsAt` | 5 | 4 | 1778, 4365, 6856, 7388–7394 |
| `appfooter` | 4 | 4 | 285, 2623, 6794, 7269 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4772 |
| `mediaInfoOfficialRating` | 4 | 4 | 1778, 4365, 6856, 7388 |
| `itemName` | 10 | 3 | 640, 5328–5375, 5462–5479 |
| `upNextContainer` | 10 | 3 | 4960–4978, 5004–5030, 6708–6747 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3342, 3370–3413 |
| `editorsChoiceHeroMode` | 8 | 3 | 6516–6555, 7706–7722, 7751 |
| `emby-checkbox` | 8 | 3 | 3347, 3384–3388, 3437–3472 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3384–3388, 3418–3437, 3467 |
| `pageTitle` | 8 | 3 | 1606–1645, 6200, 6306 |
| `sliderContainer` | 8 | 3 | 2741, 2767–2805, 2842–2849 |
| `backgroundContainer` | 7 | 3 | 1987, 2457, 2498–2516 |
| `headerButton` | 7 | 3 | 518–596, 5077, 6299 |
| `detailSectionContent` | 6 | 3 | 3174, 4563–4573, 4649–4659 |
| `listItemBodyText` | 6 | 3 | 4297–4316, 4356, 7319 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4276–4287, 4333, 6739 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2289, 6896 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3759, 6416–6430 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6200, 6347–6358 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3380, 5935–5940 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4297–4302, 6048–6054, 6640 |
| `secondary` | 5 | 3 | 269, 4306–4316, 4356 |
| `album` | 4 | 3 | 2108, 2342–2346, 2382 |
| `cardPadder` | 4 | 3 | 383, 955, 3393–3397 |
| `folder` | 4 | 3 | 1838–1843, 3518, 3573 |
| `formDialogFooter` | 4 | 3 | 3294, 3784, 7336–7360 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2289, 2317 |
| `listItemImage` | 4 | 3 | 2657–2662, 4270, 7319 |
| `musicParentName` | 4 | 3 | 1909, 2395, 5444–5453 |
| `programGuideSection` | 4 | 3 | 2350–2365, 4659, 4686 |
| `cardFooter` | 3 | 3 | 3413, 6811, 6846 |
| `collectionItems` | 3 | 3 | 1685, 4659, 4695 |
| `defaultCardBackground` | 3 | 3 | 3535, 5955, 6054 |
| `editorsChoiceContainer` | 3 | 3 | 6516, 6555, 7617 |
| `editorsChoiceItemBanner` | 3 | 3 | 6516, 6549, 7288 |
| `formDialogFooterItem` | 3 | 3 | 3294, 3568, 3711 |
| `formDialogHeader` | 3 | 3 | 3784, 7269, 7336 |
| `iconOsd` | 3 | 3 | 5712, 7269, 7336 |
| `live_tv` | 3 | 3 | 1909, 2382, 3817 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4472, 4780 |
| `playerStats` | 3 | 3 | 5712, 7336, 7372 |
| `readOnlyContent` | 3 | 3 | 3825, 5814, 6456 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4845, 4931 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4695 |
| `splide` | 3 | 3 | 6516, 7666, 7706 |
| `tsx` | 3 | 3 | 1044, 4198, 4240 |
| `itemExternalLinks` | 13 | 2 | 2954–3029, 3174 |
| `checkboxOutline` | 12 | 2 | 3347–3388, 3419–3472 |
| `mdl-slider` | 11 | 2 | 2737, 2790–2865 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `detail-clamp-text` | 7 | 2 | 3109–3136, 3162–3166 |
| `divUsers` | 7 | 2 | 5825–5829, 7080–7107 |
| `homePage` | 7 | 2 | 4198–4236, 6447 |
| `countIndicator` | 6 | 2 | 722–749, 7336–7360 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2289 |
| `detailsGroupItem` | 6 | 2 | 4525, 4596–4630 |
| `headerLeft` | 6 | 2 | 1612–1645, 6571 |
| `itemDetailsGroup` | 6 | 2 | 4580–4614, 4654–4659 |
| `selectionCommandsPanel` | 6 | 2 | 3304–3338, 7269 |
| `trackSelections` | 6 | 2 | 4494–4525, 4654–4659 |
| `withBackdrop` | 6 | 2 | 2457, 2498–2516 |
| `actionSheetContent` | 5 | 2 | 4410–4414, 6708–6747 |
| `detailSection` | 5 | 2 | 4481–4490, 4639–4659 |
| `dialog` | 5 | 2 | 3226–3236, 6708–6747 |
| `dialog-fullscreen` | 5 | 2 | 3236, 6708–6747 |
| `emby-textarea` | 5 | 2 | 5218–5237, 5263–5281 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7336–7360 |
| `mainDetailButtons` | 5 | 2 | 3734–3747, 7399–7404 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2914, 6987–7004 |
| `manualLoginForm` | 5 | 2 | 5796–5840, 5885 |
| `overview-expand` | 5 | 2 | 3142–3166, 4563 |
| `videoIndicator` | 5 | 2 | 3507–3531, 7336 |
| `visualLoginForm` | 5 | 2 | 5796–5840, 5885 |
| `withSectionTabs` | 5 | 2 | 2507–2524, 6175 |
| `alphaPickerButton` | 4 | 2 | 596, 4710–4722 |
| `editorsChoiceHeight-500` | 4 | 2 | 7706–7722, 7751 |
| `emby-input` | 4 | 2 | 5227–5237, 5263–5281 |
| `guideProgramName` | 4 | 2 | 5503–5514, 5557–5562 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7336 |
| `play_arrow` | 4 | 2 | 3540–3553, 3734 |
| `programCell` | 4 | 2 | 5494, 5553–5562 |
| `sectionTitleContainer-cards` | 4 | 2 | 4840–4867, 4931 |
| `toast` | 4 | 2 | 4953, 6708–6747 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3388–3397 |
| `chevron_right` | 3 | 2 | 4894, 4924–4943 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7683 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7690–7697 |
| `guestCastContent` | 3 | 2 | 781, 3388–3397 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5528–5544 |
| `guide-date-tab-button` | 3 | 2 | 596, 3759–3767 |
| `headerUserButton` | 3 | 2 | 518–531, 4784 |
| `itemMiscInfo` | 3 | 2 | 3184, 7388–7394 |
| `listItemIcon` | 3 | 2 | 3813–3817, 4472 |
| `noHeaderRight` | 3 | 2 | 1597, 5734–5738 |
| `overview` | 3 | 2 | 3162–3166, 4573 |
| `backdropImageFadeIn` | 2 | 2 | 2600, 7376 |
| `book` | 2 | 2 | 1909, 2382 |
| `btnDeleteImage` | 2 | 2 | 3557, 3773 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3370, 3609 |
| `collapseContent` | 2 | 2 | 3299, 3783 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4699 |
| `editorsChoiceItemLogo` | 2 | 2 | 7635, 7722 |
| `editorsChoiceItemOverview` | 2 | 2 | 7617, 7701 |
| `formDialogFooter-clear` | 2 | 2 | 3294, 3784 |
| `guide-programNameCaret` | 2 | 2 | 269, 5510 |
| `headroom` | 2 | 2 | 6163, 6200 |
| `indicator` | 2 | 2 | 749, 3495 |
| `jellyseerr-card` | 2 | 2 | 7069, 7591 |
| `mc-row` | 2 | 2 | 398, 7187 |
| `navMenuOption-selected` | 2 | 2 | 4477, 6998 |
| `nowPlayingInfoContainer` | 2 | 2 | 2945, 5985 |
| `org` | 2 | 2 | 2981, 3011 |
| `page` | 2 | 2 | 2540, 6767 |
| `paperList` | 2 | 2 | 790, 3794 |
| `playlist` | 2 | 2 | 4292, 5963 |
| `programSecondaryTitle` | 2 | 2 | 269, 5562 |
| `queue` | 2 | 2 | 1909, 2382 |
| `recordingFields` | 2 | 2 | 4517, 4654 |
| `runtime` | 2 | 2 | 5897, 5925 |
| `scss` | 2 | 2 | 3419, 3919 |
| `sidebarHeader` | 2 | 2 | 3900, 7004 |
| `tagline` | 2 | 2 | 2448, 4573 |
| `upNextDialog-title` | 2 | 2 | 4983, 5017 |
| `vertical-list` | 2 | 2 | 1720, 7525 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2937, 6143 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2937, 6143 |
| `userPreferencesPage` | 12 | 1 | 7421–7505 |
| `xfusionEpisodes` | 10 | 1 | 7851–7904 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3376–3413 |
| `streaming-lookup-container` | 6 | 1 | 3036–3078 |
| `trackSelectionFieldContainer` | 6 | 1 | 4536–4559 |
| `xfSeason` | 6 | 1 | 7851–7876 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7666–7697 |
| `emby-select-withcolor` | 5 | 1 | 5227–5289 |
| `innerCardFooter` | 5 | 1 | 3189–3218 |
| `itemProgressBar` | 5 | 1 | 2657–2680 |
| `chapterCardImageContainer` | 4 | 1 | 3189–3218 |
| `endTimeText` | 4 | 1 | 5897–5925 |
| `overview-controls` | 4 | 1 | 3162–3174 |
| `startTimeText` | 4 | 1 | 5897–5919 |
| `unairedIndicator` | 4 | 1 | 6937–6958 |
| `xfEp` | 4 | 1 | 7885–7904 |
| `backgroundProgress` | 3 | 1 | 2668–2680 |
| `button-flat` | 3 | 1 | 2918–2928 |
| `cardIndicators` | 3 | 1 | 3480–3490 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 2987–3005 |
| `content` | 3 | 1 | 4602–4630 |
| `emby-select` | 3 | 1 | 5227–5247 |
| `fab` | 3 | 1 | 3577–3590 |
| `listChildrenCollapsible` | 3 | 1 | 4644–4659 |
| `mdl-slider-background-flex` | 3 | 1 | 2759–2772 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `missingIndicator` | 3 | 1 | 6937–6954 |
| `nextUpSection` | 3 | 1 | 4639–4659 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5949–5959 |
| `playbackProgress` | 3 | 1 | 2668–2680 |
| `serverInfo` | 3 | 1 | 3798–3807 |
| `transcodingProgress` | 3 | 1 | 2668–2680 |
