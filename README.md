# Project ADOPT | First-game experience and player retention

**Where do players get stuck, and what should the product team test first?**

I analyzed 5.7 million events from 15,175 players in Google's 2018 Flood-It! sample. The largest drop came between starting a game and recording a win. Of the 3,472 players who started in the first 24 hours, **1,098 had no subsequent win recorded in the same mode**.

[Executive memo](deliverables/Executive_Memo.pdf) · [Full report](deliverables/Consulting_Report.pdf) · [Leadership slides](deliverables/Leadership_Brief.pptx) · [Scenario workbook](deliverables/Intervention_Scenarios.xlsx)

![Of 4,218 eligible players, 3,472 started a game, 2,374 won in the same mode and 2,119 started another game within 24 hours.](portfolio/assets/funnel.png)

## Did players who won come back?

Exactly seven days after their first recorded open, 199 of 3,963 eligible players played again. This group is smaller than the first-day cohort because the data ends before some players reach day seven.

| First 24 hours | Players with day-seven follow-up | Played on day seven | Return rate |
|---|---:|---:|---:|
| Recorded a win after a start in the same mode | 2,230 | 167 | 7.49% |
| No matching win recorded | 1,733 | 32 | 1.85% |

The difference was **5.64 percentage points** (95% confidence interval, 4.38 to 6.93 points). Players who were already more motivated may have been more likely both to win and to return. The comparison cannot establish how much a change to the game would improve retention.

## What I would test first

The event logs show gameplay before the first recorded open for 1,841 of the 4,218 players. They also lack an identifier that ties each attempt to its outcome. A missing win could reflect an abandoned game, a loss or a gap in tracking.

I would first give each attempt an ID and check that starts and outcomes match. If the gap persists and players struggle to understand the first board, I would test an optional example move against the current experience and measure day-seven gameplay. The [experiment plan](docs/Experiments_and_roadmap.md) describes the design and the conditions for stopping the test.

This is an independent case study using historical, obfuscated data. The proposed experiments have yet to run. The workbook estimates possible outcomes under different assumptions.

## Explore the analysis

| Question | Where to look |
|---|---|
| How were players counted? | [Event definitions](docs/KPI_Dictionary.csv), [cohort rules](docs/Methods_and_data.md) and [funnel SQL](dbt_adopt/models/int_funnel.sql) |
| How reliable is the comparison? | [Statistical analysis](notebooks/05_statistical_validation.ipynb), [results](data/aggregates/statistics.csv) and [sensitivity checks](sql/analysis) |
| Where do the numbers come from? | [Data sources](docs/source_register.csv), [data pipeline](docs/Architecture.md), [dbt models](dbt_adopt/models) and [quality checks](docs/QA.md) |
| How can I explore the results? | [Six Jupyter notebooks](notebooks), [Streamlit app](app/streamlit_app.py) and [Power BI setup guide](dashboards/power_bi/README.md) |

## Run with Anaconda and Jupyter Notebook

Download and extract the repository or clone it locally. Open Anaconda Prompt in the project folder. On Windows, run the following commands.

```bat
conda create -n adopt --file locks\conda-win-64.txt
conda activate adopt
python -m pip install -r locks\pip-win-64.txt
python -m pip install --no-deps -e .
python -m ipykernel install --user --name adopt --display-name "Python (ADOPT)"
jupyter notebook
```

Open [00_start_here.ipynb](notebooks/00_start_here.ipynb), select **Python (ADOPT)** and keep `read_results` selected to explore the included [aggregate tables](data/aggregates). Continue through notebooks 01–05. You can also launch Jupyter Notebook from the **adopt** environment in Anaconda Navigator.

To explore the dashboard, open another Anaconda Prompt in the project folder and run these commands.

```bat
conda activate adopt
streamlit run app/streamlit_app.py
```

For an offline overview, open `portfolio/index.html` locally. The [setup guide](docs/Source_and_setup.md) explains how to rebuild the data in DuckDB and run the tests. Raw events and player-level records are excluded from this repository.
