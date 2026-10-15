from pathlib import Path


BOT_NAME = 'pep_parse'
NEWSPIDER_MODULE = f'{BOT_NAME}.spiders'
SPIDER_MODULES = [NEWSPIDER_MODULE]

BASE_DIR = Path(__file__).parent.parent
RESULTS_DIR = BASE_DIR / 'results'

ROBOTSTXT_OBEY = False

FEEDS = {
    f'{RESULTS_DIR.name}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': True,
    },
}

ITEM_PIPELINES = {
    f'{BOT_NAME}.pipelines.PepParsePipeline': 300,
}

FEED_EXPORT_ENCODING = 'utf-8'
