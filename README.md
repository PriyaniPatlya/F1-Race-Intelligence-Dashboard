# 🏎️ Formula 1 Race Intelligence Dashboard

An end-to-end Business Intelligence and Motorsport Analytics project analyzing 29 circuit, 10 constructors, 17 seasons, and 6,464 race outcomes using Tableau Public and a 5-table relational Formula 1 dataset.

---

## 🔗 Live Interactive Demo
Interactive Tableau Dashboard: https://public.tableau.com/views/f1_17960695688930/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link
Interactive 7-Point Story:View F1 Race Intelligence Executive Story on Tableau https://public.tableau.com/views/f1_17960695688930/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

---

## 📊 Executive KPIs & Highlights
| Metric | Value | Description |
| :--- | :--- | :--- |
| **Competing Teams** | 10 | Distinct Formula 1 constructors analyzed |
| **Seasons in Play** | 17 | Distinct championship seasons covered |
| **Race Outcomes Logged** | 6,464 | Granular driver-race classification records |
| **Circuits Showcased** | 29 | Global Grand Prix circuits across 24 countries |

---

## 🗂️ Dataset Architecture (`F1 Racing Project Dataset.xlsx`)
The project models **5 relational sheets** connected in Tableau's logical layer:
1. **`race_results` (6,464 rows):** Primary fact table logging grid positions, finish positions, points, DNF reasons, weather, pit stop counts, and tire strategies.
2. **`circuits` (29 rows):** Master dimension table covering track type (`21` Permanent, `5` Street, `3` Street/Park), lap distance (`3.337 km` Monaco to `7.004 km` Spa), direction, and altitude (`2,240 m` Mexico City peak).
3. **`championship_standings` (30 rows):** Season driver & team championship points, wins, podiums, and pole positions.
4. **`lap_intelligence`:** Lap-by-lap sector times, speed traps, fuel load, and tire compound usage (`36.16%` Hard, `34.52%` Soft, `21.74%` Medium, `7.58%` Intermediate).
5. **`qualifying_results` (300 rows):** Q1, Q2, and Q3 qualifying lap times and grid classifications.

---

## 🛠️ Data Preparation & Cleaning (Tableau)
- **DNF & Position Null Handling:** Replaced `NULL` finish positions and positions gained for retired cars with `0` using `IFNULL([Finish Position], 0)` and `IFNULL([Positions Gained], 0)`.
- **Categorical Aliasing:** Mapped `NULL` values in `Dnf Reason` to `"Finished"` to separate completed races from mechanical, engine, and brake retirements.
- **Gap Normalization:** Applied `IFNULL([Gap To Leader S], 0)` for consistent race delta aggregations.

---

## 📁 Repository Structure
```text
F1-Race-Intelligence-Dashboard/
├── README.md                              # Project documentation & live demo links
├── app.py                                 # Companion Python/Streamlit interactive dashboard template
├── data/
│   └── F1_Racing_Project_Dataset.xlsx     # 5-sheet relational F1 dataset
├── tableau/
│   └── F1_RACING_PROJECT.twbx             # Packaged Tableau workbook & 7-point story
├── report/
│   └── Formula_1_Race_Intelligence_Report.pdf  # Full written analysis & audit report
└── visuals/
    ├── dashboard_preview.png              # Dark-themed Executive Dashboard export
    └── story_preview.png                  # 7-point Tableau Story export
```

---

## 🚀 How to Run the Companion Python Template
https://docs.google.com/document/d/1Mh-EOjOmlPthnUvGpJTwakIv2uXIcRF5/edit?usp=sharing&ouid=103332226319315270569&rtpof=true&sd=true
https://docs.google.com/document/d/1Mh-EOjOmlPthnUvGpJTwakIv2uXIcRF5/edit?usp=drivesdk&ouid=117523128833269397040&rtpof=true&sd=true

If you want to run the lightweight Python/Streamlit version locally alongside Tableau:
```bash
pip install streamlit pandas plotly openpyxl
streamlit run app.py
```
