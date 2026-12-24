# NYC Public Schools: SAT Performance Analytics

**Author:** Grace Eneh Ogwuche  
**Tools:** Python (`pandas`, `numpy`), Data Visualisation, Executive Reporting  
**Dataset:** `schools.csv` — 375 NYC public high schools across 5 boroughs (school-level averages)

---

## 📌 Project Overview
Ahead of the annual education funding round, the **Education Policy & Research Team** needed evidence on which New York City public high schools stand out, how the five boroughs compare fairly, and where tutoring and test-preparation support should be directed. This project analyses **375 school-level SAT records** across Math, Reading, and Writing (maximum combined score of 2,400), answers 14 guiding questions across five analytical themes, tests three policy assumptions, and establishes an annual monitoring metric.

---

## 🧹 Data Validation & Analytical Decisions
All **375 rows and 7 columns** (`school_name`, `borough`, `building_code`, `average_math`, `average_reading`, `average_writing`, `percent_tested`) were validated against the data dictionary:

* **Zero Invalid Scores or Duplicates:** Verified all 375 school names are unique, all section scores fall within the valid 200–800 range, and every `building_code` prefix (`M`, `X`, `K`, `Q`, `R`) matches its assigned borough.
* **Handling Missing Participation Data:** Identified **20 schools (5.3%)** missing `percent_tested`. Because all 20 schools have valid SAT scores, they were retained for all score and borough analyses (`Q1`–`Q8`, `Q12`–`Q14`), excluded only from participation correlation/quartile calculations (`Q9`-`Q10`), and benchmarked separately in `Q11`.
* **Scope & Statistical Guardrails:** Because the dataset reports unweighted school averages rather than individual student counts, all conclusions describe school-level associations rather than student-level causation.

---

## 📊 Key Findings

| Borough | Schools | Avg. Math | Avg. Reading | Avg. Writing | Avg. Combined | Std. Dev. | Support-Need Rate (<1,200) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Staten Island** | 10 | 486.20 | 478.50 | 474.30 | **1,439.00** | 222.30 | **0.0%** (0) |
| **Queens** | 69 | 462.36 | 443.26 | 439.86 | **1,345.48** | 195.25 | **17.4%** (12) |
| **Manhattan** | 89 | 455.89 | 444.93 | 439.31 | **1,340.13** | **230.29** | **33.7%** (30) |
| **Brooklyn** | 109 | 416.40 | 410.76 | 403.09 | **1,230.26** | 154.87 | **54.1%** (59) |
| **Bronx** | 98 | 404.36 | 402.52 | 395.85 | **1,202.72** | 150.39 | **54.1%** (53) |
| **Citywide** | **375** | **432.94** | **424.50** | **418.46** | **1,275.91** | **194.90** | **41.1%** (154) |

* **Stand-Out Schools:** Only **10 of 375 schools (2.7%)** meet the 80% math benchmark ($\ge 640$). **Stuyvesant High School** leads every section and the combined score (**2,144 of 2,400**), 103 points ahead of second place.
* **Within-Borough Gaps Exceed Between-Borough Gaps:** Manhattan has the widest internal spread (std. dev. **230.29**; a **1,139-point** gap between its highest and lowest schools). Even within the **69 shared school buildings** (housing 211 schools), co-located schools differ by a median of **136 points** and up to **697 points** (`K049` in Brooklyn).
* **Test Participation Association:** `percent_tested` shows a moderate positive correlation with combined SAT score (**$r = 0.60$** across 355 schools). The top participation quartile ($\ge 79.6\%$ tested) averages **1,472.5** vs. **1,166.0** for the bottom quartile ($\le 50.95\%$)-a **+306.6-point** difference.
* **Concentrated Support Needs:** **191 schools (50.9%)** score below 400 in at least one section, with **71% (136 schools)** located in Brooklyn and the Bronx. **Writing** is the weakest section citywide (418.46 average) and the lowest-scoring section in **9 of the 10 lowest-scoring schools**.

### Testing the Team's Three Beliefs
1. *"Strong schools are concentrated in a few boroughs"* → **Partly supported.** Manhattan holds 4 of the top 10 combined-score schools, but all five boroughs are represented in the top 10.
2. *"The highest-scoring boroughs are also the most consistent"* → **Not supported.** High-averaging Manhattan (230.29) and Staten Island (222.30) have the widest standard deviations, whereas the Bronx (150.39) and Brooklyn (154.87) are the most tightly clustered.
3. *"Schools where more students take the test tend to score higher"* → **Supported as an association ($r = 0.60$)**, though school-level data cannot prove whether higher participation causes higher scores.

---

## 🎯 Metric to Monitor & Recommendations

### Primary Metric: **Support-Need Rate**
> $$\text{Support-Need Rate (\%)} = \frac{\text{Schools in Borough with Combined SAT} < 1,200}{\text{Total Schools in Borough with Results}} \times 100$$
* **Starting Baseline:** **41.1% citywide** (154 of 375 schools), led by the **Bronx (54.1%)** and **Brooklyn (54.1%)**.
* **Governance:** Track yearly alongside borough median score and participation coverage, with a **+5 percentage point** review trigger.

### Strategic Next Steps
1. **Target Writing & Test Preparation First:** Prioritise the **154 schools below 1,200** (starting with the 32 below 1,100 and the 10 lowest-scoring schools), focusing heavily on Writing.
2. **Weight Funding Toward Brooklyn & the Bronx:** Direct the largest share of tutoring resources to Brooklyn and the Bronx, where **54.1%** of schools fall below 1,200.
3. **Pilot Participation Initiatives Carefully:** Test participation drives in low-testing schools (especially the Bronx, which holds 38 of 89 bottom-quartile schools) using a comparison group before scaling.
4. **Audit High-Gap Shared Buildings:** Review the **11 shared buildings** with >300-point internal gaps to evaluate whether cross-school best-practice sharing improves outcomes.
5. **Close Key Data Gaps:** Collect student test-taker counts, school year, admissions type, and English-learner enrolment, and follow up on the 20 missing `percent_tested` records.

---

## 📁 Repository Structure
* `src/nyc_sat_analysis.py` - Standalone Python (`pandas`/`numpy`) script reproducing all data validation checks, summary statistics, correlations, and Support-Need Rate calculations.
* `reports/NYC_Public_Schools_SAT_Report.pdf` - Full 27-page technical report with methodology, charts, shared-building appendix, and Python appendix.
* `presentation/NYC_Public_Schools_SAT_Presentation.pdf` - 10-slide executive presentation for the Education Policy & Research Team.
