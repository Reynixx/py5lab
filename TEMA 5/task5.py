import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc

df_arrow = pd.read_csv('lab_data.csv', dtype_backend='pyarrow')

tablica = pa.Table.from_pandas(df_arrow)
print(tablica.schema)
print('Строк:', tablica.num_rows)

uslovie = pc.and_(pc.greater(tablica['value'], 0), pc.not_equal(tablica['category'], 'D'))
otfiltrovannaya = tablica.filter(uslovie)
print('После фильтра:', otfiltrovannaya.num_rows)

srednee = otfiltrovannaya.group_by('category').aggregate([('value', 'mean')])
rezultat = srednee.to_pandas(types_mapper=pd.ArrowDtype)
print(rezultat)
print(rezultat.dtypes)

vse_arrow = True
for tip in rezultat.dtypes:
    if not isinstance(tip, pd.ArrowDtype):
        vse_arrow = False
print('Все типы Arrow:', vse_arrow)
