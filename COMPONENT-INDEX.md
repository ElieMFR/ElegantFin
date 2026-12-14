# Index des composants — ElegantFin Cinema Edition v1.5.18

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.18.css` — 8391 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 451–481, 512–549, 796, 909, 1585–1605, 2214–2247, 2274–2278, 2555–2573, 2609, 7112, 7148–7158, 7306, 7402–7421, 7499–7525, 7564–7571, 7741 |
| `cardScalable` | 31 | 15 | 451, 481, 537–549, 859–899, 925–969, 2573, 3667, 3793, 3870, 6138, 7126–7158, 7234, 7402, 7533–7571, 8180 |
| `cardImageContainer` | 21 | 13 | 462, 532, 877, 905–934, 969, 1027–1051, 6292–6296, 6376, 7118, 7234, 7276, 7402–7421, 7555 |
| `material-icons` | 17 | 13 | 393–412, 1805, 1903, 1956, 3624, 3798, 3870–3876, 3989, 4153, 4720, 5280, 5314–5322, 5948 |
| `itemDetailPage` | 23 | 12 | 1648, 1729, 1814, 1841, 2070–2110, 2145–2160, 2196–2200, 2310, 2622, 4854, 5151, 7994–8051 |
| `js` | 13 | 12 | 330, 360, 1715–1729, 1814, 2381, 2984, 3428, 3772, 5948, 6978, 7325, 7581 |
| `skinHeader` | 20 | 11 | 296, 1729, 4133–4149, 4527, 4573–4600, 6146–6150, 6632–6640, 6710–6742, 7218, 7373, 8111 |
| `emby-button` | 14 | 11 | 659–676, 703–721, 3262, 3396–3403, 3818, 3851, 3956, 4014, 4746, 5456, 5509 |
| `nameContainer` | 30 | 9 | 733, 2317–2340, 2381, 2410, 2445–2492, 2529, 2560–2564, 5704–5757, 7994–8051 |
| `parentName` | 26 | 8 | 733, 2322–2340, 2381, 2410, 2445–2492, 5710–5757, 5830, 7994–8051 |
| `detailLogo` | 20 | 8 | 733, 2099–2110, 2145–2160, 2187–2200, 2310–2340, 2410, 2445–2492, 2560 |
| `subtitle` | 19 | 8 | 2070–2080, 2196–2200, 2322, 2381, 2501–2511, 2622, 5765–5798, 7994–8051 |
| `detailPageWrapperContainer` | 17 | 8 | 733, 1616–1626, 2110, 2283, 2317–2340, 2410, 2445–2492, 2560 |
| `cardBox` | 13 | 8 | 451–481, 512–538, 796, 947–951, 1056, 7112, 7402, 7806 |
| `backdropCard` | 12 | 8 | 1014–1020, 1152, 2070–2080, 2226, 2310, 2564–2573, 2600, 2917 |
| `card-hoverable` | 22 | 7 | 549, 925–1020, 6296, 7136, 7276–7315, 7402, 7806 |
| `listItem` | 19 | 7 | 314, 676, 2577, 4640–4666, 4697–4737, 4782, 7783–7800 |
| `loginPage` | 19 | 7 | 3950–3956, 6150–6184, 6222–6241, 6277–6296, 7165, 7214, 7544–7571 |
| `navMenuOption` | 12 | 7 | 676, 781–791, 4202, 4707, 4737, 4836–4841, 7444–7455 |
| `paper-icon-button-light` | 12 | 7 | 621–676, 1729, 1805, 1903, 3564–3584, 5456, 5593 |
| `nowPlayingBar` | 7 | 7 | 330, 3186, 6428, 7181, 7270, 7359, 7746 |
| `emby-tab-button` | 11 | 6 | 676, 743–752, 1138, 6793–6804, 6862–6879, 8123 |
| `sectionTabs` | 11 | 6 | 1138, 1872, 4600, 6612–6617, 6810–6811, 6862–6884 |
| `verticalSection` | 11 | 6 | 1809, 2809–2814, 5151, 7227, 7325, 7581 |
| `button-link` | 10 | 6 | 676, 703–721, 3137–3146, 3206–3216, 3262, 7957 |
| `headerTop` | 8 | 6 | 2200, 4527, 4573, 6607, 6702–6719, 6753–6757 |
| `person` | 8 | 6 | 2070–2095, 2310, 2564, 2609–2618, 4085, 7989 |
| `mainDrawer` | 7 | 6 | 3151, 4167, 4573, 7165–7181, 7431, 7470 |
| `sectionTitle` | 7 | 6 | 1809, 1882–1889, 4420, 5228, 5258, 6217 |
| `scss` | 6 | 6 | 296, 824, 1082, 3673, 4208, 7325 |
| `detailImageContainer` | 20 | 5 | 2070–2095, 2214–2278, 2310, 2551–2573, 2600–2618 |
| `btnPlay` | 18 | 5 | 558–582, 621–676, 3880–3929, 3966–3989, 5456 |
| `osdHeader` | 14 | 5 | 1778–1796, 6584–6640, 6710–6742, 7218, 7746 |
| `cardOverlayContainer` | 12 | 5 | 988–1020, 1060–1082, 1170, 7746, 7783 |
| `cardImageIcon` | 8 | 5 | 443–447, 2564–2573, 2636, 3651, 6376 |
| `semiTransparent` | 7 | 5 | 1711, 4133–4149, 6146, 6600–6621, 6657 |
| `emby-scroller-container` | 6 | 5 | 1809–1814, 1852, 2797, 7227, 7325 |
| `portraitCard` | 6 | 5 | 1152, 1236, 1994–1999, 2274, 2917 |
| `raised` | 6 | 5 | 676, 762–773, 3818, 3851, 8353 |
| `appfooter` | 5 | 5 | 330, 2860, 6767, 7259, 7746 |
| `skinHeader-withBackground` | 5 | 5 | 1711, 4133, 6146, 6584, 6621 |
| `detailButton` | 14 | 4 | 621–676, 3861–3929, 3989, 5456 |
| `itemName` | 11 | 4 | 733, 2381, 5710–5757, 5848–5865 |
| `backdropImage` | 10 | 4 | 2696–2724, 2751–2755, 7105, 7234–7242 |
| `emby-scroller` | 10 | 4 | 1814, 1852–1858, 7474–7525, 7725–7741 |
| `upNextContainer` | 10 | 4 | 5339–5357, 5383–5409, 7165–7181, 7207 |
| `sectionTitleTextButton` | 9 | 4 | 473, 5211–5219, 5268–5280, 5314–5322 |
| `skip-button` | 9 | 4 | 676, 3930, 5432–5466, 5493–5511 |
| `backgroundContainer` | 8 | 4 | 2164, 2688, 2729–2747, 2779 |
| `cardText-first` | 8 | 4 | 974, 3630–3656, 6357, 8056–8075 |
| `detailRibbon` | 8 | 4 | 1673–1697, 1909, 1994–2006, 7989 |
| `button-submit` | 7 | 4 | 3950–3956, 4044, 6277–6285, 7868–7883 |
| `visualCardBox` | 7 | 4 | 451, 886–899, 925–930, 1056 |
| `actionSheetMenuItem` | 6 | 4 | 676, 4640–4651, 4697, 7199 |
| `cardText-secondary` | 6 | 4 | 314, 974, 3656–3660, 7298–7306 |
| `skinHeader-blurred` | 6 | 4 | 6146, 6600–6607, 7373, 7746–7765 |
| `squareCard` | 6 | 4 | 909, 2564, 2600–2618, 6246–6250 |
| `cardText` | 5 | 4 | 974–984, 3656, 7560, 8056 |
| `itemsContainer` | 4 | 4 | 796, 1841, 1876, 5151 |
| `tsx` | 4 | 4 | 1152, 1729, 4527, 4604 |
| `x` | 4 | 4 | 2381, 4208, 5813, 7325 |
| `itemSelectionPanel` | 9 | 3 | 938–942, 3596, 3624–3667 |
| `emby-checkbox` | 8 | 3 | 3601, 3638–3642, 3691–3726 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3638–3642, 3672–3691, 3721 |
| `pageTitle` | 8 | 3 | 1753–1796, 6632, 6742 |
| `sliderContainer` | 8 | 3 | 2984, 3012–3050, 3087–3094 |
| `headerButton` | 7 | 3 | 596–676, 5456, 6735 |
| `homePage` | 7 | 3 | 4527, 4573–4600, 6901 |
| `playedIndicator` | 7 | 3 | 824–838, 3754, 7402–7426 |
| `detailSectionContent` | 6 | 3 | 3428, 4936–4946, 5025–5035 |
| `editorsChoiceHeroMode` | 6 | 3 | 6977–6978, 8180–8199, 8228 |
| `listItemBodyText` | 6 | 3 | 4661–4680, 4720, 7800 |
| `mediaInfoItem` | 6 | 3 | 1913–1956, 4729, 7325 |
| `actionSheetContent` | 5 | 3 | 4774–4778, 7165–7181, 7207 |
| `detailPagePrimaryContent` | 5 | 3 | 1686–1702, 2516, 7385 |
| `dialog` | 5 | 3 | 3480–3490, 7165–7181, 7207 |
| `dialog-fullscreen` | 5 | 3 | 3490, 7165–7181, 7207 |
| `emby-input` | 5 | 3 | 5607–5617, 5645–5663, 7883 |
| `emby-tab-button-active` | 5 | 3 | 1138, 4025, 6870–6884 |
| `guideProgramName` | 5 | 3 | 676, 5889–5900, 5943–5948 |
| `noHomeButtonHeader` | 5 | 3 | 1729, 6632, 6793–6804 |
| `overflowBackdropCard` | 5 | 3 | 1014–1020, 3634, 6352–6357 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4661–4666, 6465–6471, 7091 |
| `secondary` | 5 | 3 | 314, 4670–4680, 4720 |
| `album` | 4 | 3 | 2310, 2569–2573, 2609 |
| `cardPadder` | 4 | 3 | 447, 1056, 3647–3651 |
| `emby-scrollbuttons` | 4 | 3 | 1894–1899, 7581, 8157 |
| `folder` | 4 | 3 | 1994–1999, 3772, 3834 |
| `formDialogFooter` | 4 | 3 | 3548, 4051, 7817–7841 |
| `infoWrapper` | 4 | 3 | 2253–2258, 2516, 2544 |
| `listItemIcon` | 4 | 3 | 4081–4085, 4782, 4845 |
| `listItemImage` | 4 | 3 | 2894–2899, 4634, 7800 |
| `musicParentName` | 4 | 3 | 2070, 2622, 5830–5839 |
| `programGuideSection` | 4 | 3 | 2577–2592, 5035, 5062 |
| `toast` | 4 | 3 | 5332, 7165–7181, 7207 |
| `cardFooter` | 3 | 3 | 3667, 7276, 7315 |
| `check` | 3 | 3 | 3624, 3870, 4782 |
| `collectionItems` | 3 | 3 | 1841, 5035, 5071 |
| `defaultCardBackground` | 3 | 3 | 3793, 6372, 6471 |
| `endsAt` | 3 | 3 | 1934, 4729, 7325 |
| `formDialogFooterItem` | 3 | 3 | 3548, 3829, 3966 |
| `formDialogHeader` | 3 | 3 | 4051, 7746, 7817 |
| `iconOsd` | 3 | 3 | 6124, 7746, 7817 |
| `live_tv` | 3 | 3 | 2070, 2609, 4085 |
| `mediaInfoOfficialRating` | 3 | 3 | 1934, 4729, 7325 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4845, 5159 |
| `playerStats` | 3 | 3 | 6124, 7817, 7853 |
| `readOnlyContent` | 3 | 3 | 4093, 6235, 6917 |
| `sectionTitle-cards` | 3 | 3 | 1809, 5228, 5310 |
| `sectionTitleContainer` | 3 | 3 | 1841, 1899, 5071 |
| `splide` | 3 | 3 | 6978, 8131, 8180 |
| `itemExternalLinks` | 13 | 2 | 3199–3277, 3428 |
| `checkboxOutline` | 12 | 2 | 3601–3642, 3673–3726 |
| `mdl-slider` | 11 | 2 | 2980, 3035–3110 |
| `itemBackdrop` | 9 | 2 | 2036–2095, 2283 |
| `cardOverlayButton-br` | 8 | 2 | 1068, 1097–1163 |
| `detail-clamp-text` | 7 | 2 | 3364–3390, 3416–3420 |
| `divUsers` | 7 | 2 | 6246–6250, 7544–7571 |
| `countIndicator` | 6 | 2 | 815–845, 7817–7841 |
| `detailPagePrimaryContainer` | 6 | 2 | 1660–1702, 2516 |
| `detailsGroupItem` | 6 | 2 | 4898, 4969–5006 |
| `headerLeft` | 6 | 2 | 1759–1796, 7022 |
| `itemDetailsGroup` | 6 | 2 | 4953–4990, 5030–5035 |
| `selectionCommandsPanel` | 6 | 2 | 3558–3592, 7746 |
| `trackSelections` | 6 | 2 | 4867–4898, 5030–5035 |
| `withBackdrop` | 6 | 2 | 2688, 2729–2747 |
| `detailSection` | 5 | 2 | 4854–4863, 5015–5035 |
| `emby-textarea` | 5 | 2 | 5598–5617, 5645–5663 |
| `fullSyncIndicator` | 5 | 2 | 815–838, 7817–7841 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3159, 7444–7461 |
| `manualLoginForm` | 5 | 2 | 6217–6261, 6302 |
| `overview-expand` | 5 | 2 | 3396–3420, 4936 |
| `scrollX` | 5 | 2 | 1814, 1852–1872 |
| `videoIndicator` | 5 | 2 | 3761–3789, 7817 |
| `visualLoginForm` | 5 | 2 | 6217–6261, 6302 |
| `withSectionTabs` | 5 | 2 | 2738–2755, 6607 |
| `alphaPickerButton` | 4 | 2 | 676, 5086–5098 |
| `editorsChoiceHeight-500` | 4 | 2 | 8180–8199, 8228 |
| `emby-select` | 4 | 2 | 5607–5628, 7883 |
| `mediaSourceIndicator` | 4 | 2 | 815–838, 7817 |
| `play_arrow` | 4 | 2 | 3798–3814, 3989 |
| `programCell` | 4 | 2 | 5880, 5939–5948 |
| `sectionTitleContainer-cards` | 4 | 2 | 5223–5253, 5310 |
| `alphaPicker-fixed-right` | 3 | 2 | 2779, 5098–5109 |
| `cardOverlayButton` | 3 | 2 | 1082, 1125–1130 |
| `cardOverlayButtonIcon` | 3 | 2 | 1068–1080, 1163 |
| `castCollapsible` | 3 | 2 | 877, 3642–3651 |
| `detailPageSecondaryContainer` | 3 | 2 | 1681–1706, 1831 |
| `emby-scrollbuttons-button` | 3 | 2 | 1903, 8164–8171 |
| `guestCastContent` | 3 | 2 | 877, 3642–3651 |
| `guide-channelHeaderCell` | 3 | 2 | 676, 5914–5930 |
| `guide-date-tab-button` | 3 | 2 | 676, 4025–4033 |
| `headerUserButton` | 3 | 2 | 596–609, 5163 |
| `noHeaderRight` | 3 | 2 | 1729, 6146–6150 |
| `overview` | 3 | 2 | 3416–3420, 4946 |
| `add` | 2 | 2 | 1814, 7325 |
| `backdropImageFadeIn` | 2 | 2 | 2844, 7857 |
| `book` | 2 | 2 | 2070, 2609 |
| `btnDeleteImage` | 2 | 2 | 3818, 4039 |
| `cardContent` | 2 | 2 | 877, 909 |
| `cardOverlayButton-hover` | 2 | 2 | 969, 1097 |
| `chevron_right` | 2 | 2 | 5280, 5322 |
| `classList` | 2 | 2 | 1814, 7325 |
| `collapseContent` | 2 | 2 | 3553, 4049 |
| `collectionItemsContainer` | 2 | 2 | 1841, 5075 |
| `content-primary` | 2 | 2 | 5145, 5194 |
| `editorsChoiceContainer` | 2 | 2 | 6978, 8082 |
| `editorsChoiceItemBanner` | 2 | 2 | 6978, 7765 |
| `editorsChoiceItemLogo` | 2 | 2 | 8100, 8199 |
| `editorsChoiceItemOverview` | 2 | 2 | 8082, 8175 |
| `f5f5f5` | 2 | 2 | 5432, 5471 |
| `fieldDescription` | 2 | 2 | 314, 7883 |
| `formDialogFooter-clear` | 2 | 2 | 3548, 4051 |
| `guide-programNameCaret` | 2 | 2 | 314, 5896 |
| `headroom` | 2 | 2 | 6595, 6632 |
| `indicator` | 2 | 2 | 845, 3749 |
| `jellyseerr-card` | 2 | 2 | 7533, 8056 |
| `mc-row` | 2 | 2 | 462, 7657 |
| `navMenuOption-selected` | 2 | 2 | 4850, 7455 |
| `nowPlayingInfoContainer` | 2 | 2 | 3190, 6402 |
| `org` | 2 | 2 | 3226, 3256 |
| `page` | 2 | 2 | 2779, 7227 |
| `paperList` | 2 | 2 | 886, 4062 |
| `playlist` | 2 | 2 | 4656, 6380 |
| `programSecondaryTitle` | 2 | 2 | 314, 5948 |
| `queue` | 2 | 2 | 2070, 2609 |
| `reactRoot` | 2 | 2 | 4527, 7028 |
| `recordingFields` | 2 | 2 | 4890, 5030 |
| `runtime` | 2 | 2 | 6314, 6342 |
| `sidebarHeader` | 2 | 2 | 4189, 7461 |
| `tagline` | 2 | 2 | 2679, 4946 |
| `upNextDialog-title` | 2 | 2 | 5362, 5396 |
| `vertical-list` | 2 | 2 | 1876, 7984 |
| `vertical-wrap` | 2 | 2 | 811, 1841 |
| `videoOsdBottom` | 2 | 2 | 3182, 6575 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3182, 6575 |
| `userPreferencesPage` | 12 | 1 | 7868–7964 |
| `xfusionEpisodes` | 10 | 1 | 8328–8381 |
| `checkboxContainer` | 7 | 1 | 3630–3667 |
| `itemProgressBar` | 6 | 1 | 2894–2928 |
| `streaming-lookup-container` | 6 | 1 | 3284–3329 |
| `trackSelectionFieldContainer` | 6 | 1 | 4909–4932 |
| `xfSeason` | 6 | 1 | 8328–8353 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8131–8171 |
| `emby-select-withcolor` | 5 | 1 | 5607–5671 |
| `innerCardFooter` | 5 | 1 | 3443–3472 |
| `chapterCardImageContainer` | 4 | 1 | 3443–3472 |
| `endTimeText` | 4 | 1 | 6314–6342 |
| `overview-controls` | 4 | 1 | 3416–3428 |
| `startTimeText` | 4 | 1 | 6314–6336 |
| `xfEp` | 4 | 1 | 8362–8381 |
| `backgroundProgress` | 3 | 1 | 2905–2917 |
| `button-flat` | 3 | 1 | 3163–3173 |
| `cardIndicators` | 3 | 1 | 3734–3744 |
| `cardOverlayFab-primary` | 3 | 1 | 1060–1082 |
| `com` | 3 | 1 | 3232–3250 |
| `content` | 3 | 1 | 4975–5006 |
| `fab` | 3 | 1 | 3838–3851 |
| `listChildrenCollapsible` | 3 | 1 | 5020–5035 |
| `mainDetailButtons` | 3 | 1 | 3989–4002 |
| `mdl-slider-background-flex` | 3 | 1 | 3004–3017 |
| `mediaInfoCriticRating` | 3 | 1 | 1975–1984 |
| `nextUpSection` | 3 | 1 | 5015–5035 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6366–6376 |
| `playbackProgress` | 3 | 1 | 2905–2917 |
| `serverInfo` | 3 | 1 | 4066–4075 |
| `transcodingProgress` | 3 | 1 | 2905–2917 |
