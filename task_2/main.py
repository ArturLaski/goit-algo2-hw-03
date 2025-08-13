import csv
import timeit
from typing import List, Dict, Tuple
from BTrees.OOBTree import OOBTree


def load_data(file_path: str) -> List[Dict[str, str]]:
    """
    Funkcja wczytuje dane z pliku CSV.
    """
    data = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["ID"] = int(row["ID"])
            row["Price"] = float(row["Price"])
            data.append(row)
    return data


def add_item_to_tree(tree: OOBTree, item: Dict[str, str]) -> None:
    """
    Dodaje produkt do OOBTree.
    """
    tree[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }


def add_item_to_dict(dictionary: Dict[int, Dict[str, str]], item: Dict[str, str]) -> None:
    """
    Dodaje produkt do słownika dict.
    """
    dictionary[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }


def range_query_tree(tree: OOBTree, min_price: float, max_price: float) -> List[Tuple[int, Dict[str, str]]]:
    """
    Wykonuje zapytanie zakresowe w OOBTree.
    """
    return list(tree.items(min=min_price, max=max_price))


def range_query_dict(dictionary: Dict[int, Dict[str, str]], min_price: float, max_price: float) -> List[Tuple[int, Dict[str, str]]]:
    """
    Wykonuje zapytanie zakresowe w standardowym słowniku dict.
    """
    return [item for item in dictionary.items() if min_price <= item[1]["Price"] <= max_price]


if __name__ == "__main__":
    # Wczytanie danych z pliku
    file_path = "data/generated_items_data.csv"
    items = load_data(file_path)

    # Inicjalizacja struktur danych
    tree = OOBTree()
    dictionary = {}

    # Dodanie danych do struktur
    for item in items:
        add_item_to_tree(tree, item)
        add_item_to_dict(dictionary, item)

    # Parametry do zapytania zakresowego
    min_price = 10.0
    max_price = 100.0

    # Pomiar czasu dla OOBTree
    tree_time = timeit.timeit(lambda: range_query_tree(tree, min_price, max_price), number=100)

    # Pomiar czasu dla dict
    dict_time = timeit.timeit(lambda: range_query_dict(dictionary, min_price, max_price), number=100)

    # Wyświetlenie wyników
    print(f"Łączny czas zapytania zakresowego dla OOBTree: {tree_time:.6f} sekund")
    print(f"Łączny czas zapytania zakresowego dla Dict: {dict_time:.6f} sekund")
