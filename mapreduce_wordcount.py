import re
import requests
import matplotlib.pyplot as plt
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from typing import List


def download_text(url: str) -> str:
    """Завантаження тексту за URL-адресою."""
    response = requests.get(url)
    response.raise_for_status()
    return response.text


def map_words(chunk: str) -> Counter:
    """Map-функція: знаходить частоту слів у шматку тексту."""
    words = re.findall(r'\b\w+\b', chunk.lower())
    return Counter(words)


def reduce_counters(counters: List[Counter]) -> Counter:
    """Reduce-функція: об'єднує всі часткові лічильники в один."""
    total = Counter()
    for counter in counters:
        total.update(counter)
    return total


def split_text(text: str, num_chunks: int) -> List[str]:
    """Розділяє текст на приблизно рівні шматки для паралельної обробки."""
    lines = text.splitlines()
    chunk_size = len(lines) // num_chunks
    return [
        '\n'.join(lines[i * chunk_size:(i + 1) * chunk_size])
        for i in range(num_chunks)
    ]


def visualize_top_words(word_counts: Counter, top_n: int = 10) -> None:
    """Візуалізує топ N слів за частотою."""
    top_words = word_counts.most_common(top_n)
    words, counts = zip(*top_words)

    plt.figure(figsize=(10, 6))
    plt.bar(words, counts)
    plt.title(f"Топ {top_n} найчастіше вживаних слів")
    plt.xlabel("Слова")
    plt.ylabel("Частота")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def main():
    url = "https://www.gutenberg.org/files/1342/1342-0.txt"  # "Гордість і упередження", Джейн Остін
    num_threads = 8

    print("Завантаження тексту...")
    text = download_text(url)

    print("Розбиття тексту на шматки...")
    chunks = split_text(text, num_threads)

    print("Виконання MapReduce...")
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        mapped = list(executor.map(map_words, chunks))

    print("Злиття результатів...")
    total_counts = reduce_counters(mapped)

    print("Візуалізація результатів...")
    visualize_top_words(total_counts, top_n=10)


if __name__ == "__main__":
    main()
