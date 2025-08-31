import os

import pandas as pd
from sqlalchemy import create_engine

# if using SQL Authentication (username + password)
# engine = create_engine(
#     "mssql+pyodbc://sa:YourPassword@localhost/YourDatabase?driver=ODBC+Driver+17+for+SQL+Server"
# )

# if using Windows Authentication
engine = create_engine(
    "mssql+pyodbc://@localhost/Option?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

# query with pandas
query = "SELECT * FROM [dbo].[Order];"

# load data into pandas data frame
df = pd.read_sql(query, engine)

# export to csv
output_path = os.getcwd()
df.to_csv(f"{output_path}\Exported Data.csv", index=False)

print(f"Data exported successfully to {output_path}")
