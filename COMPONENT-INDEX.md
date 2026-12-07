# Index des composants — ElegantFin Cinema Edition v1.5.16

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.16.css` — 8356 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 38 | 16 | 451–481, 512–549, 787, 900, 1576–1596, 2205–2238, 2265–2269, 2546–2564, 2600, 7091, 7127–7137, 7285, 7381–7400, 7478–7500, 7530–7537, 7707 |
| `cardScalable` | 30 | 15 | 451, 481, 537–549, 850–890, 916–960, 2564, 3658, 3778, 3855, 6134, 7105–7137, 7213, 7381, 7521–7537, 8146 |
| `cardImageContainer` | 21 | 13 | 462, 532, 868, 896–925, 960, 1018–1042, 6288–6292, 6372, 7097, 7213, 7255, 7381–7400, 7521 |
| `material-icons` | 17 | 13 | 393–412, 1796, 1894, 1947, 3615, 3783, 3855–3861, 3981, 4145, 4712, 5276, 5310–5318, 5944 |
| `itemDetailPage` | 23 | 12 | 1639, 1720, 1805, 1832, 2061–2101, 2136–2151, 2187–2191, 2301, 2613, 4847, 5148, 7960–8017 |
| `skinHeader` | 21 | 12 | 296, 1720, 4125–4141, 4519, 4565–4592, 6142–6146, 6581, 6637–6645, 6715–6747, 7197, 7352, 8077 |
| `js` | 13 | 12 | 330, 360, 1706–1720, 1805, 2372, 2975, 3419, 3757, 5944, 6953, 7304, 7547 |
| `emby-button` | 14 | 11 | 659–676, 703–721, 3253, 3387–3394, 3803, 3836, 3948, 4006, 4738, 5452, 5505 |
| `nameContainer` | 30 | 9 | 733, 2308–2331, 2372, 2401, 2436–2483, 2520, 2551–2555, 5700–5753, 7960–8017 |
| `parentName` | 26 | 8 | 733, 2313–2331, 2372, 2401, 2436–2483, 5706–5753, 5826, 7960–8017 |
| `detailLogo` | 20 | 8 | 733, 2090–2101, 2136–2151, 2178–2191, 2301–2331, 2401, 2436–2483, 2551 |
| `subtitle` | 19 | 8 | 2061–2071, 2187–2191, 2313, 2372, 2492–2502, 2613, 5761–5794, 7960–8017 |
| `detailPageWrapperContainer` | 17 | 8 | 733, 1607–1617, 2101, 2274, 2308–2331, 2401, 2436–2483, 2551 |
| `cardBox` | 13 | 8 | 451–481, 512–538, 787, 938–942, 1047, 7091, 7381, 7772 |
| `backdropCard` | 12 | 8 | 1005–1011, 1143, 2061–2071, 2217, 2301, 2555–2564, 2591, 2908 |
| `card-hoverable` | 22 | 7 | 549, 916–1011, 6292, 7115, 7255–7294, 7381, 7772 |
| `listItem` | 19 | 7 | 314, 676, 2568, 4632–4658, 4689–4729, 4774, 7749–7766 |
| `loginPage` | 19 | 7 | 3942–3948, 6146–6180, 6218–6237, 6273–6292, 7144, 7193, 7510–7537 |
| `emby-tab-button` | 12 | 7 | 676, 743–752, 1129, 3917, 6798–6809, 6837–6854, 8089 |
| `navMenuOption` | 12 | 7 | 676, 772–782, 4194, 4699, 4729, 4828–4833, 7423–7434 |
| `paper-icon-button-light` | 12 | 7 | 621–676, 1720, 1796, 1894, 3555–3575, 5452, 5589 |
| `nowPlayingBar` | 7 | 7 | 330, 3177, 6424, 7160, 7249, 7338, 7712 |
| `sectionTabs` | 12 | 6 | 1129, 1863, 3917, 4592, 6617–6622, 6815–6859 |
| `verticalSection` | 11 | 6 | 1800, 2800–2805, 5148, 7206, 7304, 7547 |
| `button-link` | 10 | 6 | 676, 703–721, 3128–3137, 3197–3207, 3253, 7923 |
| `headerTop` | 9 | 6 | 2191, 4519, 4565, 6587–6612, 6707–6724, 6758–6762 |
| `person` | 8 | 6 | 2061–2086, 2301, 2555, 2600–2609, 4077, 7955 |
| `mainDrawer` | 7 | 6 | 3142, 4159, 4565, 7144–7160, 7410, 7449 |
| `sectionTitle` | 7 | 6 | 1800, 1873–1880, 4412, 5225, 5254, 6213 |
| `scss` | 6 | 6 | 296, 815, 1073, 3664, 4200, 7304 |
| `detailImageContainer` | 20 | 5 | 2061–2086, 2205–2269, 2301, 2542–2564, 2591–2609 |
| `btnPlay` | 18 | 5 | 558–582, 621–676, 3865–3916, 3958–3981, 5452 |
| `osdHeader` | 16 | 5 | 1769–1787, 6576–6645, 6715–6747, 7197, 7712 |
| `cardOverlayContainer` | 12 | 5 | 979–1011, 1051–1073, 1161, 7712, 7749 |
| `cardImageIcon` | 8 | 5 | 443–447, 2555–2564, 2627, 3642, 6372 |
| `semiTransparent` | 7 | 5 | 1702, 4125–4141, 6142, 6605–6626, 6662 |
| `emby-scroller-container` | 6 | 5 | 1800–1805, 1843, 2788, 7206, 7304 |
| `portraitCard` | 6 | 5 | 1143, 1227, 1985–1990, 2265, 2908 |
| `appfooter` | 5 | 5 | 330, 2851, 6772, 7238, 7712 |
| `raised` | 5 | 5 | 676, 762, 3803, 3836, 8319 |
| `skinHeader-withBackground` | 5 | 5 | 1702, 4125, 6142, 6576, 6626 |
| `detailButton` | 14 | 4 | 621–676, 3846–3916, 3981, 5452 |
| `itemName` | 11 | 4 | 733, 2372, 5706–5753, 5844–5861 |
| `backdropImage` | 10 | 4 | 2687–2715, 2742–2746, 7084, 7213–7221 |
| `upNextContainer` | 10 | 4 | 5335–5353, 5379–5405, 7144–7160, 7186 |
| `emby-scroller` | 9 | 4 | 1805, 1843–1849, 7453–7500, 7691–7707 |
| `sectionTitleTextButton` | 9 | 4 | 473, 5208–5216, 5264–5276, 5310–5318 |
| `skip-button` | 9 | 4 | 676, 3926, 5428–5462, 5489–5507 |
| `backgroundContainer` | 8 | 4 | 2155, 2679, 2720–2738, 2770 |
| `cardText-first` | 8 | 4 | 965, 3621–3647, 6353, 8022–8041 |
| `detailRibbon` | 8 | 4 | 1664–1688, 1900, 1985–1997, 7955 |
| `button-submit` | 7 | 4 | 3942–3948, 4036, 6273–6281, 7834–7849 |
| `visualCardBox` | 7 | 4 | 451, 877–890, 916–921, 1047 |
| `actionSheetMenuItem` | 6 | 4 | 676, 4632–4643, 4689, 7178 |
| `cardText-secondary` | 6 | 4 | 314, 965, 3647–3651, 7277–7285 |
| `skinHeader-blurred` | 6 | 4 | 6142, 6605–6612, 7352, 7712–7731 |
| `squareCard` | 6 | 4 | 900, 2555, 2591–2609, 6242–6246 |
| `cardText` | 5 | 4 | 965–975, 3647, 7526, 8022 |
| `itemsContainer` | 4 | 4 | 787, 1832, 1867, 5148 |
| `tsx` | 4 | 4 | 1143, 1720, 4519, 4596 |
| `x` | 4 | 4 | 2372, 4200, 5809, 7304 |
| `itemSelectionPanel` | 9 | 3 | 929–933, 3587, 3615–3658 |
| `pageTitle` | 8 | 3 | 1744–1787, 6637, 6747 |
| `sliderContainer` | 8 | 3 | 2975, 3003–3041, 3078–3085 |
| `emby-checkbox` | 7 | 3 | 3592, 3629–3633, 3682–3711 |
| `headerButton` | 7 | 3 | 596–676, 5452, 6740 |
| `homePage` | 7 | 3 | 4519, 4565–4592, 6876 |
| `playedIndicator` | 7 | 3 | 815–829, 3739, 7381–7405 |
| `detailSectionContent` | 6 | 3 | 3419, 4929–4939, 5022–5032 |
| `editorsChoiceHeroMode` | 6 | 3 | 6952–6953, 8146–8165, 8194 |
| `listItemBodyText` | 6 | 3 | 4653–4672, 4712, 7766 |
| `mediaInfoItem` | 6 | 3 | 1904–1947, 4721, 7304 |
| `actionSheetContent` | 5 | 3 | 4766–4770, 7144–7160, 7186 |
| `detailPagePrimaryContent` | 5 | 3 | 1677–1693, 2507, 7364 |
| `dialog` | 5 | 3 | 3471–3481, 7144–7160, 7186 |
| `dialog-fullscreen` | 5 | 3 | 3481, 7144–7160, 7186 |
| `emby-input` | 5 | 3 | 5603–5613, 5641–5659, 7849 |
| `emby-tab-button-active` | 5 | 3 | 1129, 4017, 6845–6859 |
| `guideProgramName` | 5 | 3 | 676, 5885–5896, 5939–5944 |
| `noHomeButtonHeader` | 5 | 3 | 1720, 6637, 6798–6809 |
| `overflowBackdropCard` | 5 | 3 | 1005–1011, 3625, 6348–6353 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4653–4658, 6461–6467, 7070 |
| `secondary` | 5 | 3 | 314, 4662–4672, 4712 |
| `album` | 4 | 3 | 2301, 2560–2564, 2600 |
| `cardPadder` | 4 | 3 | 447, 1047, 3638–3642 |
| `emby-scrollbuttons` | 4 | 3 | 1885–1890, 7547, 8123 |
| `folder` | 4 | 3 | 1985–1990, 3757, 3819 |
| `formDialogFooter` | 4 | 3 | 3539, 4043, 7783–7807 |
| `infoWrapper` | 4 | 3 | 2244–2249, 2507, 2535 |
| `listItemIcon` | 4 | 3 | 4073–4077, 4774, 4838 |
| `listItemImage` | 4 | 3 | 2885–2890, 4626, 7766 |
| `musicParentName` | 4 | 3 | 2061, 2613, 5826–5835 |
| `programGuideSection` | 4 | 3 | 2568–2583, 5032, 5059 |
| `toast` | 4 | 3 | 5328, 7144–7160, 7186 |
| `cardFooter` | 3 | 3 | 3658, 7255, 7294 |
| `check` | 3 | 3 | 3615, 3855, 4774 |
| `collectionItems` | 3 | 3 | 1832, 5032, 5068 |
| `defaultCardBackground` | 3 | 3 | 3778, 6368, 6467 |
| `endsAt` | 3 | 3 | 1925, 4721, 7304 |
| `formDialogFooterItem` | 3 | 3 | 3539, 3814, 3958 |
| `formDialogHeader` | 3 | 3 | 4043, 7712, 7783 |
| `iconOsd` | 3 | 3 | 6120, 7712, 7783 |
| `live_tv` | 3 | 3 | 2061, 2600, 4077 |
| `mediaInfoOfficialRating` | 3 | 3 | 1925, 4721, 7304 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4838, 5156 |
| `playerStats` | 3 | 3 | 6120, 7783, 7819 |
| `readOnlyContent` | 3 | 3 | 4085, 6231, 6892 |
| `sectionTitle-cards` | 3 | 3 | 1800, 5225, 5306 |
| `sectionTitleContainer` | 3 | 3 | 1832, 1890, 5068 |
| `splide` | 3 | 3 | 6953, 8097, 8146 |
| `itemExternalLinks` | 13 | 2 | 3190–3268, 3419 |
| `checkboxOutline` | 11 | 2 | 3592–3633, 3664–3711 |
| `mdl-slider` | 11 | 2 | 2971, 3026–3101 |
| `itemBackdrop` | 9 | 2 | 2027–2086, 2274 |
| `cardOverlayButton-br` | 8 | 2 | 1059, 1088–1154 |
| `detail-clamp-text` | 7 | 2 | 3355–3381, 3407–3411 |
| `divUsers` | 7 | 2 | 6242–6246, 7510–7537 |
| `multiSelectCheckboxOutline` | 7 | 2 | 3629–3633, 3663–3682 |
| `countIndicator` | 6 | 2 | 806–836, 7783–7807 |
| `detailPagePrimaryContainer` | 6 | 2 | 1651–1693, 2507 |
| `detailsGroupItem` | 6 | 2 | 4891, 4962–4999 |
| `headerLeft` | 6 | 2 | 1750–1787, 6997 |
| `selectionCommandsPanel` | 6 | 2 | 3549–3583, 7712 |
| `trackSelections` | 6 | 2 | 4860–4891, 5027–5032 |
| `withBackdrop` | 6 | 2 | 2679, 2720–2738 |
| `detailSection` | 5 | 2 | 4847–4856, 5012–5032 |
| `emby-textarea` | 5 | 2 | 5594–5613, 5641–5659 |
| `fullSyncIndicator` | 5 | 2 | 806–829, 7783–7807 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3150, 7423–7440 |
| `manualLoginForm` | 5 | 2 | 6213–6257, 6298 |
| `overview-expand` | 5 | 2 | 3387–3411, 4929 |
| `scrollX` | 5 | 2 | 1805, 1843–1863 |
| `videoIndicator` | 5 | 2 | 3746–3774, 7783 |
| `visualLoginForm` | 5 | 2 | 6213–6257, 6298 |
| `withSectionTabs` | 5 | 2 | 2729–2746, 6612 |
| `alphaPickerButton` | 4 | 2 | 676, 5083–5095 |
| `editorsChoiceHeight-500` | 4 | 2 | 8146–8165, 8194 |
| `emby-select` | 4 | 2 | 5603–5624, 7849 |
| `mediaSourceIndicator` | 4 | 2 | 806–829, 7783 |
| `play_arrow` | 4 | 2 | 3783–3799, 3981 |
| `programCell` | 4 | 2 | 5876, 5935–5944 |
| `alphaPicker-fixed-right` | 3 | 2 | 2770, 5095–5106 |
| `cardOverlayButton` | 3 | 2 | 1073, 1116–1121 |
| `cardOverlayButtonIcon` | 3 | 2 | 1059–1071, 1154 |
| `castCollapsible` | 3 | 2 | 868, 3633–3642 |
| `detailPageSecondaryContainer` | 3 | 2 | 1672–1697, 1822 |
| `emby-scrollbuttons-button` | 3 | 2 | 1894, 8130–8137 |
| `guestCastContent` | 3 | 2 | 868, 3633–3642 |
| `guide-channelHeaderCell` | 3 | 2 | 676, 5910–5926 |
| `guide-date-tab-button` | 3 | 2 | 676, 4017–4025 |
| `headerUserButton` | 3 | 2 | 596–609, 5160 |
| `noHeaderRight` | 3 | 2 | 1720, 6142–6146 |
| `overview` | 3 | 2 | 3407–3411, 4939 |
| `sectionTitleContainer-cards` | 3 | 2 | 5220–5233, 5306 |
| `add` | 2 | 2 | 1805, 7304 |
| `backdropImageFadeIn` | 2 | 2 | 2835, 7823 |
| `book` | 2 | 2 | 2061, 2600 |
| `btnDeleteImage` | 2 | 2 | 3803, 4031 |
| `cardContent` | 2 | 2 | 868, 900 |
| `cardOverlayButton-hover` | 2 | 2 | 960, 1088 |
| `chevron_right` | 2 | 2 | 5276, 5318 |
| `classList` | 2 | 2 | 1805, 7304 |
| `collapseContent` | 2 | 2 | 3544, 4041 |
| `collectionItemsContainer` | 2 | 2 | 1832, 5072 |
| `content-primary` | 2 | 2 | 5142, 5191 |
| `editorsChoiceContainer` | 2 | 2 | 6953, 8048 |
| `editorsChoiceItemBanner` | 2 | 2 | 6953, 7731 |
| `editorsChoiceItemLogo` | 2 | 2 | 8066, 8165 |
| `editorsChoiceItemOverview` | 2 | 2 | 8048, 8141 |
| `f5f5f5` | 2 | 2 | 5428, 5467 |
| `fieldDescription` | 2 | 2 | 314, 7849 |
| `formDialogFooter-clear` | 2 | 2 | 3539, 4043 |
| `guide-programNameCaret` | 2 | 2 | 314, 5892 |
| `headroom` | 2 | 2 | 6600, 6637 |
| `indicator` | 2 | 2 | 836, 3734 |
| `mc-row` | 2 | 2 | 462, 7623 |
| `navMenuOption-selected` | 2 | 2 | 4843, 7434 |
| `nowPlayingInfoContainer` | 2 | 2 | 3181, 6398 |
| `org` | 2 | 2 | 3217, 3247 |
| `page` | 2 | 2 | 2770, 7206 |
| `paperList` | 2 | 2 | 877, 4054 |
| `playlist` | 2 | 2 | 4648, 6376 |
| `programSecondaryTitle` | 2 | 2 | 314, 5944 |
| `queue` | 2 | 2 | 2061, 2600 |
| `reactRoot` | 2 | 2 | 4519, 7003 |
| `recordingFields` | 2 | 2 | 4883, 5027 |
| `runtime` | 2 | 2 | 6310, 6338 |
| `sidebarHeader` | 2 | 2 | 4181, 7440 |
| `tagline` | 2 | 2 | 2670, 4939 |
| `upNextDialog-title` | 2 | 2 | 5358, 5392 |
| `vertical-list` | 2 | 2 | 1867, 7950 |
| `vertical-wrap` | 2 | 2 | 802, 1832 |
| `videoOsdBottom` | 2 | 2 | 3173, 6567 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3173, 6567 |
| `userPreferencesPage` | 12 | 1 | 7834–7930 |
| `xfusionEpisodes` | 10 | 1 | 8294–8347 |
| `checkboxContainer` | 7 | 1 | 3621–3658 |
| `itemDetailsGroup` | 7 | 1 | 4946–5032 |
| `itemProgressBar` | 6 | 1 | 2885–2919 |
| `streaming-lookup-container` | 6 | 1 | 3275–3320 |
| `trackSelectionFieldContainer` | 6 | 1 | 4902–4925 |
| `xfSeason` | 6 | 1 | 8294–8319 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8097–8137 |
| `emby-select-withcolor` | 5 | 1 | 5603–5667 |
| `innerCardFooter` | 5 | 1 | 3434–3463 |
| `chapterCardImageContainer` | 4 | 1 | 3434–3463 |
| `endTimeText` | 4 | 1 | 6310–6338 |
| `overview-controls` | 4 | 1 | 3407–3419 |
| `startTimeText` | 4 | 1 | 6310–6332 |
| `xfEp` | 4 | 1 | 8328–8347 |
| `backgroundProgress` | 3 | 1 | 2896–2908 |
| `button-flat` | 3 | 1 | 3154–3164 |
| `cardIndicators` | 3 | 1 | 3719–3729 |
| `cardOverlayFab-primary` | 3 | 1 | 1051–1073 |
| `com` | 3 | 1 | 3223–3241 |
| `content` | 3 | 1 | 4968–4999 |
| `fab` | 3 | 1 | 3823–3836 |
| `listChildrenCollapsible` | 3 | 1 | 5017–5032 |
| `mainDetailButtons` | 3 | 1 | 3981–3994 |
| `mdl-slider-background-flex` | 3 | 1 | 2995–3008 |
| `mediaInfoCriticRating` | 3 | 1 | 1966–1975 |
| `nextUpSection` | 3 | 1 | 5012–5032 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6362–6372 |
| `playbackProgress` | 3 | 1 | 2896–2908 |
| `serverInfo` | 3 | 1 | 4058–4067 |
| `transcodingProgress` | 3 | 1 | 2896–2908 |
