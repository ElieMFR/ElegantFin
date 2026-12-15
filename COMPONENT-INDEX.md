# Index des composants — ElegantFin Cinema Edition v1.5.18

Généré par `python scripts/component-index.py`. **Ne pas éditer à la main.**

Les règles d'un même composant sont réparties en couches sur tout le fichier :
l'ordre porte la cascade, c'est voulu, il ne faut pas les regrouper. Mais avant
de modifier le style d'un composant, il faut avoir vu **toutes** ses règles —
sinon on en corrige une pendant qu'une autre, ailleurs, continue de gagner.
C'est exactement ce qui a produit la régression v1.2.88 sur le bouton skip,
dont les huit règles s'étalaient sur 3 700 lignes.

Source indexée : `ElegantFin-cinema-v1.5.18.css` — 8395 lignes.

| Composant | Règles | Zones | Lignes |
|---|---:|---:|---|
| `card` | 39 | 16 | 451–481, 512–549, 796, 909, 1585–1605, 2214–2247, 2274–2278, 2555–2573, 2609, 7116, 7152–7162, 7310, 7406–7425, 7503–7529, 7568–7575, 7745 |
| `cardScalable` | 31 | 15 | 451, 481, 537–549, 859–899, 925–969, 2573, 3667, 3793, 3870, 6139, 7130–7162, 7238, 7406, 7537–7575, 8184 |
| `cardImageContainer` | 21 | 13 | 462, 532, 877, 905–934, 969, 1027–1051, 6296–6300, 6380, 7122, 7238, 7280, 7406–7425, 7559 |
| `material-icons` | 17 | 13 | 393–412, 1805, 1903, 1956, 3624, 3798, 3870–3876, 3990, 4154, 4721, 5281, 5315–5323, 5949 |
| `itemDetailPage` | 23 | 12 | 1648, 1729, 1814, 1841, 2070–2110, 2145–2160, 2196–2200, 2310, 2622, 4855, 5152, 7998–8055 |
| `js` | 13 | 12 | 330, 360, 1715–1729, 1814, 2381, 2984, 3428, 3772, 5949, 6982, 7329, 7585 |
| `skinHeader` | 20 | 11 | 296, 1729, 4134–4150, 4528, 4574–4601, 6147–6151, 6636–6644, 6714–6746, 7222, 7377, 8115 |
| `emby-button` | 14 | 11 | 659–676, 703–721, 3262, 3396–3403, 3818, 3851, 3957, 4015, 4747, 5457, 5510 |
| `nameContainer` | 30 | 9 | 733, 2317–2340, 2381, 2410, 2445–2492, 2529, 2560–2564, 5705–5758, 7998–8055 |
| `parentName` | 26 | 8 | 733, 2322–2340, 2381, 2410, 2445–2492, 5711–5758, 5831, 7998–8055 |
| `detailLogo` | 20 | 8 | 733, 2099–2110, 2145–2160, 2187–2200, 2310–2340, 2410, 2445–2492, 2560 |
| `subtitle` | 19 | 8 | 2070–2080, 2196–2200, 2322, 2381, 2501–2511, 2622, 5766–5799, 7998–8055 |
| `detailPageWrapperContainer` | 17 | 8 | 733, 1616–1626, 2110, 2283, 2317–2340, 2410, 2445–2492, 2560 |
| `cardBox` | 13 | 8 | 451–481, 512–538, 796, 947–951, 1056, 7116, 7406, 7810 |
| `backdropCard` | 12 | 8 | 1014–1020, 1152, 2070–2080, 2226, 2310, 2564–2573, 2600, 2917 |
| `card-hoverable` | 22 | 7 | 549, 925–1020, 6300, 7140, 7280–7319, 7406, 7810 |
| `loginPage` | 20 | 7 | 3950–3957, 6151–6185, 6222–6241, 6275–6300, 7169, 7218, 7548–7575 |
| `listItem` | 19 | 7 | 314, 676, 2577, 4641–4667, 4698–4738, 4783, 7787–7804 |
| `navMenuOption` | 12 | 7 | 676, 781–791, 4203, 4708, 4738, 4837–4842, 7448–7459 |
| `paper-icon-button-light` | 12 | 7 | 621–676, 1729, 1805, 1903, 3564–3584, 5457, 5594 |
| `nowPlayingBar` | 7 | 7 | 330, 3186, 6432, 7185, 7274, 7363, 7750 |
| `emby-tab-button` | 11 | 6 | 676, 743–752, 1138, 6797–6808, 6866–6883, 8127 |
| `sectionTabs` | 11 | 6 | 1138, 1872, 4601, 6616–6621, 6814–6815, 6866–6888 |
| `verticalSection` | 11 | 6 | 1809, 2809–2814, 5152, 7231, 7329, 7585 |
| `button-link` | 10 | 6 | 676, 703–721, 3137–3146, 3206–3216, 3262, 7961 |
| `headerTop` | 8 | 6 | 2200, 4528, 4574, 6611, 6706–6723, 6757–6761 |
| `person` | 8 | 6 | 2070–2095, 2310, 2564, 2609–2618, 4086, 7993 |
| `mainDrawer` | 7 | 6 | 3151, 4168, 4574, 7169–7185, 7435, 7474 |
| `sectionTitle` | 7 | 6 | 1809, 1882–1889, 4421, 5229, 5259, 6217 |
| `scss` | 6 | 6 | 296, 824, 1082, 3673, 4209, 7329 |
| `detailImageContainer` | 20 | 5 | 2070–2095, 2214–2278, 2310, 2551–2573, 2600–2618 |
| `btnPlay` | 18 | 5 | 558–582, 621–676, 3880–3929, 3967–3990, 5457 |
| `osdHeader` | 14 | 5 | 1778–1796, 6588–6644, 6714–6746, 7222, 7750 |
| `cardOverlayContainer` | 12 | 5 | 988–1020, 1060–1082, 1170, 7750, 7787 |
| `cardImageIcon` | 8 | 5 | 443–447, 2564–2573, 2636, 3651, 6380 |
| `semiTransparent` | 7 | 5 | 1711, 4134–4150, 6147, 6604–6625, 6661 |
| `emby-scroller-container` | 6 | 5 | 1809–1814, 1852, 2797, 7231, 7329 |
| `portraitCard` | 6 | 5 | 1152, 1236, 1994–1999, 2274, 2917 |
| `raised` | 6 | 5 | 676, 762–773, 3818, 3851, 8357 |
| `appfooter` | 5 | 5 | 330, 2860, 6771, 7263, 7750 |
| `skinHeader-withBackground` | 5 | 5 | 1711, 4134, 6147, 6588, 6625 |
| `detailButton` | 14 | 4 | 621–676, 3861–3929, 3990, 5457 |
| `itemName` | 11 | 4 | 733, 2381, 5711–5758, 5849–5866 |
| `backdropImage` | 10 | 4 | 2696–2724, 2751–2755, 7109, 7238–7246 |
| `emby-scroller` | 10 | 4 | 1814, 1852–1858, 7478–7529, 7729–7745 |
| `upNextContainer` | 10 | 4 | 5340–5358, 5384–5410, 7169–7185, 7211 |
| `sectionTitleTextButton` | 9 | 4 | 473, 5212–5220, 5269–5281, 5315–5323 |
| `skip-button` | 9 | 4 | 676, 3930, 5433–5467, 5494–5512 |
| `backgroundContainer` | 8 | 4 | 2164, 2688, 2729–2747, 2779 |
| `button-submit` | 8 | 4 | 3950–3957, 4045, 6275–6289, 7872–7887 |
| `cardText-first` | 8 | 4 | 974, 3630–3656, 6361, 8060–8079 |
| `detailRibbon` | 8 | 4 | 1673–1697, 1909, 1994–2006, 7993 |
| `visualCardBox` | 7 | 4 | 451, 886–899, 925–930, 1056 |
| `actionSheetMenuItem` | 6 | 4 | 676, 4641–4652, 4698, 7203 |
| `cardText-secondary` | 6 | 4 | 314, 974, 3656–3660, 7302–7310 |
| `skinHeader-blurred` | 6 | 4 | 6147, 6604–6611, 7377, 7750–7769 |
| `squareCard` | 6 | 4 | 909, 2564, 2600–2618, 6246–6250 |
| `cardText` | 5 | 4 | 974–984, 3656, 7564, 8060 |
| `itemsContainer` | 4 | 4 | 796, 1841, 1876, 5152 |
| `tsx` | 4 | 4 | 1152, 1729, 4528, 4605 |
| `x` | 4 | 4 | 2381, 4209, 5814, 7329 |
| `itemSelectionPanel` | 9 | 3 | 938–942, 3596, 3624–3667 |
| `emby-checkbox` | 8 | 3 | 3601, 3638–3642, 3691–3726 |
| `multiSelectCheckboxOutline` | 8 | 3 | 3638–3642, 3672–3691, 3721 |
| `pageTitle` | 8 | 3 | 1753–1796, 6636, 6746 |
| `sliderContainer` | 8 | 3 | 2984, 3012–3050, 3087–3094 |
| `headerButton` | 7 | 3 | 596–676, 5457, 6739 |
| `homePage` | 7 | 3 | 4528, 4574–4601, 6905 |
| `playedIndicator` | 7 | 3 | 824–838, 3754, 7406–7430 |
| `detailSectionContent` | 6 | 3 | 3428, 4937–4947, 5026–5036 |
| `editorsChoiceHeroMode` | 6 | 3 | 6981–6982, 8184–8203, 8232 |
| `listItemBodyText` | 6 | 3 | 4662–4681, 4721, 7804 |
| `mediaInfoItem` | 6 | 3 | 1913–1956, 4730, 7329 |
| `actionSheetContent` | 5 | 3 | 4775–4779, 7169–7185, 7211 |
| `detailPagePrimaryContent` | 5 | 3 | 1686–1702, 2516, 7389 |
| `dialog` | 5 | 3 | 3480–3490, 7169–7185, 7211 |
| `dialog-fullscreen` | 5 | 3 | 3490, 7169–7185, 7211 |
| `emby-input` | 5 | 3 | 5608–5618, 5646–5664, 7887 |
| `emby-tab-button-active` | 5 | 3 | 1138, 4026, 6874–6888 |
| `guideProgramName` | 5 | 3 | 676, 5890–5901, 5944–5949 |
| `noHomeButtonHeader` | 5 | 3 | 1729, 6636, 6797–6808 |
| `overflowBackdropCard` | 5 | 3 | 1014–1020, 3634, 6356–6361 |
| `playlistIndexIndicatorImage` | 5 | 3 | 4662–4667, 6469–6475, 7095 |
| `secondary` | 5 | 3 | 314, 4671–4681, 4721 |
| `album` | 4 | 3 | 2310, 2569–2573, 2609 |
| `cardPadder` | 4 | 3 | 447, 1056, 3647–3651 |
| `emby-scrollbuttons` | 4 | 3 | 1894–1899, 7585, 8161 |
| `folder` | 4 | 3 | 1994–1999, 3772, 3834 |
| `formDialogFooter` | 4 | 3 | 3548, 4052, 7821–7845 |
| `infoWrapper` | 4 | 3 | 2253–2258, 2516, 2544 |
| `listItemIcon` | 4 | 3 | 4082–4086, 4783, 4846 |
| `listItemImage` | 4 | 3 | 2894–2899, 4635, 7804 |
| `musicParentName` | 4 | 3 | 2070, 2622, 5831–5840 |
| `programGuideSection` | 4 | 3 | 2577–2592, 5036, 5063 |
| `toast` | 4 | 3 | 5333, 7169–7185, 7211 |
| `cardFooter` | 3 | 3 | 3667, 7280, 7319 |
| `check` | 3 | 3 | 3624, 3870, 4783 |
| `collectionItems` | 3 | 3 | 1841, 5036, 5072 |
| `defaultCardBackground` | 3 | 3 | 3793, 6376, 6475 |
| `endsAt` | 3 | 3 | 1934, 4730, 7329 |
| `formDialogFooterItem` | 3 | 3 | 3548, 3829, 3967 |
| `formDialogHeader` | 3 | 3 | 4052, 7750, 7821 |
| `iconOsd` | 3 | 3 | 6125, 7750, 7821 |
| `live_tv` | 3 | 3 | 2070, 2609, 4086 |
| `mediaInfoOfficialRating` | 3 | 3 | 1934, 4730, 7329 |
| `myPreferencesMenuPage` | 3 | 3 | 421, 4846, 5160 |
| `playerStats` | 3 | 3 | 6125, 7821, 7857 |
| `readOnlyContent` | 3 | 3 | 4094, 6235, 6921 |
| `sectionTitle-cards` | 3 | 3 | 1809, 5229, 5311 |
| `sectionTitleContainer` | 3 | 3 | 1841, 1899, 5072 |
| `splide` | 3 | 3 | 6982, 8135, 8184 |
| `itemExternalLinks` | 13 | 2 | 3199–3277, 3428 |
| `checkboxOutline` | 12 | 2 | 3601–3642, 3673–3726 |
| `mdl-slider` | 11 | 2 | 2980, 3035–3110 |
| `itemBackdrop` | 9 | 2 | 2036–2095, 2283 |
| `cardOverlayButton-br` | 8 | 2 | 1068, 1097–1163 |
| `detail-clamp-text` | 7 | 2 | 3364–3390, 3416–3420 |
| `divUsers` | 7 | 2 | 6246–6250, 7548–7575 |
| `countIndicator` | 6 | 2 | 815–845, 7821–7845 |
| `detailPagePrimaryContainer` | 6 | 2 | 1660–1702, 2516 |
| `detailsGroupItem` | 6 | 2 | 4899, 4970–5007 |
| `headerLeft` | 6 | 2 | 1759–1796, 7026 |
| `itemDetailsGroup` | 6 | 2 | 4954–4991, 5031–5036 |
| `selectionCommandsPanel` | 6 | 2 | 3558–3592, 7750 |
| `trackSelections` | 6 | 2 | 4868–4899, 5031–5036 |
| `withBackdrop` | 6 | 2 | 2688, 2729–2747 |
| `detailSection` | 5 | 2 | 4855–4864, 5016–5036 |
| `emby-textarea` | 5 | 2 | 5599–5618, 5646–5664 |
| `fullSyncIndicator` | 5 | 2 | 815–838, 7821–7845 |
| `mainDrawer-scrollContainer` | 5 | 2 | 3159, 7448–7465 |
| `manualLoginForm` | 5 | 2 | 6217–6261, 6306 |
| `overview-expand` | 5 | 2 | 3396–3420, 4937 |
| `scrollX` | 5 | 2 | 1814, 1852–1872 |
| `videoIndicator` | 5 | 2 | 3761–3789, 7821 |
| `visualLoginForm` | 5 | 2 | 6217–6261, 6306 |
| `withSectionTabs` | 5 | 2 | 2738–2755, 6611 |
| `alphaPickerButton` | 4 | 2 | 676, 5087–5099 |
| `editorsChoiceHeight-500` | 4 | 2 | 8184–8203, 8232 |
| `emby-select` | 4 | 2 | 5608–5629, 7887 |
| `mediaSourceIndicator` | 4 | 2 | 815–838, 7821 |
| `play_arrow` | 4 | 2 | 3798–3814, 3990 |
| `programCell` | 4 | 2 | 5881, 5940–5949 |
| `sectionTitleContainer-cards` | 4 | 2 | 5224–5254, 5311 |
| `alphaPicker-fixed-right` | 3 | 2 | 2779, 5099–5110 |
| `cardOverlayButton` | 3 | 2 | 1082, 1125–1130 |
| `cardOverlayButtonIcon` | 3 | 2 | 1068–1080, 1163 |
| `castCollapsible` | 3 | 2 | 877, 3642–3651 |
| `detailPageSecondaryContainer` | 3 | 2 | 1681–1706, 1831 |
| `emby-scrollbuttons-button` | 3 | 2 | 1903, 8168–8175 |
| `guestCastContent` | 3 | 2 | 877, 3642–3651 |
| `guide-channelHeaderCell` | 3 | 2 | 676, 5915–5931 |
| `guide-date-tab-button` | 3 | 2 | 676, 4026–4034 |
| `headerUserButton` | 3 | 2 | 596–609, 5164 |
| `noHeaderRight` | 3 | 2 | 1729, 6147–6151 |
| `overview` | 3 | 2 | 3416–3420, 4947 |
| `add` | 2 | 2 | 1814, 7329 |
| `backdropImageFadeIn` | 2 | 2 | 2844, 7861 |
| `book` | 2 | 2 | 2070, 2609 |
| `btnDeleteImage` | 2 | 2 | 3818, 4040 |
| `cardContent` | 2 | 2 | 877, 909 |
| `cardOverlayButton-hover` | 2 | 2 | 969, 1097 |
| `chevron_right` | 2 | 2 | 5281, 5323 |
| `classList` | 2 | 2 | 1814, 7329 |
| `collapseContent` | 2 | 2 | 3553, 4050 |
| `collectionItemsContainer` | 2 | 2 | 1841, 5076 |
| `content-primary` | 2 | 2 | 5146, 5195 |
| `editorsChoiceContainer` | 2 | 2 | 6982, 8086 |
| `editorsChoiceItemBanner` | 2 | 2 | 6982, 7769 |
| `editorsChoiceItemLogo` | 2 | 2 | 8104, 8203 |
| `editorsChoiceItemOverview` | 2 | 2 | 8086, 8179 |
| `f5f5f5` | 2 | 2 | 5433, 5472 |
| `fieldDescription` | 2 | 2 | 314, 7887 |
| `formDialogFooter-clear` | 2 | 2 | 3548, 4052 |
| `guide-programNameCaret` | 2 | 2 | 314, 5897 |
| `headroom` | 2 | 2 | 6599, 6636 |
| `indicator` | 2 | 2 | 845, 3749 |
| `jellyseerr-card` | 2 | 2 | 7537, 8060 |
| `mc-row` | 2 | 2 | 462, 7661 |
| `navMenuOption-selected` | 2 | 2 | 4851, 7459 |
| `nowPlayingInfoContainer` | 2 | 2 | 3190, 6406 |
| `org` | 2 | 2 | 3226, 3256 |
| `page` | 2 | 2 | 2779, 7231 |
| `paperList` | 2 | 2 | 886, 4063 |
| `playlist` | 2 | 2 | 4657, 6384 |
| `programSecondaryTitle` | 2 | 2 | 314, 5949 |
| `queue` | 2 | 2 | 2070, 2609 |
| `reactRoot` | 2 | 2 | 4528, 7032 |
| `recordingFields` | 2 | 2 | 4891, 5031 |
| `runtime` | 2 | 2 | 6318, 6346 |
| `sidebarHeader` | 2 | 2 | 4190, 7465 |
| `tagline` | 2 | 2 | 2679, 4947 |
| `upNextDialog-title` | 2 | 2 | 5363, 5397 |
| `vertical-list` | 2 | 2 | 1876, 7988 |
| `vertical-wrap` | 2 | 2 | 811, 1841 |
| `videoOsdBottom` | 2 | 2 | 3182, 6579 |
| `videoOsdBottom-maincontrols` | 2 | 2 | 3182, 6579 |
| `userPreferencesPage` | 12 | 1 | 7872–7968 |
| `xfusionEpisodes` | 10 | 1 | 8332–8385 |
| `checkboxContainer` | 7 | 1 | 3630–3667 |
| `itemProgressBar` | 6 | 1 | 2894–2928 |
| `streaming-lookup-container` | 6 | 1 | 3284–3329 |
| `trackSelectionFieldContainer` | 6 | 1 | 4910–4933 |
| `xfSeason` | 6 | 1 | 8332–8357 |
| `editorsChoiceScrollButtonsContainer` | 5 | 1 | 8135–8175 |
| `emby-select-withcolor` | 5 | 1 | 5608–5672 |
| `innerCardFooter` | 5 | 1 | 3443–3472 |
| `chapterCardImageContainer` | 4 | 1 | 3443–3472 |
| `endTimeText` | 4 | 1 | 6318–6346 |
| `overview-controls` | 4 | 1 | 3416–3428 |
| `startTimeText` | 4 | 1 | 6318–6340 |
| `xfEp` | 4 | 1 | 8366–8385 |
| `backgroundProgress` | 3 | 1 | 2905–2917 |
| `button-flat` | 3 | 1 | 3163–3173 |
| `cardIndicators` | 3 | 1 | 3734–3744 |
| `cardOverlayFab-primary` | 3 | 1 | 1060–1082 |
| `com` | 3 | 1 | 3232–3250 |
| `content` | 3 | 1 | 4976–5007 |
| `fab` | 3 | 1 | 3838–3851 |
| `listChildrenCollapsible` | 3 | 1 | 5021–5036 |
| `mainDetailButtons` | 3 | 1 | 3990–4003 |
| `mdl-slider-background-flex` | 3 | 1 | 3004–3017 |
| `mediaInfoCriticRating` | 3 | 1 | 1975–1984 |
| `nextUpSection` | 3 | 1 | 5016–5036 |
| `nowPlayingPageImageContainerNoAlbum` | 3 | 1 | 6370–6380 |
| `playbackProgress` | 3 | 1 | 2905–2917 |
| `serverInfo` | 3 | 1 | 4067–4076 |
| `transcodingProgress` | 3 | 1 | 2905–2917 |
