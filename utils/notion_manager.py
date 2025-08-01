import os
import random
import logging
from collections import namedtuple
from notion_client import Client
from dotenv import load_dotenv

load_dotenv(override=True)

NOTION_API_KEY = os.getenv("NOTION_API_KEY")
if not NOTION_API_KEY:
    raise EnvironmentError("NOTION_API_KEY not set in environment variables.")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Page = namedtuple('Page', ['title', 'id', 'url'])

class NotionManager:
    def __init__(self):
        self.client = Client(auth=NOTION_API_KEY)

    @staticmethod
    def extract_page_title(page):
        title = page.get('properties', {}).get('title', {}).get('title', [])
        if title and isinstance(title, list):
            return title[0].get('plain_text', 'Untitled')
        return 'Untitled'

    @staticmethod
    def extract_page_id(page):
        return page.get('id')

    @staticmethod
    def extract_page_url(page):
        return page.get('url')

    def get_pages(self):
        try:
            response = self.client.search(filter={"property": "object", "value": "page"})
            pages = response.get("results", [])
            if not pages:
                logger.warning("No pages found in Notion workspace.")
                return []
            return [
                Page(
                    self.extract_page_title(page),
                    self.extract_page_id(page),
                    self.extract_page_url(page)
                )
                for page in pages
            ]
        except Exception as e:
            logger.error(f"An error occurred while fetching pages: {e}")
            return []

    def get_random_page(self):
        pages = self.get_pages()
        if not pages:
            logger.warning("No pages available to select randomly.")
            return None
        return random.choice(pages)

