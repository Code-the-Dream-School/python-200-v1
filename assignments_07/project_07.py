import json
from dotenv import load_dotenv
from openai import OpenAI
import os
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import pearsonr
# smolagents imports
from smolagents import ToolCallingAgent, OpenAIServerModel, tool
from smolagents import CodeAgent

if load_dotenv():
    print('Successfully loaded environment variables from .env')
else:
    print('Warning: could not load environment variables from .env')

client = OpenAI()
print('OpenAI client created.')


DATA_DIR = Path("assignments_07/happiness_project")

# Task 1: Define Your Tools

df = None
@tool
def load_happiness_data() -> dict:
    """Load the World Happiness dataset into memory.
    Returns:
            A dict include dataframe's shape and columns.
    """
    COLUMN_NAMES = {
    "Country": "country",
    "Regional indicator": "region",
    "Happiness score": "happiness_score",
    "Ladder score": "happiness_score",   # the 2024 file uses this name
    "GDP per capita": "gdp_per_capita",
}

    frames = []
    for path in sorted(DATA_DIR.glob("world_happiness_*.csv")):
        year_df = pd.read_csv(path, sep=";", decimal=",")
        year_df = year_df.rename(columns=COLUMN_NAMES)
        year_df["year"] = int(path.stem.split("_")[-1])   # "world_happiness_2020" -> 2020
        frames.append(year_df)
    global df
    df = pd.concat(frames, ignore_index=True)
    # Return a dict with "shape" and "columns".
    return {"shape": df.shape, "columns": df.columns}
result = load_happiness_data()
print(result)
# Tool 2: summarize_column
@tool
def summarize_column(column: str) -> dict:
    """Return descriptive statistics for a single column in the loaded dataset.
    Args:
        column: column name
    Returns"
        A dict of summary statistics (from pandas.describe), or an error dict.
    """
    #Return df[column].describe().to_dict(). Return {"error": "..."} if no data is loaded or the column is not found.
    if df is None:
        return {
            "error": (
                "No CSV is loaded yet. First load one from resources/. "
            )
        }
    if column not in df.columns:
        return {"error": f"'{column}' is not a column. Options: {df.columns.tolist()}"}

    s = df[column]
    summary = s.describe().to_dict()

    cleaned = {}
    for key, value in summary.items():
        if isinstance(value, (int, float)):
            cleaned[key] = round(value, 3)
        else:
            cleaned[key] = value

    return cleaned
result2 = summarize_column('country')
print(result2)
#Tool 3: compute_correlation 
# Use scipy.stats.pearsonr. Return a dict with "col1", "col2", "pearson_r", and "p_value" 
# (rounded to 4 decimal places). Return {"error": "..."} on bad input.
@tool
def compute_correlation(col1: str, col2: str) -> dict:
    """Compute the Pearson correlation coefficient and p-value between two numeric columns.
    Args:
        col1: The name of the first column to compare.
        col2: The name of the second column to compare.
        Returns:
            a dict includes col1 name, col2 name, the two columns' correlation coefficient and p-value.
    """
    # 1. check if data is loaded.
    if df is None:
            return {
                "error": (
                    "No CSV is loaded yet. First load one from resources/. "
                )
            }
    # 2. Check that required columns exist in `df`
    missing_cols = [c for c in (col1, col2) if c not in df.columns]
    if missing_cols:
        return {"error": f"Column(s) not found in dataset: {missing_cols}"}

    # 3. Check that both columns are numeric
    if not (pd.api.types.is_numeric_dtype(df[col1]) and pd.api.types.is_numeric_dtype(df[col2])):
        return {"error": "Both columns must be numeric to compute correlation."}

    # 4. Drop missing rows and ensure enough data points remain
    clean_df = df[[col1, col2]].dropna()
    if len(clean_df) < 2:
        return {"error": "Need at least 2 non-null rows to compute correlation."}

    
    r, p_value = pearsonr(df[col1], df[col2])
    clean_df = df[[col1, col2]].dropna()
    r, p_value = pearsonr(clean_df[col1], clean_df[col2])

    return{
        "col1": col1,
        "col2": col2,
        "pearson_r": round(float(r), 4),
        "p_value": round(float(p_value), 4)
        }

#Tool 4: get_top_n_countries
# Filter df to the given year, sort by column in descending order, 
# and return the top n rows as a list of dicts (each dict has "country" and the requested column value). 
# Return {"error": "..."} on bad input.
@tool
def get_top_n_countries(column: str, year: int, n: int = 5) -> dict:
    """Return the top N countries ranked by a given column for a specific year.
    Args:
        column: the given column name.
        year: the specific year between 2015 an 2024.
        n: the number of the top ranked countries, default 5.
    Returns:
        the top n rows as a list of dicts (each dict has "country" and the requested column value).
    """

    # 1. check if data is loaded.
    if df is None:
        return {
            "error": (
                "No CSV is loaded yet. First load one from resources/. "
            )
        }
    # 2. Check that required columns exist in `df`
    if not column:
        return {"error": f"Column(s) not found in dataset: {column}"}

    
    filter_df = df.loc[df["year"]==year, ["country", column]].sort_values(by=column, ascending=False)
    return filter_df.head(n).to_dict(orient='records')

result3 = get_top_n_countries('happiness_score', 2020)
print(result3)


# Task 2: Build the Agent


model = OpenAIServerModel(api_key=os.environ["OPENAI_API_KEY"], model_id="gpt-4o-mini")

SYSTEM_PROMPT = """
You are a data analyst assistant for the World Happiness dataset.
Use the available tools for loading data, summarizing columns, computing correlations,
and ranking countries. Write Python code directly only when the tools are not sufficient
(for example, when creating custom plots or computing something the tools don't cover).
Be concise and student-friendly in your responses.
"""

agent = CodeAgent(
    tools=[load_happiness_data, summarize_column, compute_correlation, get_top_n_countries],
    model=model,
    instructions=SYSTEM_PROMPT,
    additional_authorized_imports=["pandas", "matplotlib.pyplot", "scipy.stats"],
    max_steps=8,
)


# Task 3: Run Guided Queries
if __name__ == "__main__":

    queries = [
        "Load the happiness data and tell me its shape and column names.",
        "Summarize the happiness_score column.",
        "What is the correlation between gdp_per_capita and happiness_score? Is it statistically significant?",
        "Show me the top 5 happiest countries in 2020.",
        "Plot happiness_score over the years as a line chart, with one line per region. Save the plot to assignments_07/outputs/happiness_by_region.png.",
    ]

    for query in queries:
        print(f"\n--- Query: {query} ---")
        response = agent.run(query, reset=False)
        print(response)


    # Task 4: Your Own Questions

    # My query 1
    my_query_1 = "What is the correlation between Healthy life expectancy and happiness_score? Is it statistically significant?"   # replace with your question
    response_1 = agent.run(my_query_1, reset=False)
    print(response_1)
    # Comment: Did this trigger tool use, code generation, or both?
    # It triggered tool compute_correlation.
    # My query 2
    my_query_2 = "show visulization about which colums have the most positive influence on higher happiness_score, and summarize what's the top two factors for Higher happiness"   # replace with your question
    response_2 = agent.run(my_query_2, reset=False)
    print(response_2)
# Comment: Did this trigger tool use, code generation, or both?
# this query triggered code generation and made a bar plot.


# Task 5: Reflection
# --- Reflection ---
#
# 1. In Query 3, how did the agent report the correlation? The `compute_correlation` tool
#    returns both a Pearson r and a p-value — did the agent compute and communicate the
#    result sensibly (for example, describing the strength and direction of the
#    relationship, and noting how confident we can be in it)?
# A: The agent reported the correlation by running the compute_correlation` tool. It simply gave the result from the function and answered the question(Is it statistically significant?).
# 2. Did any of the agent's responses surprise you — either by being more capable than
#    you expected, or less? Describe one specific example.
# A: When I was asking it compute the most positive factors on happiness_score, it did an amazing job by calculating the correlation coeffient and showing the result with a bar plot. So it's definitely capable than I expected.
# 3. What one additional tool would make this agent meaningfully more useful?
#    Describe what it would do and what kind of question it would help the agent answer.
#    (You do not need to implement it.)
# A: Additional helpful tool: `summarize_filtered_column` (or `group_summary`)
# - What it would do: Filter the loaded DataFrame (`df`) by a column/condition or group
#   by a categorical column and compute summary stats (mean, median, min, max, count)
#   on a target numeric column, returning {"error": "..."} on invalid inputs/columns.
# - Questions it helps answer: Questions about subsets or groups in the data, such as
#   "What is the average of column X for category Y?" or "How do summary stats compare
#   across different groups in the dataset?"