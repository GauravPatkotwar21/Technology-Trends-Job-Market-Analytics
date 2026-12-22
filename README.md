# 📊 Technology Trends & Job Market Analysis

An end-to-end data analytics project transforming **9,462 clean developer survey records** into an interactive **Power BI dashboard** using **Python**, **Excel/Power Query**, **DAX**, and **AI tools**—highlighting a **$59,476** median pay benchmark, **45.4%** remote share, and surging demand for **Go, Python, Rust, and PostgreSQL**.

---

## 📌 Project Overview
This project explores global developer technology adoption, future upskilling intent, work-location preferences, and normalized annual compensation trends across multiple age cohorts.

- **Dataset:** 9,462 verified, duplicate-free, null-free developer records (`19–56` years age range)
- **Goal:** Compare current vs. desired programming languages and databases, quantify remote/hybrid work distribution, and establish realistic salary benchmarks
- **Deliverables:** Python data pipeline, cleaned Excel dataset, 16:9 dark-theme Power BI dashboard, and a 12-slide executive PPT report

---

## 🛠️ Tech Stack & Workflow
- **Python (`BeautifulSoup`, `requests`, `pandas`, `numpy`):** Web scraping language salaries, REST API job-posting ingestion, duplicate removal, mode imputation (`WorkLoc`), and compensation normalization (Yearly, Monthly ×12, Weekly ×52)
- **Excel & Power Query:** Loaded 9,462 clean records and split semicolon-delimited multi-select fields (`Languages` & `Databases`) into 4 bridge tables
- **Power BI & DAX:** Built a star-schema data model linked on `Respondent_ID` (`*:1`, cross-filter: `Both`), dedicated `_Measures` table, `Age_Group` `SWITCH` binning, 3 slicers, 5 KPI cards, and 6 interactive visuals
- **AI Tools:** Assisted in Python/DAX debugging, star-schema validation, dark-navy tech background design, visual hierarchy polish, and executive storytelling

---

## 🎯 Key Performance Indicators (KPIs)

| Metric | Value | Details |
| :--- | :---: | :--- |
| **Total Respondents** | **9,462** | 0 duplicates, 0 missing values |
| **Median Annual Pay** | **$59,476** | Normalized USD compensation |
| **Mean Annual Pay** | **$100,557** | Right-skewed by senior high earners |
| **Median Age** | **30 Years** | Range: 19–56 years |
| **Remote (Home) Share** | **45.4%** | 4,293 developers (vs. 44.8% Office, 9.8% Other) |

---

## 📈 Dashboard Preview
![Power BI Dashboard](images/dashboard_preview.png)

*(Tip: Replace `images/dashboard_preview.png` with your actual exported Power BI screenshot filename.)*

---

## 💡 Key Insights & Recommendations
- **Language Shift:** `SQL` (2,434) and `Python` (2,432) lead current usage, while `Go` (3,991), `Python` (3,976), and `Rust` (3,964) dominate desired skills for next year → *Prioritize upskilling tracks in Go, Python, and Rust.*
- **Database Modernization:** `MS SQL Server` (2,428) and `PostgreSQL` (2,410) lead today, while next-year demand surges for `PostgreSQL` (3,576) and `MongoDB` (3,564) → *Plan migration readiness for open-source & NoSQL stacks.*
- **Flexible Work Standard:** Remote/Home (`45.4%`) slightly edges out Office (`44.8%`) → *Maintain hybrid-first hiring policies to stay competitive.*
- **Fair Pay Benchmarking:** Median pay ($56.4K–$60.6K across age groups, peaking at **$60,619** in `35–39`) avoids distortion from the $100,557 mean → *Use median pay for compensation bands.*

---

## 📁 Repository Structure
```text
Technology-Trends-Job-Market-Analytics/
├── data/           # Cleaned Excel dataset (Tech_trends&job_market_analysis.xlsx)
├── images/         # Power BI dashboard screenshots (PNG)
├── powerbi/        # Power BI report (.pbix)
├── presentation/   # 12-slide executive PPT report (.pptx)
├── python/         # Scraping, wrangling & automation scripts (.py)
├── .gitignore      # Git exclusion rules
└── README.md       # Project documentation
