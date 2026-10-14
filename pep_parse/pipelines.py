from collections import Counter
from datetime import datetime

from itemadapter import ItemAdapter

from pep_parse.settings import BASE_DIR


class PepParsePipeline:
    """Считает количество PEP по статусам и сохраняет сводку в CSV."""

    def open_spider(self, spider):
        self.status_counter = Counter()

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        self.status_counter[adapter['status']] += 1
        return item

    def close_spider(self, spider):
        results_dir = BASE_DIR / 'results'
        results_dir.mkdir(exist_ok=True)

        now = datetime.now()
        now_formatted = now.strftime('%Y-%m-%d_%H-%M-%S')
        file_path = results_dir / f'status_summary_{now_formatted}.csv'

        total = sum(self.status_counter.values())

        with open(file_path, mode='w', encoding='utf-8') as f:
            f.write('Статус,Количество\n')
            for status, count in self.status_counter.items():
                f.write(f'{status},{count}\n')
            f.write(f'Total,{total}\n')
