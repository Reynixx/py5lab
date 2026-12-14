import numpy as np
import pandas as pd
import pyarrow as pa
import dask.dataframe as dd
from obshee import izmerit, pokazat_zamer

fail = 'kompleks.parquet'


def sozdat_fail():
    n = 3000000
    df = pd.DataFrame({
        'category': np.random.choice(['A', 'B', 'C', 'D', 'E'], n),
        'region': np.random.choice(['North', 'South', 'West', 'East'], n),
        'amount': np.random.randint(1, 1000, n),
        'value': np.random.rand(n)
    })
    df = df.astype({
        'category': pd.ArrowDtype(pa.string()),
        'region': pd.ArrowDtype(pa.string()),
        'amount': pd.ArrowDtype(pa.int64()),
        'value': pd.ArrowDtype(pa.float64())
    })
    df.to_parquet(fail)


def cepochka(df):
    otfiltrovano = df[(df['value'] > 0.5) & (df['region'] != 'North')]
    return otfiltrovano.groupby('category').agg({'value': 'mean', 'amount': 'sum'})


def klassicheskiy_pandas():
    df = pd.read_parquet(fail, dtype_backend='pyarrow')
    for stolbec in df.columns:
        df[stolbec] = df[stolbec].astype(df[stolbec].dtype.numpy_dtype)
    return cepochka(df)


def pandas_arrow():
    return cepochka(pd.read_parquet(fail, dtype_backend='pyarrow'))


def dask_arrow():
    return cepochka(dd.read_parquet(fail, dtype_backend='pyarrow')).compute()


sozdat_fail()

for nazvanie, funkciya in [('pandas NumPy', klassicheskiy_pandas), ('pandas Arrow', pandas_arrow),
                           ('Dask Arrow', dask_arrow)]:
    rezultat, vremya, pamyat = izmerit(funkciya)
    print(rezultat.sort_index())
    pokazat_zamer(nazvanie, vremya)
    print()
