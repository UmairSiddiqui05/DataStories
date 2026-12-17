# Data Visualization Portfolio

A collection of data stories built in Tableau and Python. Each one starts with a question, uses a chart chosen for the data type, and puts the takeaway in the title.

| Project | Question | Tools |
|---|---|---|
| [Manhattan Dog Licenses](#manhattan-dog-licenses) | Do wealthier neighborhoods own more dogs, and different breeds? | Tableau, data joins |
| [Student Loan Map Redesign](#student-loan-map-redesign) | How can a misleading published map be redesigned? | Tableau, tile maps, slope charts |
| [Disney Box Office](#disney-box-office) | Which genres and ratings actually earn the most? | Tableau, dual-axis charts |
| [Broadway Grosses](#broadway-grosses) | What drives a show's weekly gross? | Tableau |
| [Face Analysis Algorithm Audit](#face-analysis-algorithm-audit) | Does a face-analysis algorithm perform worse for some groups? | Python, pandas, matplotlib |

See also: **[nyc-street-safety-dashboards](https://github.com/UmairSiddiqui05/nyc-street-safety-dashboards)**, a full Tableau story on NYC traffic safety, speed cameras and congestion pricing.

---

## Manhattan Dog Licenses

Joins NYC's dog licensing records with ZIP-code income and population data.

- **Wealthier ZIP codes license more dogs per resident**, plotted as licensed dogs per 1,000 residents against median household income (log scale).
- **Breed preferences differ by income.** The highest- and lowest-income ZIP codes compared on the 8 most common breeds.
- A dashboard of the top 10 breeds in the East Village/Gramercy, Chelsea and Washington Heights.

| | | |
|---|---|---|
| ![](manhattan-dog-licenses/images/1_Favorite_Breeds_by_ZIP.png) | ![](manhattan-dog-licenses/images/2_Richest_vs_Poorest_ZIP.png) | ![](manhattan-dog-licenses/images/3_Income_vs_Dog_Ownership.png) |

Files: `Manhattan_Dog_Licenses.twbx`, `nyc_dog_licenses_manhattan_subset_10-28.csv`, `nyc_manhattan_borough_zip_codes.csv` · Source: NYC Open Data, Dog Licensing Dataset.

## Student Loan Map Redesign

A critique and redesign of a widely shared map of the top federal student loan originator in each state. The original choropleth let land area decide what you see: Alaska and Montana dominated while New Jersey and the Northeast nearly disappeared. It also showed only about half a year of data.

The redesign, built step by step:
1. **Strip the clutter.** Remove the logos and dollar bins, and color by school type.
2. **Tile grid map.** Every state gets an equal square.
3. **Ranked bars.** Public universities lead 32 states, but only Penn State makes the top ten.
4. **Half-year gap.** With the full 2020–21 award year, every leader originated more, and 9 states have a different leader.
5. **Rank-shift slope chart.** Ranked by total dollars, online universities lead. Ranked per borrower, graduate health schools lead.

Files: `Student_Loan_Map_Redesign.twbx` (dashboard: *Redesign Overview*) · Source: U.S. Department of Education, Federal Student Aid.

## Disney Box Office

Disney films from 1937 to 2016 (domestic gross, not inflation-adjusted).

- **Adventure and action films out-earn every other genre.**
- **PG-13 adventure films earn the most, and R-rated films rarely pay off.** A genre × rating heatmap shows the median gross and film count in each cell.
- **Disney shifted to fewer, bigger films.** Releases peaked at 32 in 1995 and fell to 10–14 a year after 2011, while gross per film climbed.

| | | |
|---|---|---|
| ![](disney-box-office/images/Avg_Gross_by_Genre.png) | ![](disney-box-office/images/Genre_x_Rating.png) | ![](disney-box-office/images/Releases_vs_Gross_Over_Time.png) |

Files: `Disney_Box_Office.twbx`, `disney_movies_1937-2016.csv` · Source: [Kaggle, Disney Movies 1937–2016](https://www.kaggle.com/datasets/rashikrahmanpritom/disney-movies-19372016-total-gross).

## Broadway Grosses

One week of Broadway grosses (week ending February 2, 2025), plus a three-week trend from Playbill.

- Musicals brought in about **74% of the week's total gross**.
- Plays averaged slightly higher ticket prices than musicals, driven by one outlier (*All In*, at $268.69).
- Tests whether bigger theaters bring in more (seats vs. gross), and how average ticket price relates to capacity.

| | | |
|---|---|---|
| ![](broadway-grosses/images/Gross_Share_by_Type.png) | ![](broadway-grosses/images/Theater_Size_vs_Gross.png) | ![](broadway-grosses/images/Avg_Ticket_vs_Capacity.png) |

Files: `Broadway_Grosses.twbx`, `broadway_grosses_2-2-25.csv`.

## Face Analysis Algorithm Audit

A small audit of a face-analysis tool. Ninety faces with known age, gender and race were run through the detector, and each detected age, gender and race was recorded alongside a result-quality rating. `visualization.py` builds race × age heatmaps of the mean result quality, split by gender, to show where the algorithm does worse.

```bash
pip install pandas matplotlib numpy
cd face-analysis-algorithm-audit && python visualization.py
```

---

**To open the Tableau workbooks:** download any `.twbx` file and open it in Tableau Desktop or the free Tableau Reader. Each packaged workbook includes its data.
