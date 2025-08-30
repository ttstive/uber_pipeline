#%%
import kagglehub
from kagglehub import KaggleDatasetAdapter
#%%
df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "yashdevladdha/uber-ride-analytics-dashboard",
  file_path,
  # Provide any additional arguments like 
  # sql_query or pandas_kwargs. See the 
  # documenation for more information:
  # https://github.com/Kaggle/kagglehub/blob/main/README.md#kaggledatasetadapterpandas
)
#%%
print("First 5 records:", df.head())