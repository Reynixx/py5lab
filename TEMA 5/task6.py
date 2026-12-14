import os
import shutil
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.dataset as ds
import pyarrow.parquet as pq

papka = 'sales_parquet'
n = 300000

nachalo = pd.Timestamp('2023-01-01')
dni = pd.to_timedelta(np.random.randint(0, 731, n), unit='D')
nomera = np.random.randint(1, 5000, n)

df = pd.DataFrame({
    'order_id': np.arange(n),
    'region': np.random.choice(['North', 'South', 'West', 'East'], n),
    'order_date': nachalo + dni,
    'amount': np.random.uniform(1, 1000, n),
    'customer': ['cust_' + str(nomer) for nomer in nomera]
})
df['year'] = df['order_date'].dt.year

if os.path.exists(papka):
    shutil.rmtree(papka)
pq.write_to_dataset(pa.Table.from_pandas(df), papka, partition_cols=['region', 'year'])

pandas_rezultat = pd.read_parquet(papka, filters=[('region', '==', 'North'), ('amount', '>', 500)])

dataset = ds.dataset(papka, format='parquet', partitioning='hive')
filtr_region = ds.field('region') == 'North'
filtr_polniy = filtr_region & (ds.field('amount') > 500)

print('Фрагментов до фильтра:', len(list(dataset.get_fragments())))
print('Фрагментов после фильтра по region:', len(list(dataset.get_fragments(filter=filtr_region))))

arrow_rezultat = dataset.to_table(filter=filtr_polniy).to_pandas(types_mapper=pd.ArrowDtype)

print('Строк через read_parquet:', len(pandas_rezultat))
print('Строк через Arrow Dataset:', len(arrow_rezultat))
print('Совпадают:', set(pandas_rezultat['order_id']) == set(arrow_rezultat['order_id']))
