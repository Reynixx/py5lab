import numpy as np
import pandas as pd
import dask.dataframe as dd
from obshee import izmerit, pokazat_zamer

fail = 'big.parquet'


def sozdat_fail():
    n = 5000000
    df = pd.DataFrame({
        'id': np.arange(n),
        'category': np.random.choice(['A', 'B', 'C', 'D'], n),
        'value': np.random.rand(n)
    })
    df.to_parquet(fail)


def operaciya(df):
    return df[df['value'] > 0.5].groupby('category')['value'].mean()


def v_pandas():
    return operaciya(pd.read_parquet(fail))


def postroit_dask():
    ddf = dd.read_parquet(fail).repartition(npartitions=8)
    return operaciya(ddf)


def v_dask():
    return postroit_dask().compute()


sozdat_fail()

lenivyy = postroit_dask()
print('Партиций:', lenivyy.npartitions)
print('Ленивый результат:', lenivyy)

for nazvanie, funkciya in [('pandas', v_pandas), ('Dask', v_dask)]:
    rezultat, vremya, pamyat = izmerit(funkciya)
    print(rezultat)
    pokazat_zamer(nazvanie, vremya)
    print()
