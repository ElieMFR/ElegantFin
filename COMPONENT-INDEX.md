# Index des composants — ElegantFin Cinema Edition v1.5.20

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.20.css` — 8400 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 456–486, 517–554, 801, 914, 1590–1610, 2219–2252, 2279–2283, 2560–2578, 2614, 7121, 7157–7167, 7315, 7411–7430, 7508–7534, 7573–7580, 7750 |
| `cardScalable` | 31 | 15 | 456, 486, 542–554, 864–904, 930–974, 2578, 3672, 3798, 3875, 6144, 7135–7167, 7243, 7411, 7542–7580, 8189 |
| `cardImageContainer` | 21 | 13 | 467, 537, 882, 910–939, 974, 1032–1056, 6301–6305, 6385, 7127, 7243, 7285, 7411–7430, 7564 |
| `material-icons` | 17 | 13 | 393–412, 1810, 1908, 1961, 3629, 3803, 3875–3881, 3995, 4159, 4726, 5286, 5320–5328, 5954 |
| `itemDetailPage` | 23 | 12 | 1653, 1734, 1819, 1846, 2075–2115, 2150–2165, 2201–2205, 2315, 2627, 4860, 5157, 8003–8060 |
| `js` | 13 | 12 | 330, 360, 1720–1734, 1819, 2386, 2989, 3433, 3777, 5954, 6987, 7334, 7590 |
| `skinHeader` | 20 | 11 | 296, 1734, 4139–4155, 4533, 4579–4606, 6152–6156, 6641–6649, 6719–6751, 7227, 7382, 8120 |
| `emby-button` | 14 | 11 | 664–681, 708–726, 3267, 3401–3408, 3823, 3856, 3962, 4020, 4752, 5462, 5515 |
| `nameContainer` | 30 | 9 | 738, 2322–2345, 2386, 2415, 2450–2497, 2534, 2565–2569, 5710–5763, 8003–8060 |
| `parentName` | 26 | 8 | 738, 2327–2345, 2386, 2415, 2450–2497, 5716–5763, 5836, 8003–8060 |
| `detailLogo` | 20 | 8 | 738, 2104–2115, 2150–2165, 2192–2205, 2315–2345, 2415, 2450–2497, 2565 |
| `subtitle` | 19 | 8 | 2075–2085, 2201–2205, 2327, 2386, 2506–2516, 2627, 5771–5804, 8003–8060 |
| `detailPageWrapperContainer` | 17 | 8 | 738, 1621–1631, 2115, 2288, 2322–2345, 2415, 2450–2497, 2565 |
| `cardBox` | 13 | 8 | 456–486, 517–543, 801, 952–956, 1061, 7121, 7411, 7815 |
| `backdropCard` | 12 | 8 | 1019–1025, 1157, 2075–2085, 2231, 2315, 2569–2578, 2605, 2922 |
| `card-hoverable` | 22 | 7 | 554, 930–1025, 6305, 7145, 7285–7324, 7411, 7815 |
| `loginPage` | 20 | 7 | 3955–3962, 6156–6190, 6227–6246, 6280–6305, 7174, 7223, 7553–7580 |
| `listItem` | 19 | 7 | 314, 681, 2582, 4646–4672, 4703–4743, 4788, 7792–7809 |
| `navMenuOption` | 12 | 7 | 681, 786–796, 4208, 4713, 4743, 4842–4847, 7453–7464 |
| `paper-icon-button-light` | 12 | 7 | 626–681, 1734, 1810, 1908, 3569–3589, 5462, 5599 |
| `nowPlayingBar` | 7 | 7 | 330, 3191, 6437, 7190, 7279, 7368, 7755 |
| `emby-tab-button` | 11 | 6 | 681, 748–757, 1143, 6802–6813, 6871–6888, 8132 |
| `sectionTabs` | 11 | 6 | 1143, 1877, 4606, 6621–6626, 6819–6820, 6871–6893 |
| `verticalSection` | 11 | 6 | 1814, 2814–2819, 5157, 7236, 7334, 7590 |
| `button-link` | 10 | 6 | 681, 708–726, 3142–3151, 3211–3221, 3267, 7966 |
| `headerTop` | 8 | 6 | 2205, 4533, 4579, 6616, 6711–6728, 6762–6766 |
| `person` | 8 | 6 | 2075–2100, 2315, 2569, 2614–2623, 4091, 7998 |
| `mainDrawer` | 7 | 6 | 3156, 4173, 4579, 7174–7190, 7440, 7479 |
| `sectionTitle` | 7 | 6 | 1814, 1887–1894, 4426, 5234, 5264, 6222 |
| `scss` | 6 | 6 | 296, 829, 1087, 3678, 4214, 7334 |
| `detailImageContainer` | 20 | 5 | 2075–2100, 2219–2283, 2315, 2556–2578, 2605–2623 |
| `btnPlay` | 18 | 5 | 563–587, 626–681, 3885–3934, 3972–3995, 5462 |
| `osdHeader` | 14 | 5 | 1783–1801, 6593–6649, 6719–6751, 7227, 7755 |
| `cardOverlayContainer` | 12 | 5 | 993–1025, 1065–1087, 1175, 7755, 7792 |
| `cardImageIcon` | 8 | 5 | 448–452, 2569–2578, 2641, 3656, 6385 |
| `semiTransparent` | 7 | 5 | 1716, 4139–4155, 6152, 6609–6630, 6666 |
| `emby-scroller-container` | 6 | 5 | 1814–1819, 1857, 2802, 7236, 7334 |
| `portraitCard` | 6 | 5 | 1157, 1241, 1999–2004, 2279, 2922 |
| `raised` | 6 | 5 | 681, 767–778, 3823, 3856, 8362 |
| `appfooter` | 5 | 5 | 330, 2865, 6776, 7268, 7755 |
| `skinHeader-withBackground` | 5 | 5 | 1716, 4139, 6152, 6593, 6630 |
| `detailButton` | 14 | 4 | 626–681, 3866–3934, 3995, 5462 |
| `itemName` | 11 | 4 | 738, 2386, 5716–5763, 5854–5871 |
| `backdropImage` | 10 | 4 | 2701–2729, 2756–2760, 7114, 7243–7251 |
| `emby-scroller` | 10 | 4 | 1819, 1857–1863, 7483–7534, 7734–7750 |
| `upNextContainer` | 10 | 4 | 5345–5363, 5389–5415, 7174–7190, 7216 |
| `sectionTitleTextButton` | 9 | 4 | 478, 5217–5225, 5274–5286, 5320–5328 |
| `skip-button` | 9 | 4 | 681, 3935, 5438–5472, 5499–5517 |
| `backgroundContainer` | 8 | 4 | 2169, 2693, 2734–2752, 2784 |
| `button-submit` | 8 | 4 | 3955–3962, 4050, 6280–6294, 7877–7892 |
| `cardText-first` | 8 | 4 | 979, 3635–3661, 6366, 8065–8084 |
| `detailRibbon` | 8 | 4 | 1678–1702, 1914, 1999–2011, 7998 |
| `visualCardBox` | 7 | 4 | 456, 891–904, 930–935, 1061 |
| `actionSheetMenuItem` | 6 | 4 | 681, 4646–4657, 4703, 7208 |
| `cardText-secondary` | 6 | 4 | 314, 979, 3661–3665, 7307–7315 |
| `skinHeader-blurred` | 6 | 4 | 6152, 6609–6616, 7382, 7755–7774 |
| `squareCard` | 6 | 4 | 914, 2569, 2605–2623, 6251–6255 |
| `cardText` | 5 | 4 | 979–989, 3661, 7569, 8065 |
| `itemsContainer` | 4 | 4 | 801, 1846, 1881, 5157 |
| `tsx` | 4 | 4 | 1157, 1734, 4533, 4610 |
| `x` | 4 | 4 | 2386, 4214, 5819, 7334 |
| `itemSelectionPanel` | 9 | 3 | 943–947, 3601, 3629–3672 |
| `emby-checkbox` | 8 | 3 | 3606, 3643–3647, 3696–3731 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3643–3647, 3677–3696, 3726 |
| `pageTitle` | 8 | 3 | 1758–1801, 6641, 6751 |
| `sliderContainer` | 8 | 3 | 2989, 3017–3055, 3092–3099 |
| `headerButton` | 7 | 3 | 601–681, 5462, 6744 |
| `homePage` | 7 | 3 | 4533, 4579–4606, 6910 |
| `playedIndicator` | 7 | 3 | 829–843, 3759, 7411–7435 |
| `detailSectionContent` | 6 | 3 | 3433, 4942–4952, 5031–5041 |
| `editorsChoiceHeroMode` | 6 | 3 | 6986–6987, 8189–8208, 8237 |
| `listItemBodyText` | 6 | 3 | 4667–4686, 4726, 7809 |
| `mediaInfoItem` | 6 | 3 | 1918–1961, 4735, 7334 |
| `scrollX` | 6 | 3 | 438, 1819, 1857–1877 |
| `actionSheetContent` | 5 | 3 | 4780–4784, 7174–7190, 7216 |
| `detailPagePrimaryContent` | 5 | 3 | 1691–1707, 2521, 7394 |
| `dialog` | 5 | 3 | 3485–3495, 7174–7190, 7216 |
| `dialog-fullscreen` | 5 | 3 | 3495, 7174–7190, 7216 |
| `emby-input` | 5 | 3 | 5613–5623, 5651–5669, 7892 |
| `emby-tab-button-active` | 5 | 3 | 1143, 4031, 6879–6893 |
| `guideProgramName` | 5 | 3 | 681, 5895–5906, 5949–5954 |
| `noHomeButtonHeader` | 5 | 3 | 1734, 6641, 6802–6813 |
| `overflowBackdropCard` | 5 | 3 | 1019–1025, 3639, 6361–6366 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4667–4672, 6474–6480, 7100 |
| `secondary` | 5 | 3 | 314, 4676–4686, 4726 |
| `album` | 4 | 3 | 2315, 2574–2578, 2614 |
| `cardPadder` | 4 | 3 | 452, 1061, 3652–3656 |
| `emby-scrollbuttons` | 4 | 3 | 1899–1904, 7590, 8166 |
| `folder` | 4 | 3 | 1999–2004, 3777, 3839 |
| `formDialogFooter` | 4 | 3 | 3553, 4057, 7826–7850 |
| `infoWrapper` | 4 | 3 | 2258–2263, 2521, 2549 |
| `listItemIcon` | 4 | 3 | 4087–4091, 4788, 4851 |
| `listItemImage` | 4 | 3 | 2899–2904, 4640, 7809 |
| `musicParentName` | 4 | 3 | 2075, 2627, 5836–5845 |
| `programGuideSection` | 4 | 3 | 2582–2597, 5041, 5068 |
| `toast` | 4 | 3 | 5338, 7174–7190, 7216 |
| `cardFooter` | 3 | 3 | 3672, 7285, 7324 |
| `check` | 3 | 3 | 3629, 3875, 4788 |
| `collectionItems` | 3 | 3 | 1846, 5041, 5077 |
| `defaultCardBackground` | 3 | 3 | 3798, 6381, 6480 |
| `endsAt` | 3 | 3 | 1939, 4735, 7334 |
| `formDialogFooterItem` | 3 | 3 | 3553, 3834, 3972 |
| `formDialogHeader` | 3 | 3 | 4057, 7755, 7826 |
| `iconOsd` | 3 | 3 | 6130, 7755, 7826 |
| `live_tv` | 3 | 3 | 2075, 2614, 4091 |
| `mediaInfoOfficialRating` | 3 | 3 | 1939, 4735, 7334 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4851, 5165 |
| `playerStats` | 3 | 3 | 6130, 7826, 7862 |
| `readOnlyContent` | 3 | 3 | 4099, 6240, 6926 |
| `sectionTitle-cards` | 3 | 3 | 1814, 5234, 5316 |
| `sectionTitleContainer` | 3 | 3 | 1846, 1904, 5077 |
| `splide` | 3 | 3 | 6987, 8140, 8189 |
| `itemExternalLinks` | 13 | 2 | 3204–3282, 3433 |
| `checkboxOutline` | 12 | 2 | 3606–3647, 3678–3731 |
| `mdl-slider` | 11 | 2 | 2985, 3040–3115 |
| `itemBackdrop` | 9 | 2 | 2041–2100, 2288 |
| `cardOverlayButton-br` | 8 | 2 | 1073, 1102–1168 |
| `detail-clamp-text` | 7 | 2 | 3369–3395, 3421–3425 |
| `divUsers` | 7 | 2 | 6251–6255, 7553–7580 |
| `countIndicator` | 6 | 2 | 820–850, 7826–7850 |
| `detailPagePrimaryContainer` | 6 | 2 | 1665–1707, 2521 |
| `detailsGroupItem` | 6 | 2 | 4904, 4975–5012 |
| `headerLeft` | 6 | 2 | 1764–1801, 7031 |
| `itemDetailsGroup` | 6 | 2 | 4959–4996, 5036–5041 |
| `selectionCommandsPanel` | 6 | 2 | 3563–3597, 7755 |
| `trackSelections` | 6 | 2 | 4873–4904, 5036–5041 |
| `withBackdrop` | 6 | 2 | 2693, 2734–2752 |
| `detailSection` | 5 | 2 | 4860–4869, 5021–5041 |
| `emby-textarea` | 5 | 2 | 5604–5623, 5651–5669 |
| `fullSyncIndicator` | 5 | 2 | 820–843, 7826–7850 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3164, 7453–7470 |
| `manualLoginForm` | 5 | 2 | 6222–6266, 6311 |
| `overview-expand` | 5 | 2 | 3401–3425, 4942 |
| `videoIndicator` | 5 | 2 | 3766–3794, 7826 |
| `visualLoginForm` | 5 | 2 | 6222–6266, 6311 |
| `withSectionTabs` | 5 | 2 | 2743–2760, 6616 |
| `alphaPickerButton` | 4 | 2 | 681, 5092–5104 |
| `editorsChoiceHeight-500` | 4 | 2 | 8189–8208, 8237 |
| `emby-select` | 4 | 2 | 5613–5634, 7892 |
| `mediaSourceIndicator` | 4 | 2 | 820–843, 7826 |
| `play_arrow` | 4 | 2 | 3803–3819, 3995 |
| `programCell` | 4 | 2 | 5886, 5945–5954 |
| `sectionTitleContainer-cards` | 4 | 2 | 5229–5259, 5316 |
| `alphaPicker-fixed-right` | 3 | 2 | 2784, 5104–5115 |
| `cardOverlayButton` | 3 | 2 | 1087, 1130–1135 |
| `cardOverlayButtonIcon` | 3 | 2 | 1073–1085, 1168 |
| `castCollapsible` | 3 | 2 | 882, 3647–3656 |
| `detailPageSecondaryContainer` | 3 | 2 | 1686–1711, 1836 |
| `emby-scrollbuttons-button` | 3 | 2 | 1908, 8173–8180 |
| `guestCastContent` | 3 | 2 | 882, 3647–3656 |
| `guide-channelHeaderCell` | 3 | 2 | 681, 5920–5936 |
| `guide-date-tab-button` | 3 | 2 | 681, 4031–4039 |
| `headerUserButton` | 3 | 2 | 601–614, 5169 |
| `noHeaderRight` | 3 | 2 | 1734, 6152–6156 |
| `overview` | 3 | 2 | 3421–3425, 4952 |
| `add` | 2 | 2 | 1819, 7334 |
| `backdropImageFadeIn` | 2 | 2 | 2849, 7866 |
| `book` | 2 | 2 | 2075, 2614 |
| `btnDeleteImage` | 2 | 2 | 3823, 4045 |
| `cardContent` | 2 | 2 | 882, 914 |
| `cardOverlayButton-hover` | 2 | 2 | 974, 1102 |
| `chevron_right` | 2 | 2 | 5286, 5328 |
| `classList` | 2 | 2 | 1819, 7334 |
| `collapseContent` | 2 | 2 | 3558, 4055 |
| `collectionItemsContainer` | 2 | 2 | 1846, 5081 |
| `content-primary` | 2 | 2 | 5151, 5200 |
| `editorsChoiceContainer` | 2 | 2 | 6987, 8091 |
| `editorsChoiceItemBanner` | 2 | 2 | 6987, 7774 |
| `editorsChoiceItemLogo` | 2 | 2 | 8109, 8208 |
| `editorsChoiceItemOverview` | 2 | 2 | 8091, 8184 |
| `f5f5f5` | 2 | 2 | 5438, 5477 |
| `fieldDescription` | 2 | 2 | 314, 7892 |
| `formDialogFooter-clear` | 2 | 2 | 3553, 4057 |
| `guide-programNameCaret` | 2 | 2 | 314, 5902 |
| `headroom` | 2 | 2 | 6604, 6641 |
| `indicator` | 2 | 2 | 850, 3754 |
| `jellyseerr-card` | 2 | 2 | 7542, 8065 |
| `mc-row` | 2 | 2 | 467, 7666 |
| `navMenuOption-selected` | 2 | 2 | 4856, 7464 |
| `nowPlayingInfoContainer` | 2 | 2 | 3195, 6411 |
| `org` | 2 | 2 | 3231, 3261 |
| `page` | 2 | 2 | 2784, 7236 |
| `paperList` | 2 | 2 | 891, 4068 |
| `playlist` | 2 | 2 | 4662, 6389 |
| `programSecondaryTitle` | 2 | 2 | 314, 5954 |
| `queue` | 2 | 2 | 2075, 2614 |
| `reactRoot` | 2 | 2 | 4533, 7037 |
| `recordingFields` | 2 | 2 | 4896, 5036 |
| `runtime` | 2 | 2 | 6323, 6351 |
| `sidebarHeader` | 2 | 2 | 4195, 7470 |
| `tagline` | 2 | 2 | 2684, 4952 |
| `upNextDialog-title` | 2 | 2 | 5368, 5402 |
| `vertical-list` | 2 | 2 | 1881, 7993 |
| `vertical-wrap` | 2 | 2 | 816, 1846 |
| `videoOsdBottom` | 2 | 2 | 3187, 6584 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3187, 6584 |
| `userPreferencesPage` | 12 | 1 | 7877–7973 |
| `xfusionEpisodes` | 10 | 1 | 8337–8390 |
| `checkboxContainer` | 7 | 1 | 3635–3672 |
| `itemProgressBar` | 6 | 1 | 2899–2933 |
| `streaming-lookup-container` | 6 | 1 | 3289–3334 |
| `trackSelectionFieldContainer` | 6 | 1 | 4915–4938 |
| `xfSeason` | 6 | 1 | 8337–8362 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8140–8180 |
| `emby-select-withcolor` | 5 | 1 | 5613–5677 |
| `innerCardFooter` | 5 | 1 | 3448–3477 |
| `chapterCardImageContainer` | 4 | 1 | 3448–3477 |
| `endTimeText` | 4 | 1 | 6323–6351 |
| `overview-controls` | 4 | 1 | 3421–3433 |
| `startTimeText` | 4 | 1 | 6323–6345 |
| `xfEp` | 4 | 1 | 8371–8390 |
| `backgroundProgress` | 3 | 1 | 2910–2922 |
| `button-flat` | 3 | 1 | 3168–3178 |
| `cardIndicators` | 3 | 1 | 3739–3749 |
| `cardOverlayFab-primary` | 3 | 1 | 1065–1087 |
| `com` | 3 | 1 | 3237–3255 |
| `content` | 3 | 1 | 4981–5012 |
| `fab` | 3 | 1 | 3843–3856 |
| `listChildrenCollapsible` | 3 | 1 | 5026–5041 |
| `mainDetailButtons` | 3 | 1 | 3995–4008 |
| `mdl-slider-background-flex` | 3 | 1 | 3009–3022 |
| `mediaInfoCriticRating` | 3 | 1 | 1980–1989 |
| `nextUpSection` | 3 | 1 | 5021–5041 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6375–6385 |
| `playbackProgress` | 3 | 1 | 2910–2922 |
| `serverInfo` | 3 | 1 | 4072–4081 |
| `transcodingProgress` | 3 | 1 | 2910–2922 |
