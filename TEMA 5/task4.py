import random
import string
import numpy as np
import pandas as pd
from obshee import pamyat_mb


def sluchaynaya_stroka():
    if random.random() < 0.15:
        return None
    dlina = random.randint(20, 50)
    return ''.join(random.choices(string.ascii_letters, k=dlina))


def pokazat_info(nazvanie, df):
    print(nazvanie)
    print(df.dtypes)
    print('Память:', round(pamyat_mb(df), 2), 'МБ')
    print()


n = 200000
df = pd.DataFrame({
    'id': np.arange(n),
    'category': np.random.choice(['A', 'B', 'C', 'D'], n),
    'description': [sluchaynaya_stroka() for i in range(n)],
    'value': np.random.rand(n)
})
df.to_csv('lab_data.csv', index=False)

pokazat_info('Стандартно', pd.read_csv('lab_data.csv'))
pokazat_info('PyArrow', pd.read_csv('lab_data.csv', dtype_backend='pyarrow'))
