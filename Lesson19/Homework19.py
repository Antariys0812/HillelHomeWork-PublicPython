import logging
from datetime import datetime


class Heartbeat():

    def __init__(self):
        logging.basicConfig(
            filename='hb_test.log',
            level=logging.INFO,
            format='%(levelname)s: %(message)s',
        )
        self.logger = logging.getLogger("HeartbeatLogger")

    def file_open(self):
        filtered_log = []
        with open('hblog.txt', 'r') as file:
            for i in file:
                if "TSTFEED0300|7E3E|0400" in i:
                    filtered_log.append(i)
        return filtered_log

    def find_timestamp(self):
        filtered_log = self.file_open()
        filtered_log1 = []
        for i in filtered_log:
            index = i.find("Timestamp ")
            time_str = i[index+10:index+18]
            time_str_1 = datetime.strptime(time_str,'%H:%M:%S')
            filtered_log1.append(time_str_1)
        return filtered_log1

    def find_error(self):
        filtered_log = self.find_timestamp()
        for i in range(len(filtered_log)-1):
            current_time = filtered_log[i]
            next_time = filtered_log[i+1]
            heartbeat = (current_time - next_time).total_seconds()
            time_mistake = current_time.strftime('%H:%M:%S')
            if 31 < heartbeat < 33:
                self.logger.warning(f'Затримка серця відбулась о {time_mistake}, Затримка: {heartbeat} секунд')
            elif heartbeat >= 33:
                self.logger.error(f'Затримка серця відбулась о {time_mistake}, Затримка: {heartbeat} секунд')

heart = Heartbeat()
heart.find_error()