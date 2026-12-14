from datetime import datetime
import pandas as pd
import pyarrow as pa
from obshee import pamyat_mb


def poluchit_tablicu_arrow():
    return pa.table({
        'id': [1, 2, 3, 4],
        'name': ['Иван', 'Пётр', None, 'Анна'],
        'created': [datetime(2024, 1, 1), datetime(2024, 2, 1), datetime(2024, 3, 1), None],
        'active': [True, False, True, None]
    })


tablica = poluchit_tablicu_arrow()
print(tablica.schema)

obychnyy = tablica.to_pandas()
arrow_df = tablica.to_pandas(types_mapper=pd.ArrowDtype)

print(obychnyy.dtypes)
print(arrow_df.dtypes)
print('Память обычный:', round(pamyat_mb(obychnyy), 5), 'МБ')
print('Память Arrow:', round(pamyat_mb(arrow_df), 5), 'МБ')
