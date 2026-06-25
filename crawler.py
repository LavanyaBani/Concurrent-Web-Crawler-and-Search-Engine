from queue import Queue
from threading import Lock

class WebCrawler:

    def __init__(self, seed_url, max_depth=2):

        self.queue = Queue()
        self.visited = set()
        self.lock = Lock()
        self.max_depth = max_depth

        self.queue.put((seed_url, 0))