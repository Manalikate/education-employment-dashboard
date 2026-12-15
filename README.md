
# Education and Employment in the United States

## Project Overview

This project looks at the relationship between education
and unemployment in the United States.

The goal is to compare unemployment rates across different
education levels and see how they have changed over time.

I created an interactive dashboard using Streamlit and Plotly.
The data comes from the U.S. Bureau of Labor Statistics (BLS).

## Data

The project uses monthly BLS data starting from January 2022.

The six indicators included are:

- Total nonfarm employment
- National unemployment rate
- Unemployment rate for people with less than a high school diploma
- Unemployment rate for high school graduates
- Unemployment rate for people with some college education
- Unemployment rate for people with a bachelor's degree or higher

The education-specific unemployment rates are for adults
aged 25 and older.

## Tools Used

- Python
- Pandas
- Requests
- Plotly
- Streamlit
- GitHub Actions
- BLS Public API

## Dashboard Features

The dashboard includes:

- A summary of national unemployment
- Total nonfarm employment
- Unemployment trends by education level
- Bar charts comparing education groups
- The unemployment gap between people with less than a
  high school diploma and those with a bachelor's degree or higher
- Interactive date and education filters

## Data Collection and Updates

The data is collected using the BLS Public API.

The collect_data.py script downloads the data, organizes it,
removes duplicate observations, and saves it in a CSV file.

GitHub Actions checks for new data during the first 20 days
of each month. When new observations or revisions are found,
the CSV file is updated in the GitHub repository.

The dashboard uses the saved CSV file instead of downloading
data from the API every time someone visits the website.

## How to Run the Project

1. Download or clone this GitHub repository.
2. Install the required libraries:

   pip install -r requirements.txt

3. Collect or update the BLS data:

   python collect_data.py

4. Start the Streamlit dashboard:

   streamlit run app.py

The dashboard will open in a web browser.

## Project Files

- app.py: Streamlit dashboard
- collect_data.py: Collects and processes BLS data
- requirements.txt: Required Python libraries
- data/employment_data.csv: Cleaned monthly dataset
- .github/workflows/update_data.yml: Automatic data updates

## Dashboard Link

https://education-employment-dashboard-x86mfqkbqpkzr56yd5fvpq.streamlit.app/

## Data Source

U.S. Bureau of Labor Statistics

https://www.bls.gov/

https://www.bls.gov/developers/

## Limitations

The dashboard shows differences in unemployment rates
between education groups. However, these differences do
not necessarily mean that education alone causes better
employment outcomes. Other factors may also affect
unemployment rates.
