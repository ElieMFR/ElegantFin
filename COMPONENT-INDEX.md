# Index des composants — ElegantFin Cinema Edition v1.5.11

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.11.css` — 8198 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 38 | 16 | 451–481, 512–547, 785, 898, 1574–1594, 2203–2236, 2263–2267, 2544–2562, 2598, 7052, 7088–7098, 7244, 7340–7359, 7437–7459, 7489–7496, 7666 |
| `cardScalable` | 29 | 14 | 451, 481, 535–547, 848–888, 914–958, 2562, 3656, 3776, 3853, 6111, 7066–7098, 7174, 7340, 7480–7496 |
| `cardImageContainer` | 21 | 13 | 462, 530, 866, 894–923, 958, 1016–1040, 6265–6269, 6349, 7058, 7174, 7214, 7340–7359, 7480 |
| `material-icons` | 17 | 13 | 393–412, 1794, 1892, 1945, 3613, 3781, 3853–3859, 3979, 4143, 4710, 5253, 5287–5295, 5921 |
| `itemDetailPage` | 23 | 12 | 1637, 1718, 1803, 1830, 2059–2099, 2134–2149, 2185–2189, 2299, 2611, 4845, 5146, 7919–7976 |
| `skinHeader` | 21 | 12 | 296, 1718, 4123–4139, 4517, 4563–4590, 6119–6123, 6558, 6614–6622, 6692–6724, 7158, 7311, 8036 |
| `js` | 13 | 12 | 330, 360, 1704–1718, 1803, 2370, 2973, 3417, 3755, 5921, 6930, 7263, 7506 |
| `emby-button` | 14 | 11 | 657–674, 701–719, 3251, 3385–3392, 3801, 3834, 3946, 4004, 4736, 5429, 5482 |
| `nameContainer` | 30 | 9 | 731, 2306–2329, 2370, 2399, 2434–2481, 2518, 2549–2553, 5677–5730, 7919–7976 |
| `parentName` | 26 | 8 | 731, 2311–2329, 2370, 2399, 2434–2481, 5683–5730, 5803, 7919–7976 |
| `detailLogo` | 20 | 8 | 731, 2088–2099, 2134–2149, 2176–2189, 2299–2329, 2399, 2434–2481, 2549 |
| `subtitle` | 19 | 8 | 2059–2069, 2185–2189, 2311, 2370, 2490–2500, 2611, 5738–5771, 7919–7976 |
| `detailPageWrapperContainer` | 17 | 8 | 731, 1605–1615, 2099, 2272, 2306–2329, 2399, 2434–2481, 2549 |
| `cardBox` | 13 | 8 | 451–481, 512–536, 785, 936–940, 1045, 7052, 7340, 7731 |
| `backdropCard` | 12 | 8 | 1003–1009, 1141, 2059–2069, 2215, 2299, 2553–2562, 2589, 2906 |
| `card-hoverable` | 22 | 7 | 547, 914–1009, 6269, 7076, 7214–7253, 7340, 7731 |
| `listItem` | 19 | 7 | 314, 674, 2566, 4630–4656, 4687–4727, 4772, 7708–7725 |
| `loginPage` | 19 | 7 | 3940–3946, 6123–6157, 6195–6214, 6250–6269, 7105, 7154, 7469–7496 |
| `emby-tab-button` | 12 | 7 | 674, 741–750, 1127, 3915, 6775–6786, 6814–6831, 8048 |
| `navMenuOption` | 12 | 7 | 674, 770–780, 4192, 4697, 4727, 4826–4831, 7382–7393 |
| `paper-icon-button-light` | 12 | 7 | 619–674, 1718, 1794, 1892, 3553–3573, 5429, 5566 |
| `nowPlayingBar` | 7 | 7 | 330, 3175, 6401, 7121, 7208, 7297, 7671 |
| `sectionTabs` | 12 | 6 | 1127, 1861, 3915, 4590, 6594–6599, 6792–6836 |
| `verticalSection` | 11 | 6 | 1798, 2798–2803, 5146, 7167, 7263, 7506 |
| `button-link` | 10 | 6 | 674, 701–719, 3126–3135, 3195–3205, 3251, 7882 |
| `headerTop` | 9 | 6 | 2189, 4517, 4563, 6564–6589, 6684–6701, 6735–6739 |
| `person` | 8 | 6 | 2059–2084, 2299, 2553, 2598–2607, 4075, 7914 |
| `mainDrawer` | 7 | 6 | 3140, 4157, 4563, 7105–7121, 7369, 7408 |
| `scss` | 6 | 6 | 296, 813, 1071, 3662, 4198, 7263 |
| `detailImageContainer` | 20 | 5 | 2059–2084, 2203–2267, 2299, 2540–2562, 2589–2607 |
| `btnPlay` | 18 | 5 | 556–580, 619–674, 3863–3914, 3956–3979, 5429 |
| `osdHeader` | 16 | 5 | 1767–1785, 6553–6622, 6692–6724, 7158, 7671 |
| `cardOverlayContainer` | 12 | 5 | 977–1009, 1049–1071, 1159, 7671, 7708 |
| `cardImageIcon` | 8 | 5 | 443–447, 2553–2562, 2625, 3640, 6349 |
| `sectionTitle` | 7 | 5 | 1798, 1871–1878, 4410, 5223–5231, 6190 |
| `semiTransparent` | 7 | 5 | 1700, 4123–4139, 6119, 6582–6603, 6639 |
| `emby-scroller-container` | 6 | 5 | 1798–1803, 1841, 2786, 7167, 7263 |
| `portraitCard` | 6 | 5 | 1141, 1225, 1983–1988, 2263, 2906 |
| `appfooter` | 5 | 5 | 330, 2849, 6749, 7197, 7671 |
| `skinHeader-withBackground` | 5 | 5 | 1700, 4123, 6119, 6553, 6603 |
| `detailButton` | 14 | 4 | 619–674, 3844–3914, 3979, 5429 |
| `itemName` | 11 | 4 | 731, 2370, 5683–5730, 5821–5838 |
| `backdropImage` | 10 | 4 | 2685–2713, 2740–2744, 7045, 7174–7182 |
| `upNextContainer` | 10 | 4 | 5312–5330, 5356–5382, 7105–7121, 7147 |
| `emby-scroller` | 9 | 4 | 1803, 1841–1847, 7412–7459, 7650–7666 |
| `sectionTitleTextButton` | 9 | 4 | 473, 5206–5214, 5241–5253, 5287–5295 |
| `skip-button` | 9 | 4 | 674, 3924, 5405–5439, 5466–5484 |
| `backgroundContainer` | 8 | 4 | 2153, 2677, 2718–2736, 2768 |
| `cardText-first` | 8 | 4 | 963, 3619–3645, 6330, 7981–8000 |
| `detailRibbon` | 8 | 4 | 1662–1686, 1898, 1983–1995, 7914 |
| `button-submit` | 7 | 4 | 3940–3946, 4034, 6250–6258, 7793–7808 |
| `visualCardBox` | 7 | 4 | 451, 875–888, 914–919, 1045 |
| `actionSheetMenuItem` | 6 | 4 | 674, 4630–4641, 4687, 7139 |
| `cardText-secondary` | 6 | 4 | 314, 963, 3645–3649, 7236–7244 |
| `skinHeader-blurred` | 6 | 4 | 6119, 6582–6589, 7311, 7671–7690 |
| `squareCard` | 6 | 4 | 898, 2553, 2589–2607, 6219–6223 |
| `cardText` | 5 | 4 | 963–973, 3645, 7485, 7981 |
| `itemsContainer` | 4 | 4 | 785, 1830, 1865, 5146 |
| `raised` | 4 | 4 | 674, 760, 3801, 3834 |
| `tsx` | 4 | 4 | 1141, 1718, 4517, 4594 |
| `x` | 4 | 4 | 2370, 4198, 5786, 7263 |
| `itemSelectionPanel` | 9 | 3 | 927–931, 3585, 3613–3656 |
| `pageTitle` | 8 | 3 | 1742–1785, 6614, 6724 |
| `sliderContainer` | 8 | 3 | 2973, 3001–3039, 3076–3083 |
| `emby-checkbox` | 7 | 3 | 3590, 3627–3631, 3680–3709 |
| `headerButton` | 7 | 3 | 594–674, 5429, 6717 |
| `homePage` | 7 | 3 | 4517, 4563–4590, 6853 |
| `playedIndicator` | 7 | 3 | 813–827, 3737, 7340–7364 |
| `detailSectionContent` | 6 | 3 | 3417, 4927–4937, 5020–5030 |
| `listItemBodyText` | 6 | 3 | 4651–4670, 4710, 7725 |
| `mediaInfoItem` | 6 | 3 | 1902–1945, 4719, 7263 |
| `actionSheetContent` | 5 | 3 | 4764–4768, 7105–7121, 7147 |
| `detailPagePrimaryContent` | 5 | 3 | 1675–1691, 2505, 7323 |
| `dialog` | 5 | 3 | 3469–3479, 7105–7121, 7147 |
| `dialog-fullscreen` | 5 | 3 | 3479, 7105–7121, 7147 |
| `emby-input` | 5 | 3 | 5580–5590, 5618–5636, 7808 |
| `emby-tab-button-active` | 5 | 3 | 1127, 4015, 6822–6836 |
| `guideProgramName` | 5 | 3 | 674, 5862–5873, 5916–5921 |
| `noHomeButtonHeader` | 5 | 3 | 1718, 6614, 6775–6786 |
| `overflowBackdropCard` | 5 | 3 | 1003–1009, 3623, 6325–6330 |
| `secondary` | 5 | 3 | 314, 4660–4670, 4710 |
| `album` | 4 | 3 | 2299, 2558–2562, 2598 |
| `cardPadder` | 4 | 3 | 447, 1045, 3636–3640 |
| `emby-scrollbuttons` | 4 | 3 | 1883–1888, 7506, 8082 |
| `folder` | 4 | 3 | 1983–1988, 3755, 3817 |
| `formDialogFooter` | 4 | 3 | 3537, 4041, 7742–7766 |
| `infoWrapper` | 4 | 3 | 2242–2247, 2505, 2533 |
| `listItemIcon` | 4 | 3 | 4071–4075, 4772, 4836 |
| `listItemImage` | 4 | 3 | 2883–2888, 4624, 7725 |
| `musicParentName` | 4 | 3 | 2059, 2611, 5803–5812 |
| `programGuideSection` | 4 | 3 | 2566–2581, 5030, 5057 |
| `toast` | 4 | 3 | 5305, 7105–7121, 7147 |
| `cardFooter` | 3 | 3 | 3656, 7214, 7253 |
| `check` | 3 | 3 | 3613, 3853, 4772 |
| `collectionItems` | 3 | 3 | 1830, 5030, 5066 |
| `defaultCardBackground` | 3 | 3 | 3776, 6345, 6444 |
| `endsAt` | 3 | 3 | 1923, 4719, 7263 |
| `formDialogFooterItem` | 3 | 3 | 3537, 3812, 3956 |
| `formDialogHeader` | 3 | 3 | 4041, 7671, 7742 |
| `iconOsd` | 3 | 3 | 6097, 7671, 7742 |
| `live_tv` | 3 | 3 | 2059, 2598, 4075 |
| `mediaInfoOfficialRating` | 3 | 3 | 1923, 4719, 7263 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4836, 5154 |
| `playerStats` | 3 | 3 | 6097, 7742, 7778 |
| `readOnlyContent` | 3 | 3 | 4083, 6208, 6869 |
| `sectionTitle-cards` | 3 | 3 | 1798, 5223, 5283 |
| `sectionTitleContainer` | 3 | 3 | 1830, 1888, 5066 |
| `itemExternalLinks` | 13 | 2 | 3188–3266, 3417 |
| `checkboxOutline` | 11 | 2 | 3590–3631, 3662–3709 |
| `mdl-slider` | 11 | 2 | 2969, 3024–3099 |
| `itemBackdrop` | 9 | 2 | 2025–2084, 2272 |
| `cardOverlayButton-br` | 8 | 2 | 1057, 1086–1152 |
| `detail-clamp-text` | 7 | 2 | 3353–3379, 3405–3409 |
| `divUsers` | 7 | 2 | 6219–6223, 7469–7496 |
| `multiSelectCheckboxOutline` | 7 | 2 | 3627–3631, 3661–3680 |
| `countIndicator` | 6 | 2 | 804–834, 7742–7766 |
| `detailPagePrimaryContainer` | 6 | 2 | 1649–1691, 2505 |
| `detailsGroupItem` | 6 | 2 | 4889, 4960–4997 |
| `headerLeft` | 6 | 2 | 1748–1785, 6974 |
| `selectionCommandsPanel` | 6 | 2 | 3547–3581, 7671 |
| `trackSelections` | 6 | 2 | 4858–4889, 5025–5030 |
| `withBackdrop` | 6 | 2 | 2677, 2718–2736 |
| `detailSection` | 5 | 2 | 4845–4854, 5010–5030 |
| `emby-textarea` | 5 | 2 | 5571–5590, 5618–5636 |
| `fullSyncIndicator` | 5 | 2 | 804–827, 7742–7766 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3148, 7382–7399 |
| `manualLoginForm` | 5 | 2 | 6190–6234, 6275 |
| `overview-expand` | 5 | 2 | 3385–3409, 4927 |
| `scrollX` | 5 | 2 | 1803, 1841–1861 |
| `videoIndicator` | 5 | 2 | 3744–3772, 7742 |
| `visualLoginForm` | 5 | 2 | 6190–6234, 6275 |
| `withSectionTabs` | 5 | 2 | 2727–2744, 6589 |
| `alphaPickerButton` | 4 | 2 | 674, 5081–5093 |
| `emby-select` | 4 | 2 | 5580–5601, 7808 |
| `mediaSourceIndicator` | 4 | 2 | 804–827, 7742 |
| `play_arrow` | 4 | 2 | 3781–3797, 3979 |
| `playlistIndexIndicatorImage` | 4 | 2 | 4651–4656, 6438–6444 |
| `programCell` | 4 | 2 | 5853, 5912–5921 |
| `alphaPicker-fixed-right` | 3 | 2 | 2768, 5093–5104 |
| `cardOverlayButton` | 3 | 2 | 1071, 1114–1119 |
| `cardOverlayButtonIcon` | 3 | 2 | 1057–1069, 1152 |
| `castCollapsible` | 3 | 2 | 866, 3631–3640 |
| `detailPageSecondaryContainer` | 3 | 2 | 1670–1695, 1820 |
| `emby-scrollbuttons-button` | 3 | 2 | 1892, 8089–8096 |
| `guestCastContent` | 3 | 2 | 866, 3631–3640 |
| `guide-channelHeaderCell` | 3 | 2 | 674, 5887–5903 |
| `guide-date-tab-button` | 3 | 2 | 674, 4015–4023 |
| `headerUserButton` | 3 | 2 | 594–607, 5158 |
| `noHeaderRight` | 3 | 2 | 1718, 6119–6123 |
| `overview` | 3 | 2 | 3405–3409, 4937 |
| `add` | 2 | 2 | 1803, 7263 |
| `backdropImageFadeIn` | 2 | 2 | 2833, 7782 |
| `book` | 2 | 2 | 2059, 2598 |
| `btnDeleteImage` | 2 | 2 | 3801, 4029 |
| `cardContent` | 2 | 2 | 866, 898 |
| `cardOverlayButton-hover` | 2 | 2 | 958, 1086 |
| `chevron_right` | 2 | 2 | 5253, 5295 |
| `classList` | 2 | 2 | 1803, 7263 |
| `collapseContent` | 2 | 2 | 3542, 4039 |
| `collectionItemsContainer` | 2 | 2 | 1830, 5070 |
| `content-primary` | 2 | 2 | 5140, 5189 |
| `editorsChoiceContainer` | 2 | 2 | 6930, 8007 |
| `editorsChoiceItemBanner` | 2 | 2 | 6930, 7690 |
| `editorsChoiceItemOverview` | 2 | 2 | 8007, 8100 |
| `f5f5f5` | 2 | 2 | 5405, 5444 |
| `fieldDescription` | 2 | 2 | 314, 7808 |
| `formDialogFooter-clear` | 2 | 2 | 3537, 4041 |
| `guide-programNameCaret` | 2 | 2 | 314, 5869 |
| `headroom` | 2 | 2 | 6577, 6614 |
| `indicator` | 2 | 2 | 834, 3732 |
| `mc-row` | 2 | 2 | 462, 7582 |
| `navMenuOption-selected` | 2 | 2 | 4841, 7393 |
| `nowPlayingInfoContainer` | 2 | 2 | 3179, 6375 |
| `org` | 2 | 2 | 3215, 3245 |
| `page` | 2 | 2 | 2768, 7167 |
| `paperList` | 2 | 2 | 875, 4052 |
| `playlist` | 2 | 2 | 4646, 6353 |
| `programSecondaryTitle` | 2 | 2 | 314, 5921 |
| `queue` | 2 | 2 | 2059, 2598 |
| `reactRoot` | 2 | 2 | 4517, 6980 |
| `recordingFields` | 2 | 2 | 4881, 5025 |
| `runtime` | 2 | 2 | 6287, 6315 |
| `sectionTitleContainer-cards` | 2 | 2 | 5218, 5283 |
| `sidebarHeader` | 2 | 2 | 4179, 7399 |
| `splide` | 2 | 2 | 6930, 8056 |
| `tagline` | 2 | 2 | 2668, 4937 |
| `upNextDialog-title` | 2 | 2 | 5335, 5369 |
| `vertical-list` | 2 | 2 | 1865, 7909 |
| `vertical-wrap` | 2 | 2 | 800, 1830 |
| `videoOsdBottom` | 2 | 2 | 3171, 6544 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3171, 6544 |
| `userPreferencesPage` | 12 | 1 | 7793–7889 |
| `checkboxContainer` | 7 | 1 | 3619–3656 |
| `itemDetailsGroup` | 7 | 1 | 4944–5030 |
| `itemProgressBar` | 6 | 1 | 2883–2917 |
| `streaming-lookup-container` | 6 | 1 | 3273–3318 |
| `trackSelectionFieldContainer` | 6 | 1 | 4900–4923 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8056–8096 |
| `emby-select-withcolor` | 5 | 1 | 5580–5644 |
| `innerCardFooter` | 5 | 1 | 3432–3461 |
| `chapterCardImageContainer` | 4 | 1 | 3432–3461 |
| `endTimeText` | 4 | 1 | 6287–6315 |
| `overview-controls` | 4 | 1 | 3405–3417 |
| `startTimeText` | 4 | 1 | 6287–6309 |
| `backgroundProgress` | 3 | 1 | 2894–2906 |
| `button-flat` | 3 | 1 | 3152–3162 |
| `cardIndicators` | 3 | 1 | 3717–3727 |
| `cardOverlayFab-primary` | 3 | 1 | 1049–1071 |
| `com` | 3 | 1 | 3221–3239 |
| `content` | 3 | 1 | 4966–4997 |
| `fab` | 3 | 1 | 3821–3834 |
| `listChildrenCollapsible` | 3 | 1 | 5015–5030 |
| `mainDetailButtons` | 3 | 1 | 3979–3992 |
| `mdl-slider-background-flex` | 3 | 1 | 2993–3006 |
| `mediaInfoCriticRating` | 3 | 1 | 1964–1973 |
| `nextUpSection` | 3 | 1 | 5010–5030 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6339–6349 |
| `playbackProgress` | 3 | 1 | 2894–2906 |
| `serverInfo` | 3 | 1 | 4056–4065 |
| `transcodingProgress` | 3 | 1 | 2894–2906 |
