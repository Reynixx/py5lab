import time
import tracemalloc


def izmerit(funkciya, *argumenty):
    tracemalloc.start()
    nachalo = time.perf_counter()
    rezultat = funkciya(*argumenty)
    vremya = time.perf_counter() - nachalo
    pamyat = tracemalloc.get_traced_memory()[1] / 1024 / 1024
    tracemalloc.stop()
    return rezultat, vremya, pamyat


def pamyat_mb(df):
    return df.memory_usage(deep=True).sum() / 1024 / 1024


def pokazat_zamer(nazvanie, vremya, pamyat=None):
    stroka = nazvanie + ': ' + str(round(vremya, 3)) + ' сек'
    if pamyat is not None:
        stroka = stroka + ' | память ' + str(round(pamyat, 1)) + ' МБ'
    print(stroka)
