import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
RESULTS_DIR = BASE_DIR / 'results'


class PepParsePipeline:

    def open_spider(self, spider):
        self.statuses = Counter()

    def process_item(self, item, spider):
        self.statuses[item['status']] += 1
        return item

    def close_spider(self, spider):
        RESULTS_DIR.mkdir(exist_ok=True)

        filename = (
            f'status_summary_'
            f'{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.csv'
        )
        file_path = RESULTS_DIR / filename
        total = sum(self.statuses.values())

        with open(
            file_path,
            mode='w',
            encoding='utf-8',
            newline='',
        ) as file:
            writer = csv.writer(file)
            writer.writerow(['Статус', 'Количество'])
            writer.writerows(self.statuses.items())
            writer.writerow(['Total', total])
