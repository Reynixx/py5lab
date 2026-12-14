import numpy as np
import pandas as pd
import pyarrow as pa
from obshee import izmerit, pamyat_mb, pokazat_zamer

n = 1000000
slova = ['slovo_' + str(i) for i in range(1000)]

dannye = {}
for imya in ['a', 'b', 'c']:
    dannye[imya] = np.random.choice(slova, n)

df_numpy = pd.DataFrame(dannye).astype(object)
df_arrow = df_numpy.astype(pd.ArrowDtype(pa.string()))


def gruppirovka(df):
    return df.groupby(['a', 'b'])['c'].count()


for nazvanie, df in [('NumPy object', df_numpy), ('Arrow', df_arrow)]:
    rezultat, vremya, pamyat = izmerit(gruppirovka, df)
    print(nazvanie, df.dtypes.iloc[0])
    pokazat_zamer('  groupby', vremya, pamyat_mb(df))
