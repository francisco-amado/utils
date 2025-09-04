import glob
import os
import pandas as pd


def cleaner_comma_logs():
    cwd_path = os.getcwd()
    files = glob.glob(cwd_path + '/logs/' + '*.csv')

    for file in files:
        df = pd.read_csv(file, delimiter=',', on_bad_lines='skip')
        df.to_csv(file, index=False)


def cleaner_semicolon_logs():
    cwd_path = os.getcwd()
    files = glob.glob(cwd_path + '/logs/' + '*.csv')

    for file in files:
        df = pd.read_csv(file, delimiter=';', on_bad_lines='skip')
        df.to_csv(file, index=False)


def cleaner_remove_columns():
    cwd_path = os.getcwd()
    files = glob.glob(cwd_path + '/logs/' + '*.csv')

    for file in files:
        df = pd.read_csv(file, delimiter=';', on_bad_lines='skip')
        df_final = df[['col_to_keep_1', 'col_to_keep_2', 'col_to_keep_3']]
        df_final.to_csv(file, index=False)


def cleaner_insert_column():
    cwd_path = os.getcwd()
    files = glob.glob(cwd_path + '/logs/' + '*.csv')

    for file in files:
        df = pd.read_csv(file, delimiter=';', on_bad_lines='skip')
        df.insert(5, "new_col", "")
        df.to_csv(file, sep=';', index=False)


if __name__ == "__main__":
    cleaner_semicolon_logs()
