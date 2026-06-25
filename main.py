from threading import Thread

from crawler import WebCrawler
from worker import worker

from storage import export_documents


NUM_THREADS = 4


def main():

    seed_url = input("Enter URL: ")

    crawler = WebCrawler( seed_url, max_depth=2)

    threads = []

    for _ in range(NUM_THREADS):

        t = Thread(target=worker,args=(crawler.queue,  crawler.visited, crawler.lock, crawler.max_depth))

        t.start()

        threads.append(t)

    crawler.queue.join()

    for t in threads:
        t.join()

    export_documents()

    print(f"\nPages Crawled: "f"{len(crawler.visited)}")


if __name__ == "__main__":
    main()