import os
os.environ['MODIN_ENGINE'] = 'dask'

import time
import numpy as np
import pandas as pd
import modin.pandas as mpd

n = 3000000
dannye = {
    'id': np.arange(n),
    'category': np.random.choice(['A', 'B', 'C', 'D'], n),
    'value': np.random.rand(n)
}


def operaciya(df):
    return df[df['value'] > 0.5].groupby('category')['value'].mean()


def vypolnit(biblioteka):
    nachalo = time.perf_counter()
    df = biblioteka.DataFrame(dannye)
    rezultat = operaciya(df)
    return rezultat, time.perf_counter() - nachalo


mpd.DataFrame({'a': [1]})

for nazvanie, biblioteka in [('pandas', pd), ('Modin', mpd)]:
    rezultat, vremya = vypolnit(biblioteka)
    print(nazvanie, round(vremya, 3), 'сек')
    print(rezultat)
    print()

print('8.3 Чтение большого файла через Modin')
nachalo = time.perf_counter()
bolshoy = mpd.read_parquet('big.parquet')
print(operaciya(bolshoy))
print(round(time.perf_counter() - nachalo, 3), 'сек')
