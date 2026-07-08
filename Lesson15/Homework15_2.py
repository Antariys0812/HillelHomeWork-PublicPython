#Провалідуйте, чи усі файли у папці ideas_for_test/work_with_json є валідними json.
# результат для невалідного файлу виведіть через логер на рівні еррор у файл json__<your_second_name>.log
import json
import pathlib
import os

import logging.config

logging.config.fileConfig('loggin_conf.ini')
logger= logging.getLogger('json')

path_to_file = pathlib.Path(__file__).parent/'work_with_json'

os_all_files = os.walk(path_to_file)
for dirpath, dirnames, filenames in os_all_files:
    for filename in filenames:
        if not filename.endswith('.json'):
            # and filename != '__init__.py'
            logger.error(f'Файл не json {filename}')
        else:
            try:
                with open(path_to_file / filename) as json_file:
                    data = json.load(json_file)
            except json.decoder.JSONDecodeError:
                logger.error(f'Невалідний json: {filename}')
