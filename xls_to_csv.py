import pandas as pd
import os
import glob
import logging as log


def convert(filename):
    path = os.getcwd() + '/'
    df_excel = None

    try:
        df_excel = pd.read_excel(path + filename, sheet_name=None)
    except Exception as e:
        log.exception(e)

    if filename.endswith('.xlsx'):
        csv_filename = filename.removesuffix('.xlsx') + '.csv'
    elif filename.endswith('.xls'):
        csv_filename = filename.removesuffix('.xls') + '.csv'
    else:
        raise IOError('File format not supported')

    i = 1
    for sheet in df_excel:
        df_excel[sheet].to_csv(
            i.__str__() + '_%s.csv' % str.lower(str.replace(sheet, ' ', '_')))
        i += 1

    joined_files = os.path.join(path, '*.csv')
    joined_list = glob.glob(joined_files)

    joined_list.sort()

    df_csv = pd.concat(map(pd.read_csv, joined_list), ignore_index=True)
    df_csv_final_prov = df_csv.iloc[:, +1:]

    df_csv_final_prov.to_csv(csv_filename, index=False)

    for filename in os.listdir(path):
        if filename.endswith('.csv') and filename != csv_filename:
            os.remove(filename)


if __name__ == "__main__":
    convert(filename=input('File: '))
