class BSTNode:
    """Узел бинарного дерева поиска"""

    def __init__(self, student):
        self.student = student
        self.left = None
        self.right = None


class BinarySearchTree:
    """Простое бинарное дерево поиска"""

    def __init__(self):
        self.root = None

    def insert(self, student):
        """Вставка студента в BST"""
        if not self.root:
            self.root = BSTNode(student)
        else:
            self._insert_recursive(self.root, student)

    def _insert_recursive(self, node, student):
        """Рекурсивная вставка"""
        if student.student_id < node.student.student_id:
            if node.left is None:
                node.left = BSTNode(student)
            else:
                self._insert_recursive(node.left, student)
        else:
            if node.right is None:
                node.right = BSTNode(student)
            else:
                self._insert_recursive(node.right, student)

    def search(self, student_id):
        """Поиск студента в BST"""
        return self._search_recursive(self.root, student_id)

    def _search_recursive(self, node, student_id):
        """Рекурсивный поиск"""
        if node is None or node.student.student_id == student_id:
            return node.student if node else None

        if student_id < node.student.student_id:
            return self._search_recursive(node.left, student_id)
        else:
            return self._search_recursive(node.right, student_id)

    def inorder_traversal(self, node):
        """Обход inorder (отсортированный)"""
        if node:
            self.inorder_traversal(node.left)
            print(f"  {node.student}")
            self.inorder_traversal(node.right)