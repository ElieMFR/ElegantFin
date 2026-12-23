# Index des composants — ElegantFin Cinema Edition v1.6.3

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.6.3.css` — 7953 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 387–475, 703, 813, 1477–1497, 2027–2060, 2087–2091, 2328–2346, 2382, 6636, 6666–6676, 6812, 6889–6908, 7018–7037, 7076–7083, 7240, 7908 |
| `cardScalable` | 31 | 15 | 387, 417, 463–475, 763–803, 829–868, 2346, 3411, 3533, 3607, 5700, 6650–6676, 6749, 6889, 7045–7083, 7682 |
| `cardImageContainer` | 21 | 13 | 398, 458, 781, 809–838, 868, 926–950, 5850–5854, 5934, 6642, 6749, 6786, 6889–6908, 7067 |
| `material-icons` | 17 | 12 | 324–343, 1654, 1747, 1800, 3368, 3607–3613, 3732, 3854, 4339, 4869, 4899–4918, 5536 |
| `js` | 12 | 11 | 285–297, 1597, 1663, 2179, 2739, 3172, 3516, 5536, 6491, 6831, 7093 |
| `skinHeader` | 20 | 10 | 260, 1597, 3836–3850, 4181–4219, 5708–5712, 6175–6183, 6249–6281, 6733, 6864, 7622 |
| `nameContainer` | 30 | 9 | 640, 2115–2138, 2179, 2218–2265, 2302, 2333–2337, 5296–5349, 7511–7562, 7921 |
| `itemDetailPage` | 22 | 9 | 1530, 1663–1685, 1909–1983, 2012–2016, 2108, 2395, 4464, 4755, 7511–7562 |
| `subtitle` | 19 | 8 | 1909–1919, 2012–2016, 2120, 2179, 2274–2284, 2395, 5357–5390, 7511–7562 |
| `cardBox` | 13 | 8 | 387–464, 703, 851, 955, 6636, 6889, 7301, 7908 |
| `backdropCard` | 12 | 8 | 913–919, 1044, 1909–1919, 2039, 2108, 2337–2346, 2373, 2678 |
| `emby-button` | 12 | 8 | 579–628, 3140–3147, 3555, 3588, 3690, 4365, 5052, 5104 |
| `parentName` | 25 | 7 | 640, 2120–2138, 2179, 2218–2265, 5302–5349, 5418, 7511–7562 |
| `card-hoverable` | 22 | 7 | 475, 829–919, 5854, 6660, 6786–6821, 6889, 7301 |
| `loginPage` | 21 | 7 | 3683–3700, 5712–5739, 5776–5795, 5829–5854, 6683, 6729, 7056–7083 |
| `listItem` | 20 | 7 | 269, 596, 2350, 4259–4285, 4316–4356, 7278–7295, 7927–7933 |
| `detailPageWrapperContainer` | 17 | 7 | 640, 1508–1518, 1947, 2096–2138, 2179, 2218–2265, 2333 |
| `navMenuOption` | 12 | 7 | 596, 688–698, 3896, 4326, 4356, 4446–4451, 6963–6974 |
| `nowPlayingBar` | 7 | 7 | 285, 2939, 5986, 6699, 6780, 6849, 7245 |
| `detailLogo` | 20 | 6 | 640, 1936–2016, 2108–2138, 2179, 2218–2265, 2333 |
| `btnPlay` | 19 | 6 | 484–504, 543–596, 3617–3662, 3709–3732, 5052, 7375–7380 |
| `emby-tab-button` | 11 | 6 | 596, 650–659, 1030, 6322–6333, 6383–6400, 7634 |
| `paper-icon-button-light` | 11 | 6 | 543–596, 1654, 1747, 3308–3328, 5052, 5188 |
| `verticalSection` | 11 | 6 | 1658, 2565–2570, 4755, 6530, 6742, 7093 |
| `sectionTabs` | 10 | 6 | 1030, 1716, 4219, 6155–6160, 6339, 6383–6405 |
| `person` | 8 | 6 | 1909–1932, 2108, 2337, 2382–2391, 3800, 7506 |
| `mainDrawer` | 7 | 6 | 2904, 3864, 4194, 6683–6699, 6950, 6989 |
| `sectionTitle` | 7 | 6 | 1658, 1726–1733, 4077, 4820, 4847, 5771 |
| `detailButton` | 15 | 5 | 543–596, 3598–3662, 3732, 5052, 7375–7380 |
| `osdHeader` | 14 | 5 | 1631–1645, 6127–6183, 6249–6281, 6733, 7245 |
| `cardOverlayContainer` | 12 | 5 | 887–919, 959–979, 1062, 7245, 7278 |
| `cardImageIcon` | 8 | 5 | 379–383, 2337–2346, 2405, 3395, 5934 |
| `headerTop` | 8 | 5 | 2016, 4181–4194, 6150, 6241–6258, 6292–6296 |
| `visualCardBox` | 8 | 5 | 387, 790–803, 829–834, 955, 7908 |
| `semiTransparent` | 7 | 5 | 1593, 3836–3850, 5708, 6143–6164, 6200 |
| `portraitCard` | 6 | 5 | 1044, 1128, 1838–1843, 2087, 2678 |
| `raised` | 6 | 5 | 596, 669–680, 3555, 3588, 7852 |
| `skinHeader-withBackground` | 5 | 5 | 1593, 3836, 5708, 6127, 6164 |
| `detailImageContainer` | 20 | 4 | 1909–1932, 2027–2108, 2324–2346, 2373–2391 |
| `itemName` | 11 | 4 | 640, 5302–5349, 5436–5453, 7921 |
| `backdropImage` | 10 | 4 | 2465–2493, 2520–2524, 6629, 6749–6757 |
| `sectionTitleTextButton` | 10 | 4 | 409, 4803–4811, 4857–4869, 4899–4918 |
| `button-link` | 9 | 4 | 596–628, 2890–2899, 2959–2969, 7474 |
| `button-submit` | 9 | 4 | 3683–3700, 3776, 5829–5843, 7397–7412 |
| `emby-scroller` | 9 | 4 | 1663, 1696–1702, 6993–7037, 7228–7240 |
| `skip-button` | 9 | 4 | 596, 3663, 5028–5062, 5088–5106 |
| `cardText-first` | 8 | 4 | 873, 3374–3400, 5915, 7567–7586 |
| `detailRibbon` | 8 | 4 | 1555–1579, 1753, 1838–1850, 7506 |
| `mediaInfoItem` | 8 | 4 | 1757–1800, 4348, 6831, 7364–7370 |
| `playedIndicator` | 7 | 4 | 731–742, 3498, 6889–6908, 6945 |
| `cardText-secondary` | 6 | 4 | 269, 873, 3400–3404, 6804–6812 |
| `skinHeader-blurred` | 6 | 4 | 5708, 6143–6150, 6864, 7245–7264 |
| `squareCard` | 6 | 4 | 813, 2337, 2373–2391, 5800–5804 |
| `cardText` | 5 | 4 | 873–883, 3400, 7072, 7567 |
| `emby-scroller-container` | 5 | 4 | 1658–1663, 1696, 2553, 6742 |
| `endsAt` | 5 | 4 | 1778, 4348, 6831, 7364–7370 |
| `appfooter` | 4 | 4 | 285, 2621, 6769, 7245 |
| `itemsContainer` | 4 | 4 | 703, 1685, 1720, 4755 |
| `mediaInfoOfficialRating` | 4 | 4 | 1778, 4348, 6831, 7364 |
| `upNextContainer` | 10 | 3 | 4935–4953, 4979–5005, 6683–6722 |
| `itemSelectionPanel` | 9 | 3 | 842–846, 3340, 3368–3411 |
| `detail-clamp-text` | 8 | 3 | 3107–3134, 3160–3164, 7891 |
| `editorsChoiceHeroMode` | 8 | 3 | 6491–6530, 7682–7698, 7727 |
| `emby-checkbox` | 8 | 3 | 3345, 3382–3386, 3435–3470 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3382–3386, 3416–3435, 3465 |
| `pageTitle` | 8 | 3 | 1606–1645, 6175, 6281 |
| `sliderContainer` | 8 | 3 | 2739, 2765–2803, 2840–2847 |
| `backgroundContainer` | 7 | 3 | 1987, 2457, 2498–2516 |
| `headerButton` | 7 | 3 | 518–596, 5052, 6274 |
| `detailSectionContent` | 6 | 3 | 3172, 4546–4556, 4632–4642 |
| `listItemBodyText` | 6 | 3 | 4280–4299, 4339, 7295 |
| `scrollX` | 6 | 3 | 369, 1663, 1696–1716 |
| `actionSheetMenuItem` | 5 | 3 | 4259–4270, 4316, 6714 |
| `detailPagePrimaryContent` | 5 | 3 | 1568–1584, 2289, 6872 |
| `emby-tab-button-active` | 5 | 3 | 1030, 3757, 6391–6405 |
| `guideProgramName` | 5 | 3 | 5477–5488, 5531–5536, 7903 |
| `noHomeButtonHeader` | 5 | 3 | 1597, 6175, 6322–6333 |
| `overflowBackdropCard` | 5 | 3 | 913–919, 3378, 5910–5915 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4280–4285, 6023–6029, 6615 |
| `secondary` | 5 | 3 | 269, 4289–4299, 4339 |
| `album` | 4 | 3 | 2108, 2342–2346, 2382 |
| `cardPadder` | 4 | 3 | 383, 955, 3391–3395 |
| `folder` | 4 | 3 | 1838–1843, 3516, 3571 |
| `formDialogFooter` | 4 | 3 | 3292, 3782, 7312–7336 |
| `infoWrapper` | 4 | 3 | 2066–2071, 2289, 2317 |
| `listItemImage` | 4 | 3 | 2655–2660, 4253, 7295 |
| `musicParentName` | 4 | 3 | 1909, 2395, 5418–5427 |
| `programGuideSection` | 4 | 3 | 2350–2365, 4642, 4669 |
| `cardFooter` | 3 | 3 | 3411, 6786, 6821 |
| `collectionItems` | 3 | 3 | 1685, 4642, 4678 |
| `defaultCardBackground` | 3 | 3 | 3533, 5930, 6029 |
| `editorsChoiceContainer` | 3 | 3 | 6491, 6530, 7593 |
| `editorsChoiceItemBanner` | 3 | 3 | 6491, 6524, 7264 |
| `formDialogFooterItem` | 3 | 3 | 3292, 3566, 3709 |
| `formDialogHeader` | 3 | 3 | 3782, 7245, 7312 |
| `iconOsd` | 3 | 3 | 5686, 7245, 7312 |
| `live_tv` | 3 | 3 | 1909, 2382, 3800 |
| `myPreferencesMenuPage` | 3 | 3 | 352, 4455, 4763 |
| `playerStats` | 3 | 3 | 5686, 7312, 7348 |
| `readOnlyContent` | 3 | 3 | 3808, 5789, 6431 |
| `sectionTitle-cards` | 3 | 3 | 1658, 4820, 4906 |
| `sectionTitleContainer` | 3 | 3 | 1685, 1743, 4678 |
| `splide` | 3 | 3 | 6491, 7642, 7682 |
| `tsx` | 3 | 3 | 1044, 4181, 4223 |
| `itemExternalLinks` | 13 | 2 | 2952–3027, 3172 |
| `checkboxOutline` | 12 | 2 | 3345–3386, 3417–3470 |
| `mdl-slider` | 11 | 2 | 2735, 2788–2863 |
| `itemBackdrop` | 9 | 2 | 1880–1932, 2096 |
| `divUsers` | 7 | 2 | 5800–5804, 7056–7083 |
| `homePage` | 7 | 2 | 4181–4219, 6422 |
| `countIndicator` | 6 | 2 | 722–749, 7312–7336 |
| `detailPagePrimaryContainer` | 6 | 2 | 1542–1584, 2289 |
| `detailsGroupItem` | 6 | 2 | 4508, 4579–4613 |
| `headerLeft` | 6 | 2 | 1612–1645, 6546 |
| `itemDetailsGroup` | 6 | 2 | 4563–4597, 4637–4642 |
| `selectionCommandsPanel` | 6 | 2 | 3302–3336, 7245 |
| `trackSelections` | 6 | 2 | 4477–4508, 4637–4642 |
| `withBackdrop` | 6 | 2 | 2457, 2498–2516 |
| `actionSheetContent` | 5 | 2 | 4393–4397, 6683–6722 |
| `detailSection` | 5 | 2 | 4464–4473, 4622–4642 |
| `dialog` | 5 | 2 | 3224–3234, 6683–6722 |
| `dialog-fullscreen` | 5 | 2 | 3234, 6683–6722 |
| `emby-textarea` | 5 | 2 | 5193–5212, 5238–5255 |
| `fullSyncIndicator` | 5 | 2 | 722–742, 7312–7336 |
| `mainDetailButtons` | 5 | 2 | 3732–3745, 7375–7380 |
| `mainDrawer-scrollContainer` | 5 | 2 | 2912, 6963–6980 |
| `manualLoginForm` | 5 | 2 | 5771–5815, 5860 |
| `overview-expand` | 5 | 2 | 3140–3164, 4546 |
| `videoIndicator` | 5 | 2 | 3505–3529, 7312 |
| `visualLoginForm` | 5 | 2 | 5771–5815, 5860 |
| `withSectionTabs` | 5 | 2 | 2507–2524, 6150 |
| `alphaPickerButton` | 4 | 2 | 596, 4693–4705 |
| `editorsChoiceHeight-500` | 4 | 2 | 7682–7698, 7727 |
| `emby-input` | 4 | 2 | 5202–5212, 5238–5255 |
| `listViewUserDataButtons` | 4 | 2 | 1066–1070, 7927–7933 |
| `mdl-radio__button` | 4 | 2 | 589, 7940–7950 |
| `mdl-radio__circles` | 4 | 2 | 589, 7940–7950 |
| `mediaSourceIndicator` | 4 | 2 | 722–742, 7312 |
| `play_arrow` | 4 | 2 | 3538–3551, 3732 |
| `programCell` | 4 | 2 | 5468, 5527–5536 |
| `sectionTitleContainer-cards` | 4 | 2 | 4815–4842, 4906 |
| `toast` | 4 | 2 | 4928, 6683–6722 |
| `cardOverlayButtonIcon` | 3 | 2 | 967–979, 1055 |
| `castCollapsible` | 3 | 2 | 781, 3386–3395 |
| `chevron_right` | 3 | 2 | 4869, 4899–4918 |
| `detailPageSecondaryContainer` | 3 | 2 | 1563–1588, 1675 |
| `emby-scrollbuttons` | 3 | 2 | 1738–1743, 7659 |
| `emby-scrollbuttons-button` | 3 | 2 | 1747, 7666–7673 |
| `guestCastContent` | 3 | 2 | 781, 3386–3395 |
| `guide-channelHeaderCell` | 3 | 2 | 596, 5502–5518 |
| `guide-date-tab-button` | 3 | 2 | 596, 3757–3765 |
| `headerUserButton` | 3 | 2 | 518–531, 4767 |
| `itemMiscInfo` | 3 | 2 | 3182, 7364–7370 |
| `listItemIcon` | 3 | 2 | 3796–3800, 4455 |
| `noHeaderRight` | 3 | 2 | 1597, 5708–5712 |
| `overview` | 3 | 2 | 3160–3164, 4556 |
| `backdropImageFadeIn` | 2 | 2 | 2598, 7352 |
| `book` | 2 | 2 | 1909, 2382 |
| `btnDeleteImage` | 2 | 2 | 3555, 3771 |
| `cardContent` | 2 | 2 | 781, 813 |
| `cardOverlayButton-hover` | 2 | 2 | 868, 989 |
| `check` | 2 | 2 | 3368, 3607 |
| `collapseContent` | 2 | 2 | 3297, 3781 |
| `collectionItemsContainer` | 2 | 2 | 1685, 4682 |
| `editorsChoiceItemLogo` | 2 | 2 | 7611, 7698 |
| `editorsChoiceItemOverview` | 2 | 2 | 7593, 7677 |
| `formDialogFooter-clear` | 2 | 2 | 3292, 3782 |
| `guide-programNameCaret` | 2 | 2 | 269, 5484 |
| `headroom` | 2 | 2 | 6138, 6175 |
| `indicator` | 2 | 2 | 749, 3493 |
| `jellyseerr-card` | 2 | 2 | 7045, 7567 |
| `listItemButton` | 2 | 2 | 989, 7933 |
| `mc-row` | 2 | 2 | 398, 7163 |
| `mdl-radio__focus-circle` | 2 | 2 | 589, 7950 |
| `mdl-radio__inner-circle` | 2 | 2 | 589, 7945 |
| `mdl-radio__outer-circle` | 2 | 2 | 589, 7945 |
| `navMenuOption-selected` | 2 | 2 | 4460, 6974 |
| `nowPlayingInfoContainer` | 2 | 2 | 2943, 5960 |
| `org` | 2 | 2 | 2979, 3009 |
| `page` | 2 | 2 | 2540, 6742 |
| `paperList` | 2 | 2 | 790, 3792 |
| `playlist` | 2 | 2 | 4275, 5938 |
| `programCell-active` | 2 | 2 | 5488, 7903 |
| `programSecondaryTitle` | 2 | 2 | 269, 5536 |
| `queue` | 2 | 2 | 1909, 2382 |
| `reactRoot` | 2 | 2 | 5712, 6552 |
| `recordingFields` | 2 | 2 | 4500, 4637 |
| `runtime` | 2 | 2 | 5872, 5900 |
| `scss` | 2 | 2 | 3417, 3902 |
| `sidebarHeader` | 2 | 2 | 3883, 6980 |
| `tagline` | 2 | 2 | 2448, 4556 |
| `upNextDialog-title` | 2 | 2 | 4958, 4992 |
| `vertical-list` | 2 | 2 | 1720, 7501 |
| `vertical-wrap` | 2 | 2 | 718, 1685 |
| `videoOsdBottom` | 2 | 2 | 2935, 6118 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 2935, 6118 |
| `userPreferencesPage` | 12 | 1 | 7397–7481 |
| `xfusionEpisodes` | 10 | 1 | 7827–7880 |
| `cardOverlayButton-br` | 8 | 1 | 967–1055 |
| `checkboxContainer` | 7 | 1 | 3374–3411 |
| `streaming-lookup-container` | 6 | 1 | 3034–3076 |
| `trackSelectionFieldContainer` | 6 | 1 | 4519–4542 |
| `xfSeason` | 6 | 1 | 7827–7852 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 7642–7673 |
| `emby-select-withcolor` | 5 | 1 | 5202–5263 |
| `innerCardFooter` | 5 | 1 | 3187–3216 |
| `itemProgressBar` | 5 | 1 | 2655–2678 |
| `chapterCardImageContainer` | 4 | 1 | 3187–3216 |
| `endTimeText` | 4 | 1 | 5872–5900 |
| `overview-controls` | 4 | 1 | 3160–3172 |
| `startTimeText` | 4 | 1 | 5872–5894 |
| `unairedIndicator` | 4 | 1 | 6913–6934 |
| `xfEp` | 4 | 1 | 7861–7880 |
| `backgroundProgress` | 3 | 1 | 2666–2678 |
| `button-flat` | 3 | 1 | 2916–2926 |
| `cardIndicators` | 3 | 1 | 3478–3488 |
| `cardOverlayFab-primary` | 3 | 1 | 959–979 |
| `com` | 3 | 1 | 2985–3003 |
| `content` | 3 | 1 | 4585–4613 |
| `emby-select` | 3 | 1 | 5202–5222 |
| `fab` | 3 | 1 | 3575–3588 |
| `listChildrenCollapsible` | 3 | 1 | 4627–4642 |
| `mdl-slider-background-flex` | 3 | 1 | 2757–2770 |
| `mediaInfoCriticRating` | 3 | 1 | 1819–1828 |
| `missingIndicator` | 3 | 1 | 6913–6930 |
| `nextUpSection` | 3 | 1 | 4622–4642 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 5924–5934 |
| `playbackProgress` | 3 | 1 | 2666–2678 |
| `transcodingProgress` | 3 | 1 | 2666–2678 |
