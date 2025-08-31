import os

import pandas as pd
from sqlalchemy import create_engine

# if using SQL Authentication (username + password)
# engine = create_engine(
#     "mssql+pyodbc://sa:mssql123!@#@localhost/Option?driver=ODBC+Driver+17+for+SQL+Server"
# )

# if using Windows Authentication
engine = create_engine(
    "mssql+pyodbc://@localhost/Option?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

query = "SELECT * FROM [dbo].[Order];"

# output_path = os.getcwd()
output_path = "D:\Projects\option-database\Exported Data.csv"

# read and write in chunks
chunksize = 1000  # adjust based on memory
first_chunk = True

for chunk in pd.read_sql(query, engine, chunksize=chunksize):
    # append to csv in chunks
    chunk.to_csv(output_path, mode="a", header=first_chunk, index=False)
    first_chunk = False

print(f"Data exported successfully to {output_path}")
