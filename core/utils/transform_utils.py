import pandas as pd

# -------------------------
# Cast column types safely
# -------------------------
def cast_column_types(df: pd.DataFrame, column_types: dict) -> pd.DataFrame:
    """
    Cast columns of a DataFrame to specified types.
    Args:
        df (pd.DataFrame): Input dataframe
        column_types (dict): dict of column_name -> type
    Returns:
        pd.DataFrame: DataFrame with columns casted
    """
    for col, col_type in column_types.items():
        if col in df.columns:
            try:
                df[col] = df[col].astype(col_type)
            except Exception as e:
                print(f"Warning: Could not cast column '{col}' to {col_type}. Error: {e}")
    return df


# -------------------------
# Generate surrogate key
# -------------------------
def generate_surrogate_key(df: pd.DataFrame, key_name: str) -> pd.DataFrame:
    """
    Add an auto-increment surrogate key column to a DataFrame.
    Args:
        df (pd.DataFrame): Input DataFrame
        key_name (str): Name of the surrogate key column
    Returns:
        pd.DataFrame: DataFrame with new surrogate key column
    """
    if key_name not in df.columns:
        df[key_name] = pd.RangeIndex(start=1, stop=len(df) + 1, step=1)
    return df


# -------------------------
# Align column types for merge
# -------------------------
def align_column_types(fact_df, dim_df, fact_keys, dim_keys):
    for fk, dk in zip(fact_keys, dim_keys):
        if fk in fact_df.columns and dk in dim_df.columns:
            if fact_df[fk].dtype != dim_df[dk].dtype:
                fact_df[fk] = fact_df[fk].astype(dim_df[dk].dtype)
    return fact_df
