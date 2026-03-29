#  Job Market Analyzer (Python)

A Python project that scrapes job postings and analyzes the demand for technical skills using data analysis and visualization.

---

##  Features

-  Web scraping using BeautifulSoup
-  Data storage in CSV format
-  Keyword analysis using pandas
-  Visualization with matplotlib
-  Insight into in-demand skills

---

##  Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas
* Matplotlib

---

##  Project Structure

```
job-analyzer/
├── src/
│   ├── scraper.py
│   └── analyzer.py
├── data/
├── README.md
├── requirements.txt
└── .gitignore
```

---

##  How to Run

### 1. Clone the repository

```
git clone https://github.com/tristan-com/job-analyzer.git
cd job-analyzer
```

---

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Run the scraper

```
python src/scraper.py
```

---

### 5. Run the analyzer

```
python src/analyzer.py
```

---

##  Example Output

```
 Skill Demand Analysis:

C++: 23
Engineer: 15
Developer: 12
Python: 0

Total Jobs Analyzed: 100
```

---

##  Output

- CSV file with job data
- Generated chart: `skills_chart.png`

---

## Future Improvements

- Scrape real job websites (API or Selenium)
- Add more advanced NLP analysis
- Support multiple job queries
- Build a web dashboard

---

## 📌 Author

Tristan Comtois
