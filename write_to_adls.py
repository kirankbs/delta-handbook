import os
import pandas as pd
from deltalake.writer import write_deltalake 
from dotenv import load_dotenv

load_dotenv()

# Azure ADLS Gen2 configurations
storage_container = os.environ["storage_container"]
storage_account = os.environ["storage_account"]
table_name = os.environ["table_name"]

# Azure SPN credentials
azure_account_tenant_id = os.environ["azure_account_tenant_id"]
azure_service_principle_app_client_id = os.environ["azure_service_principle_app_client_id"]
azure_service_principle_app_client_secret = os.environ["azure_service_principle_app_client_secret"]

delta_path = f"abfs://{storage_container}@{storage_account}.dfs.core.windows.net/{table_name}"

storage_options = {
    "tenant_id": azure_account_tenant_id,
    "client_id": azure_service_principle_app_client_id,
    "client_secret": azure_service_principle_app_client_secret
}

def write_to_delta(dataframe: pd.DataFrame, write_mode: str = "overwrite"):
    write_deltalake(
        table_or_uri=delta_path,
        data=dataframe,
        mode=write_mode,
        storage_options=storage_options
    )

df_create = pd.DataFrame({
    "id": [11, 22],
    "name": ["Alice1", "Bob1"],
    "score": [88.5, 92.0]
})
write_to_delta(df_create,"overwrite")

df_append = pd.DataFrame({
    "id": [33, 44],
    "name": ["Alice2", "Bob2"],
    "score": [89.5, 93.0]
})
write_to_delta(df_append, "append")
