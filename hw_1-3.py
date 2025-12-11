class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def print_tree(root, indent="", last=True):
    if root is not None:
        print(indent, "└── " if last else "├── ", root.value, sep="")
        indent += "    " if last else "│   "
        print_tree(root.left, indent, False)
        print_tree(root.right, indent, True)

# --- Завдання 1: найбільше значення ---
def find_max(root):
    if root is None:
        return None
    current = root
    while current.right is not None:
        current = current.right
    return current.value

# --- Завдання 2: найменше значення ---
def find_min(root):
    if root is None:
        return None
    current = root
    while current.left is not None:
        current = current.left
    return current.value

# --- Завдання 3: сума всіх значень ---
def sum_tree(root):
    if root is None:
        return 0
    return root.value + sum_tree(root.left) + sum_tree(root.right)

# --- Створюємо дерево з ~12 вузлів ---
values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
root = None
for v in values:
    root = insert(root, v)

# --- Виводимо дерево ---
print("Структура дерева:")
print_tree(root)

# --- Виконуємо завдання ---
print("Найбільше значення:", find_max(root))
print("Найменше значення:", find_min(root))
print("Сума всіх значень:", sum_tree(root))
