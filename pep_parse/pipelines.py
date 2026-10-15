from collections import Counter
import csv
from datetime import datetime

from itemadapter import ItemAdapter

from pep_parse import settings


class PepParsePipeline:
    """Считает количество PEP по статусам и сохраняет сводку в CSV."""

    def __init__(self):
        self.status_counter = Counter()
        settings.RESULTS_DIR.mkdir(exist_ok=True)

    def open_spider(self, spider):
        self.status_counter = Counter()

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        self.status_counter[adapter['status']] += 1
        return item

    def close_spider(self, spider):
        now = datetime.now()
        now_formatted = now.strftime('%Y-%m-%d_%H-%M-%S')
        file_path = (
            settings.RESULTS_DIR / f'status_summary_{now_formatted}.csv'
        )

        rows = [('Статус', 'Количество')]
        rows.extend(self.status_counter.items())
        rows.append(
            ('Total', sum(self.status_counter.values()))
        )

        with open(
            file_path, mode='w', encoding='utf-8', newline=''
        ) as f:
            writer = csv.writer(f)
            writer.writerows(rows)
