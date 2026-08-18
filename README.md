#  Automated Global Banking Data ETL Pipeline

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-green?style=for-the-badge)](https://www.crummy.com/software/BeautifulSoup/)

An end-to-end Data Engineering pipeline built in Python to extract, transform, and load (ETL) financial market data regarding the top 10 largest banks in the world by Market Capitalization.

---

## Project Architecture & Workflow

```text
[ Web Scraping ] ──> [ Extract ] ──> [ Transform ] ──> [ Load (CSV & SQL) ] ──> [ SQL Analysis ]
  Wikipedia HTML       Pandas DF        Currency Conv.    Largest_banks_data.csv    SQLite Database
                       Cleaning         Rounding (GBP/EUR/INR)  Banks.db            Analytical Queries
```

1. **Extraction:** Web scrapes target bank information (Name, Market Cap in USD Billions) using `BeautifulSoup` & `requests`.
2. **Transformation:** Converts Market Capitalization to GBP, EUR, and INR currencies based on live exchange rates, rounding results to 2 decimal places.
3. **Loading:** Saves transformed structured data into both a flat `.csv` file and an SQLite database table (`Largest_banks`).
4. **Logging & Auditing:** Tracks execution progress with precise timestamps via an automated logging framework.

---

## Project Structure

```text
├── data/              # Processed CSV outputs & raw data sources
├── src/               # Modularized ETL pipeline source code
│   ├── extract.py     # Web scraping implementation
│   ├── transform.py   # Multi-currency conversion logic
│   ├── load.py        # Database and CSV persistence modules
│   └── utils.py       # Timestamped logging framework
├── main.py            # Central pipeline execution controller
├── requirements.txt   # Python environment dependencies
└── README.md          # Project documentation
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- `pip` package manager

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/tu-usuario/bank-data-etl-pipeline.git](https://github.com/tu-usuario/bank-data-etl-pipeline.git)
   cd bank-data-etl-pipeline
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the ETL Pipeline:**
   ```bash
   python main.py
   ```

---

## Sample SQL Query Output

Upon completion, the pipeline executes automated analytical queries against the SQLite database:

```sql
-- Average Market Capitalization in GBP
SELECT AVG(MC_GBP_Billion) FROM Largest_banks;
```

**Output:**
| AVG(MC_GBP_Billion) |
| :------------------ |
| `151.99`            |

---

## Key Technical Features
- **Defensive Design:** Implements default parameter fallbacks (`table_attribs=None`) for robust execution.
- **Audit Trails:** Logs every pipeline phase transition into `code_log.txt` with formatted timestamps (`%Y-%m-%m-%H:%M:%S`).
- **Data Sanitization:** Cleans string-formatted currency entries and casts data types to native `float` primitives.
