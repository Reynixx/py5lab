import pandas as pd
import pyarrow as pa

tip_stroki = pd.ArrowDtype(pa.string())

chisla = pd.Series([1, None, 3, None, 5], dtype='int64[pyarrow]')
print(chisla)

stroki_1 = pd.Series(['a', None, 'b'], dtype=tip_stroki)
stroki_2 = pd.Series(['a', None, 'b'], dtype='string[pyarrow]')
print(stroki_1.dtype, '|', stroki_2.dtype)
print('Типы одинаковые:', stroki_1.dtype == stroki_2.dtype)

df = pd.DataFrame({
    'id': pd.Series([1, 2, None, 4], dtype='int64[pyarrow]'),
    'name': pd.Series(['a', 'b', None, 'd'], dtype=tip_stroki)
})
df.to_parquet('test.parquet')

print(pd.read_parquet('test.parquet', dtype_backend='pyarrow').dtypes)

obratno = pd.read_parquet('test.parquet')
print(obratno.dtypes)
print('Типы сохранились:', (obratno.dtypes == df.dtypes).all())
