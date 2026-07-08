#Візміть два файли з теки ideas_for_test/work_with_csv порівняйте на наявність дублікатів і приберіть їх.
# Результат запишіть у файл result_<your_second_name>.csv

import csv
import pathlib

path = pathlib.Path(__file__).parent / 'work_with_csv'

def open_file_and_return_data(some_file_path):
    with open(some_file_path, 'r', newline='') as csvfile:
        return list(csv.reader(csvfile, ))

data_1 = open_file_and_return_data(path / 'random.csv')
data_2 = open_file_and_return_data(path / 'random-michaels.csv')

combined = data_1 + data_2

def unify_and_verify(list_obj: list):
    new_set, new_list = set(), []

    for item in list_obj:
        if tuple(item) not in new_set:
            new_set.add(tuple(item))
            new_list.append(item)
        else:
            print('Not unique')

    return new_list

result = unify_and_verify(combined)

with open (path / 'result_Kuzmych.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    for row in result:
        writer.writerow(row)
