# Acceptance record: DIA V1.0

**Status: draft, not signed.** Written on 24 Dec 2026 during M6, completed with M7. Criteria: [acceptance_criteria.md](../acceptance_criteria.md).

Of 148 criteria for V1.0: **142 pass**, 1 is waived by the owner, 5 wait for a check by the owner.

## 1. Environment

- Windows 11, Google Chrome 159 and Microsoft Edge. Firefox and a real phone: not tested.
- Python 3.14.3; packages of `requirements.txt` (exact versions).
- Data downloaded on 18 Dec 2026. SHA-256:
  - `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv`: `08b48df3cc1fe2c74847cc329790909bbfbdeb0756e228ca3df6147950dc8e25`
  - `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv`: `7fcfe4bd3d1d64566d318707738aafbcc9aa0f40d2b1ddc62270b12fbc2bc0dd`
  - `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip`: `f4a85eb82e7be2d8e3720187cd0a082677f2d3e5b2385b91f8577f83ad5b1d97`
- Tests: 245 tests pass (24 Dec 2026). 363,528 processed values compared with the original files: 0 difference.

## 2. Criteria

| DATA | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-DATA-01 🔒 | Raw files are unchanged by the whole project | M | Pass | `test_raw_files_are_untouched`; fingerprints equal after the pipeline |
| AC-DATA-02 | Pipeline refuses modified inputs | M | Pass | `test_modified_input_is_refused_and_nothing_is_written` |
| AC-DATA-03 | Raw column names checked | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-04 | Coverage | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-05 | Years and sexes | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-06 | Row counts | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-07 | No duplicates | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-08 | Ranges and interval order | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-09 | Missing values only where structural | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-10 🔒 | Processed values equal raw values | M | Pass | check of the pipeline, recorded in `build_manifest.json` |
| AC-DATA-11 🔒 | Preparation never fills, interpolates, smooths, rounds or combines | M | Pass | V-12: 363,528 values compared, 0 difference; code read again |
| AC-DATA-12 | Pipeline is re-runnable and deterministic | M | Pass | `test_two_runs_give_identical_files` |
| AC-DATA-13 | Build manifest complete | M | Pass | `test_all_checks_pass_and_manifest_is_complete` |
| AC-DATA-14 | App reads only processed data | M | Pass | `test_the_app_never_reads_the_raw_files`; app started in a new copy without raw files |
| AC-DATA-15 | Missing processed files handled | M | Pass | `test_missing_data_shows_a_translated_message` |
| AC-DATA-16 | Git exclusions | M | Pass | `git check-ignore`; `git ls-files data/raw` is empty |
| AC-DATA-17 🔒 | Data terms and licence gate | M | Pass | `test_ncd_risc_attribution_is_exact_everywhere`, `test_closed_gate_removes_every_data_download`. **Corrected in M6:** the tables had a built-in "Download as CSV" button whose file had no source; it is now off (`client.disableDataExport`) |
| AC-DATA-18 | Reference table valid | M | Pass | `tests/test_reference.py` |

| SCI | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-SCI-01 🔒 | No combined women + men value anywhere | M | Pass | `test_sexes_can_never_be_combined`, `test_a_summary_refuses_two_sexes_or_two_years` |
| AC-SCI-02 🔒 | Sex stated everywhere | M | Pass | subtitle of every chart, table and card; `sex` column in every data file |
| AC-SCI-03 | Context stated in every view | M | Pass | context line and chart subtitles |
| AC-SCI-04 | Uncertainty shown | M | Pass | intervals drawn, in the tables or in the tooltips; medians have none, and a note says so |
| AC-SCI-05 🔒 | No causal, diagnostic or individual-risk claim | M | Pass | forbidden-word search on all texts and the README: 0 hit; texts read by the owner with M3, M4 and M5 |
| AC-SCI-06 🔒 | Interval wording factual only | M | Pass | `test_generated_sentences_only_describe_the_intervals`; search extended in M6 |
| AC-SCI-07 | No relative change | M | Pass | changes only in percentage points |
| AC-SCI-08 | Displayed values correct | M | Pass | 12 displayed values compared with the original files: 12/12. Owner's own check recommended |
| AC-SCI-09 | Headline medians correct | M | Pass | recalculated from the raw file by separate test code. Owner's own recalculation still to do (AC-D6) |
| AC-SCI-10 | HF-4 count correct | M | Pass | same as AC-SCI-09 |
| AC-SCI-11 | Overlap function correct on edge cases | M | Pass | `test_overlap` |
| AC-SCI-12 | Sub-region summaries correct and correctly labelled | M | Pass | same as AC-SCI-09 |
| AC-SCI-13 | Sub-region interpretation rules | M | Pass | equal-weight note above the charts |
| AC-SCI-14 | Age-standardised by default | M | Pass | `test_default_selections` |
| AC-SCI-15 | Age ranges with indicators | M | Pass | filters, subtitles and metadata |
| AC-SCI-16 | No absent indicator shown or implied | M | Pass | "Limits of the data" says what is absent |
| AC-SCI-17 | 2022 never "current" | M | Pass | forbidden-word search |
| AC-SCI-18 | Missing values never shown as zero or blank | M | Pass | `test_age_groups_are_in_order_and_treatment_starts_at_30` |
| AC-SCI-19 | Data-availability flag only when confirmed | M | Pass | flag not displayed (PV-7 not confirmed) |
| AC-SCI-20 | Rankings | M | Pass | note under the list of countries |
| AC-SCI-21 | Trend wording | M | Pass | note on small year-to-year changes; nothing after 2022 |

| GEN | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-GEN-01 | Five sections, in the approved order and names | M | Pass | `test_every_page_opens_in_every_language` |
| AC-GEN-02 | Navigation always reachable | M | **Waived** (24 Dec 2026) | one click on a computer. On narrow screens Streamlit puts the sections in a side menu: two taps (SP-1) |
| AC-GEN-03 | Minor interactions stay in the section | M | Pass | selections do not change the section |
| AC-GEN-04 | Selections preserved | M / S | Pass | `test_selections_survive_a_change_of_language_and_of_page` |
| AC-GEN-05 | Context bar | M | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge |
| AC-GEN-06 | Disclaimer and footer | M | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge |
| AC-GEN-07 | Boundary disclaimer | M | Pass | under the map and inside its image |
| AC-GEN-08 | Shareable link | C | Pass | link opened in a new browser: same section, language, country, year and view |
| AC-GEN-09 | Empty, loading and error states | M | Pass | `test_an_error_in_a_page_shows_a_translated_message`, `test_missing_data_shows_a_translated_message`, `test_first_view_is_all_of_africa_and_never_empty` |
| AC-GEN-10 | Sensible defaults | M | Pass | `test_default_selections` |

| OVR | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-OVR-01 | Purpose and disclaimer | M | Pass | **Corrected in M6:** the disclaimer is now in the introduction (330 px from the top) |
| AC-OVR-02 | Headline facts | M | Pass | `test_headline_facts_show_the_calculated_values` |
| AC-OVR-03 | Labels of medians | M | Pass | labels read |
| AC-OVR-04 | Entry points | M | Pass | three links |
| AC-OVR-05 | Coverage summary | S | Pass | 54 countries, as in About the Data |
| AC-OVR-06 | No map on Overview | M | Pass | no map on the Overview |

| EXP | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-EXP-01 | Map content | M | Pass | `test_the_map_shows_the_54_countries_and_no_estimate_for_western_sahara` |
| AC-EXP-02 | Map classes | M | Pass | `test_map_classes_by_hand`, `test_map_classes_cover_every_estimate_and_none_is_always_empty` |
| AC-EXP-03 | Western Sahara | M | Pass | same test as AC-EXP-01 |
| AC-EXP-04 | Small island states | M | Pass | seen on screen and in the image |
| AC-EXP-05 | Map geometry | M | Pass | SP-4; same test as AC-EXP-01 |
| AC-EXP-06 | Selecting a country | M (a), S (b) | Pass | search, list and click on the map |
| AC-EXP-07 | Accessible companion list | M | Pass | country, estimate and interval in columns; sub-region as a filter; sex, year and type in the subtitle. Before the map on a phone |
| AC-EXP-08 | Country profile | M | Pass | `test_profile_shows_women_and_men_apart_with_their_intervals` |
| AC-EXP-09 | Compare up to 5 countries | M | Pass | `test_an_address_cannot_compare_more_than_five_or_unknown_countries`, `test_a_country_keeps_its_colour_when_another_is_removed` |
| AC-EXP-10 | Sub-region filter | M | Pass | `test_subregion_filter_lists_exactly_its_countries` |
| AC-EXP-11 | Sub-region labels | M | Pass | **Corrected in M6:** "Middle Africa" is now explained in About the Data and in the downloads |
| AC-EXP-12 | Sub-regions view | M | Pass | seen on screen |

| TRD | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-TRD-01 | Time series with bands | M | Pass | `tests/test_trends.py`; country bands not drawn for Africa and sub-regions, as approved in PS v1.4 |
| AC-TRD-02 | Women and men | M | Pass | `test_women_and_men_are_counted_and_ordered` |
| AC-TRD-03 | Age groups | S | Pass | `test_age_groups_are_in_order_and_treatment_starts_at_30` |
| AC-TRD-04 | Change between two years | S | Pass | `test_changes_and_yearly_medians_match_the_raw_file` |
| AC-TRD-05 | How to read each chart | M | Pass | under every chart |
| AC-TRD-06 | Cross-country trend comparisons use age-standardised | M | Pass | `test_crude_values_are_never_compared_without_a_note` |
| AC-TRD-07 | Time axis direction | M | Pass | `test_year_axis_goes_from_the_earliest_to_the_latest` |

| DL | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-DL-01 | Global datasets | M | Pass | three tables in the Download Center |
| AC-DL-02 | Contextual CSV | M | Pass | `test_view_table_holds_exactly_the_rows_shown`; 13 downloaded tables compared with the original files: 0 difference |
| AC-DL-03 | CSV format | M | Pass | `test_every_exported_value_is_the_stored_value_times_100` |
| AC-DL-04 | CSV language rules | M | Pass | codes in English, names in the active language |
| AC-DL-05 | Metadata | M | Pass | `test_documentation_has_everything_needed_to_reuse_the_data` |
| AC-DL-06 | Chart PNG | M | Pass | map, trend, comparison, strip and age images opened outside DIA |
| AC-DL-07 | PNG on demand | M | Pass | built on click; Plotly's button hidden |
| AC-DL-08 | Download language | S | Pass | images, explanations and PDF in French checked |
| AC-DL-09 | PDF country profile | S | Pass | `tests/test_profile_pdf.py`: three pages for each of the 54 countries, statement of NCD-RisC on each page, all letters present in the embedded fonts. Read in French and English (Cameroon, DR Congo, Tanzania, South Sudan). 100 values of 5 files compared with the original files: 100/100 |
| AC-DL-10 | Link to NCD-RisC | M | Pass | link present in both sections |
| AC-DL-11 | Files open correctly | M | **To do by the owner** | read correctly in Python; to open once in Excel |
| AC-DL-12 | Context survives outside DIA | M | Pass | source, definitions, period and units inside each file |

| ABT | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-ABT-01 | Source and nature of estimates | M | Pass | text approved by the owner |
| AC-ABT-02 | Definitions | M | Pass | read |
| AC-ABT-03 | Coverage table | M | Pass | `test_about_page_lists_the_54_states` |
| AC-ABT-04 | Limitations | M | Pass | read |
| AC-ABT-05 | Citation, licence, acknowledgements | M | Pass | read |
| AC-ABT-06 | DIA processing steps | M | Pass | steps, checks, date and fingerprints shown |
| AC-ABT-07 | Rounding note | M | Pass | sentence present |
| AC-ABT-08 | Privacy and third parties | M | Pass | sentence present; Streamlit's technical cookie added in M6 |
| AC-ABT-09 | Source facts confirmed by NCD-RisC | M | Pass | no claim about Sudan |

| I18N | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-I18N-01 | Language selector | M | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge |
| AC-I18N-02 | Arabic hidden in V1.0 | M | Pass | `?lang=ar` opens in English |
| AC-I18N-03 | First-visit language | S | Pass | browsers in French, English, German and Arabic: fr, en, en, en |
| AC-I18N-04 | Key parity | M | Pass | `check_translations.py` |
| AC-I18N-05 | Placeholder parity | M | Pass | `check_translations.py` |
| AC-I18N-06 | No hard-coded text | M | Pass | `test_no_visible_text_is_written_in_the_code` |
| AC-I18N-07 | Everything translated | M | Pass | built-in English texts of Streamlit that remain: "start" and "end" of the period slider (screen readers), table tools (Search, Fullscreen, Show/hide columns), main menu |
| AC-I18N-08 | Glossary and forbidden terms | M | Pass | `test_glossary_terms_are_used_consistently`, forbidden-word search; `i18n/glossary.csv` added in M6 |
| AC-I18N-09 | Formatting | M | Pass | `test_formats_of_the_guidelines` |
| AC-I18N-10 | Country names | M | Pass | `tests/test_reference.py` |
| AC-I18N-11 | Missing-key fallback | M | Pass | `test_missing_translation_shows_english_and_is_logged` |
| AC-I18N-12 | Text length | M | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge; one cut button corrected in M6 |
| AC-I18N-13 | French review | M | **To do by the owner** | texts of M3 to M5 read and approved; the new texts of M6 and the glossary remain |
| AC-I18N-14 | Arabic review | M | N/A | V1.1 |
| AC-I18N-15 | Parity | M | Pass | same pages and downloads in both languages |

| RTL | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-RTL-01 | Layout mirrored | M | N/A | V1.1 |
| AC-RTL-02 | Mixed text | M | N/A | V1.1 |
| AC-RTL-03 | Charts and maps | M | N/A | V1.1 |
| AC-RTL-04 | Arabic typography | M | N/A | V1.1 |
| AC-RTL-05 | Digits | M | N/A | V1.1 |
| AC-RTL-06 | Flicker | S | N/A | V1.1 |
| AC-RTL-07 | Architecture ready in V1.0 | M | Pass | direction in one place, Arabic names in the reference table, empty `ar.json`, SP-3 recorded below |

| UX | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-UX-01 | Tokens | M | Pass | `test_configuration`; the only other colour is the white plate of the logo |
| AC-UX-02 | Overload limits | M | Pass | counted for each view |
| AC-UX-03 | Women/men encoding | M | Pass | seen on screen |
| AC-UX-04 | Baselines | M | Pass | no bar chart |
| AC-UX-05 | No alarm colours | M | Pass | no red |
| AC-UX-06 | Logo | S | Pass | owner's logo, unaltered, opens the Overview |
| AC-UX-07 | Fonts | M | Pass | network requests: DIA's own server and cdn.plot.ly only |
| AC-UX-08 | Screen and export identical | M | Pass | same drawing function for the screen and the image; images always light |

| A11Y | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-A11Y-01 | Text contrast | M | Pass | `test_text_contrast_is_at_least_4_5` |
| AC-A11Y-02 | Non-text contrast | M | Pass (as clarified) | `test_marks_borders_and_focus_contrast_is_at_least_3`; borders of fields and buttons corrected in M6 (1.2:1 before). Below 3:1: the two lightest classes of the map and "no estimate". The values are also in the list and the tooltips |
| AC-A11Y-03 | Not by colour alone | M | Pass | circle for women, diamond for men, labels |
| AC-A11Y-04 | Text alternatives | S | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge |
| AC-A11Y-05 | Keyboard | S | Pass | Tab and Enter tested on 4 pages; focus of the fields made visible in M6; map: use the list |
| AC-A11Y-06 | Page language | S | Pass | `lang` equals the active language in the 88 displays |
| AC-A11Y-07 | No animation | S | Pass | no repeated animation |
| AC-A11Y-08 | Zoom 200% | S | Pass | 640 px wide, equal to 200% zoom at 1280 px: nothing cut |
| AC-A11Y-09 | Meaningful labels | S | Pass | download buttons now name their content (M6) |
| AC-A11Y-10 | Gaps documented | M | Pass | added to About the Data in M6 |

| RESP | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-RESP-01 | Three widths | M | Pass | page control: 11 views × 4 widths × 2 languages, in Chrome and Edge |
| AC-RESP-02 | Mobile adaptations | M | Pass | **Corrected in M6:** two headline facts then "More figures"; one sex at a time in Sub-regions |

| PERF | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-PERF-01 | First load | S | Pass | median of 3 on a running server: 0.9 s (Overview), 1.7 s (map), 2.2 s (trends). On battery: 2.2, 4.6 and 6.4 s |
| AC-PERF-02 | View update | S | Pass | 0.2 to 0.4 s; on battery 0.7 to 1.6 s |
| AC-PERF-03 | Exports | S | Pass | images: 0.5 to 1.7 s after the first one (4 to 8 s); PDF: 5 to 9 s, with a waiting sign on the button |

| SEC | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-SEC-01 | No personal data | M | Pass | statistics off; only the light/dark choice is stored by DIA; Streamlit sets one security cookie and its own display settings |
| AC-SEC-02 | No traceback to users | M | Pass | `test_an_error_in_a_page_shows_a_translated_message` |
| AC-SEC-03 | Viewer toolbar | S | Pass | `test_configuration` |
| AC-SEC-04 | Safe HTML | M | Pass | values escaped in `dia/ui` |
| AC-SEC-05 | No secrets in Git | M | Pass | history searched: none |

| REP | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-REP-01 | Fresh-clone rebuild | M | **To do by the owner** | new copy: app started, data rebuilt and identical, with the installed packages. The complete installation from the README remains |
| AC-REP-02 | Exact versions | M | Pass | `test_configuration` |
| AC-REP-03 | Structure | M | Pass | read; the empty `app/` folder is not used |
| AC-REP-04 | Tests | M | Pass | 245 tests pass (24 Dec 2026) |
| AC-REP-05 | Attribution in README | M | Pass | read |
| AC-REP-06 | Documentation | M | Pass | README written in M6 |
| AC-REP-07 | Proportionality | M | Pass | Streamlit only |
| AC-REP-08 | Spikes recorded | M | Pass | section 3 |
| AC-REP-09 | Owner can explain key decisions | S | **To do by the owner** | prepared by the personal guide |

| USE | Criterion | Priority | Verdict | Evidence |
|---|---|---|---|---|
| AC-USE-01 | Find a country's latest estimate | S | **To do by the owner** | 3 people who have never used DIA |

## 3. Outcome of the spikes (M0)

| Spike | Outcome |
|---|---|
| SP-1 navigation | Pass. Below about 640 px, the sections are in a side menu |
| SP-2 languages | Fallback used: selections kept as codes in DIA's own variables |
| SP-3 Arabic | Feasible with a CSS layer. In exported images the punctuation of Arabic is misplaced: to solve in V1.1 |
| SP-4 map | Pass. 54 states and Western Sahara drawn; a click gives the country code. Touch on a real phone not tested |
| SP-5 images | Pass. About 4 s for the first, then less than 1.5 s |
| SP-6 speed | Pass |

## 4. Waivers and decisions

| Criterion | Decision | Owner's approval |
|---|---|---|
| AC-GEN-02 | Waived on narrow screens: Streamlit puts the sections in a side menu, so two taps are needed | Approved 24 Dec 2026 |
| AC-A11Y-02 | Clarified: a map colour scale is accepted below 3:1 when the exact values are also given as text (list, tooltip, legend), which is the case | Approved 24 Dec 2026 |

## 5. Open defects

None known.

## 6. Known limits

- Streamlit: small built-in texts stay in English; large tables may be read incompletely by some screen readers; the map cannot be clicked with the keyboard (the list replaces it).
- The first visitor after the start of the server waits longer than the next ones (2 to 9 s measured, depending on the computer and its power mode).
- Countries without survey data are not marked: the list is not confirmed (PV-7).
- Data: academic, non-commercial use only.

## 7. Signature

Accepted by the project owner on: ____________
