# Для файла ideas_for_test/work_with_xml/groups.xml створіть функцію пошуку по group/number
# і повернення значення timingExbytes/incoming результат виведіть у консоль через логер на рівні інфо

import xml.etree.ElementTree as ET
import logging.config

logging.config.fileConfig('loggin_conf.ini')
logger= logging.getLogger('root')

def find_incoming(arg: str):
    tree = ET.parse('work_with_xml/groups.xml')
    root = tree.getroot()

    for child in root:
        number = child.find('number')
        if number is not None and number.text == arg:
            for subchild in child:
                if subchild.tag == 'timingExbytes':
                    for subchild in subchild:
                        if subchild.tag == 'incoming':
                            logger.info(f'TAG: {subchild.tag} Value: {subchild.text}')

find_incoming('2')