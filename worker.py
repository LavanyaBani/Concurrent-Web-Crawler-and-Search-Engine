from parser import (fetch_page, extract_links, extract_text)

from storage import save_document

MAX_PAGES = 100
def worker(queue, visited, lock, max_depth):

    while True:

        try:
            url, depth = queue.get(timeout=2)

        except:
            return

        with lock:
            if len(visited) >= MAX_PAGES:
                queue.task_done()
                return
            

            if url in visited:
                queue.task_done()
                continue

            visited.add(url)

        print(f"[Thread] Visiting: {url}")

        html = fetch_page(url)

        if html:

            text = extract_text(html)

            save_document(url, text)

            if depth < max_depth:

                links = extract_links(url,html)

                for link in links:

                    queue.put((link,depth + 1))

        queue.task_done()