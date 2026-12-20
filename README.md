# Beyond Immersion

**Beyond Immersion: Mapping User Experience and Task Evaluation in Sport-Related Virtual Reality Research**

Research data and analysis code · Version 1.0.0 · Jea Woog Lee and Doug Hyun Han

This literature map covers sport-related virtual reality research through October 2026. An ensemble of non-negative matrix factorization models identified 12 topics. The lexical indicators show what abstracts mention. They do not establish which measures each study used or whether training was effective.

## Files

| File | Contents |
| --- | --- |
| [analysis_records.csv](analysis_records.csv) | Analysis-ready extract of all 2,647 rows in Table S1. The extract omits titles, publication DOIs and PubMed identifiers. |
| [Supplementary_Tables_S1-S11.xlsx](Supplementary_Tables_S1-S11.xlsx) | Original submission workbook. The README sheet indexes S1–S11. S1 identifies records, S6 defines indicators, S7 tabulates them, S8 reports trends, S10 gives the screening ledger and S11 summarizes sensitivity to amendments. |
| [Supplementary_Code.zip](Supplementary_Code.zip) | Original analysis scripts, screening records, fitted model outputs and post hoc checks. The archived README documents the pipeline and its inputs. |
| [verify_counts.py](verify_counts.py) | A standard-library Python check of the CSV counts and archived file hashes. |
| [SHA256SUMS](SHA256SUMS) | SHA-256 digests for the CSV, original workbook and code archive. |

## Reading the data

The screening ledger covers 3,498 records. The analysis includes 1,073 core records and 1,574 extended records. The extended tier includes records for which the technology or sport task could not be fully verified. IDs refer to bibliographic records, which may include multiple reports of one study.

Join the CSV to S1 or S10 by `record_id`. Use the S1 publication year for the reported models. S10 retains the screening year. The post hoc check varies this field while holding the topic assignments fixed. Publications dated 2026 cover January through October and are excluded from annual trend estimation.

- `topic` is the dominant topic. `loading_T1` through `loading_T12` store the scaled loadings. S2 lists the highest-weight terms.
- `text_basis` identifies the text available for analysis. A value beginning with `title_and_abstract` identifies an English abstract.
- Indicator values of 1 and 0 indicate a match and no match. The 350 records without abstracts have missing indicators and are excluded from the denominators.
- `derived_experience`, `derived_task_evaluation` and `derived_both` summarize matches. `ind_transfer` is a narrower indicator.

## Verify the results

Run the following command in the repository directory with Python 3.10 or newer.

```sh
python verify_counts.py
```

Among 2,297 abstracts, 960 mention experience, 456 mention task evaluation, 199 mention both and 111 mention transfer. The overlap of experience and transfer alone is 35 abstracts.

For the two detailed checks, install openpyxl 3.1 or newer. Extract the code archive into a fresh directory and place the workbook next to its README.

```sh
python -m zipfile -e Supplementary_Code.zip checks
python -c "import shutil; shutil.copy2('Supplementary_Tables_S1-S11.xlsx','checks/')"
cd checks
python reporting_checks.py Supplementary_Tables_S1-S11.xlsx overlap_check.csv
python year_sensitivity.py Supplementary_Tables_S1-S11.xlsx --out year_check.csv
```

Compare the generated CSVs with `indicator_overlap.csv` and `year_sensitivity.csv` in the extracted directory. The second check compares 12 topics under four trend specifications. The pipeline suffix `v8` identifies a software revision. The final corpus incorporates scope amendments 8 and 9.

## Reuse and citation

The source databases restrict redistribution of abstracts. Neither the original abstracts nor their processed texts are distributed. Refitting the text models requires the original inputs listed in the archived README. The released tables and saved outputs support checks of reported results without access to those texts.

Cite Jea Woog Lee and Doug Hyun Han, *Data and code for “Beyond Immersion: Mapping User Experience and Task Evaluation in Sport-Related Virtual Reality Research”*, version 1.0.0. Use the DOI of the archived dataset version when available. The source articles have separate identifiers.

See [LICENSE.md](LICENSE.md) for the scope of CC BY 4.0 and the MIT License. Third-party bibliographic metadata remain subject to their source terms.
