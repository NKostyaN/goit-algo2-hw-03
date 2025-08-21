import csv
import timeit
from BTrees.OOBTree import OOBTree


def load_data(file_path):
    data = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["ID"] = int(row["ID"])
            row["Price"] = float(row["Price"])
            data.append(row)
    return data


def add_item_to_tree(tree, item):
    tree[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"],
    }


def add_item_to_dict(dictionary, item):
    dictionary[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"],
    }


def range_query_tree(tree, min_price, max_price):
    return list(tree.items(min=min_price, max=max_price))


def range_query_dict(dictionary, min_price, max_price):
    return [
        item
        for item in dictionary.items()
        if min_price <= item[1]["Price"] <= max_price
    ]


items = load_data("generated_items_data.csv")

tree = OOBTree()
dictionary = {}

for item in items:
    add_item_to_tree(tree, item)
    add_item_to_dict(dictionary, item)

min_price = 10.0
max_price = 100.0

tree_time = timeit.timeit(
    lambda: range_query_tree(tree, min_price, max_price), number=100
)
dict_time = timeit.timeit(
    lambda: range_query_dict(dictionary, min_price, max_price), number=100
)


print(f"Total range_query time for OOBTree: {tree_time:.6f} seconds")
print(f"Total range_query time for Dict: {dict_time:.6f} seconds")
