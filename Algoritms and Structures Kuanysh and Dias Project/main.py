# main.py
import pandas as pd, os, sys
from collections import deque


class Student:
    def __init__(self, sid, name, grade, age, major):
        self.id = sid;
        self.name = name;
        self.grade = grade
        self.age = age;
        self.major = major

    def __str__(self): return f"{self.id}: {self.name} ({self.grade})"


class Database:
    def __init__(self):
        self.students = {}  # dict
        self.list = []  # array
        self.majors = set()  # set

    def add(self, s):
        if s.id in self.students: return False
        self.students[s.id] = s;
        self.list.append(s)
        self.majors.add(s.major);
        return True

    def remove(self, sid):
        if sid in self.students:
            del self.students[sid]
            self.list = [s for s in self.list if s.id != sid]
            return True
        return False

    def get(self, sid):
        return self.students.get(sid)

    def all(self):
        return self.list.copy()

    def by_major(self, m):
        return [s for s in self.list if s.major == m]

    def count(self):
        return len(self.list)


class BSTNode:
    def __init__(self, s):
        self.s = s;
        self.left = None;
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, s):
        if not self.root: self.root = BSTNode(s); return
        node = self.root
        while True:
            if s.id < node.s.id:
                if node.left:
                    node = node.left
                else:
                    node.left = BSTNode(s); break
            else:
                if node.right:
                    node = node.right
                else:
                    node.right = BSTNode(s); break

    def search(self, sid):
        node = self.root
        while node:
            if sid == node.s.id: return node.s
            node = node.left if sid < node.s.id else node.right
        return None

    def inorder(self, node, limit, res):
        if node and len(res) < limit:
            self.inorder(node.left, limit, res)
            if len(res) < limit: res.append(node.s)
            self.inorder(node.right, limit, res)


class Sorting:
    @staticmethod
    def bubble(arr, key=None, rev=False):
        arr = arr.copy();
        n = len(arr)
        for i in range(n):
            for j in range(n - i - 1):
                a = arr[j] if not key else key(arr[j])
                b = arr[j + 1] if not key else key(arr[j + 1])
                if (a < b) if rev else (a > b):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    @staticmethod
    def insertion(arr, key=None):
        arr = arr.copy()
        for i in range(1, len(arr)):
            k = arr[i];
            j = i - 1
            cur = k if not key else key(k)
            while j >= 0 and (arr[j] if not key else key(arr[j])) > cur:
                arr[j + 1] = arr[j];
                j -= 1
            arr[j + 1] = k
        return arr


class Searching:
    @staticmethod
    def linear(arr, t, key=None):
        for x in arr:
            if (not key and x == t) or (key and key(x) == t):
                return x
        return None

    @staticmethod
    def binary(arr, t):
        l, r = 0, len(arr) - 1
        while l <= r:
            m = (l + r) // 2
            if arr[m] == t: return m
            l = m + 1 if arr[m] < t else l
            r = m - 1 if arr[m] > t else r
        return -1


class System:
    def __init__(self):
        self.db = Database()
        self.bst = BST()
        self.sort = Sorting()
        self.search = Searching()
        self.MAX = 50
        self.df = None

    def load_csv(self, path):
        if not os.path.exists(path): return False
        try:
            self.df = pd.read_csv(path, nrows=self.MAX)
            print(f"Loaded {len(self.df)} records")
            for i, row in self.df.iterrows():
                sid = str(row.get('StudentID', f'S{i + 1:03d}'))
                name = str(row.get('Name', f'Student {i + 1}'))
                grade = float(row.get('Grade', 70))
                age = int(row.get('Age', 20))
                major = str(row.get('Major', 'Unknown'))
                s = Student(sid, name, grade, age, major)
                self.db.add(s);
                self.bst.insert(s)
            return True
        except Exception as e:
            print(f"Error: {e}"); return False

    def show_all(self):
        if self.df is not None:
            print(self.df.head(10).to_string(index=False))
        else:
            for s in self.db.all()[:10]:
                print(f"{s.id} {s.name} {s.grade} {s.age} {s.major}")

    def add(self):
        if self.db.count() >= self.MAX: print("Full"); return
        sid = input("ID: ").strip()
        if self.db.get(sid): print("Exists"); return
        name = input("Name: ").strip()
        try:
            grade = float(input("Grade: ").strip())
        except:
            grade = 70
        try:
            age = int(input("Age: ").strip())
        except:
            age = 20
        major = input("Major: ").strip() or "Unknown"
        s = Student(sid, name, grade, age, major)
        if self.db.add(s):
            self.bst.insert(s);
            print("Added")

    def remove(self):
        sid = input("Remove ID: ").strip()
        if self.db.remove(sid):
            print("Removed")
        else:
            print("Not found")

    def find(self):
        print("1.ID 2.Name 3.Major 4.BST")
        c = input("Choice: ").strip()
        if c == '1':
            sid = input("ID: ").strip()
            s = self.db.get(sid)
            print(s if s else "Not found")
        elif c == '2':
            name = input("Name: ").strip().lower()
            for s in self.db.all():
                if name in s.name.lower(): print(s)
        elif c == '3':
            major = input("Major: ").strip()
            for s in self.db.by_major(major)[:5]: print(s)
        elif c == '4':
            sid = input("ID: ").strip()
            s = self.bst.search(sid)
            print(s if s else "Not found")

    def sort_students(self):
        print("1.Grade 2.Name 3.ID")
        c = input("Choice: ").strip()
        students = self.db.all()
        if c == '1':
            res = self.sort.bubble(students, key=lambda x: x.grade, rev=True)
        elif c == '2':
            res = self.sort.insertion(students, key=lambda x: x.name)
        elif c == '3':
            res = sorted(students, key=lambda x: x.id)
        else:
            return
        for s in res[:10]: print(s)

    def analyze(self):
        students = self.db.all()
        if not students: print("No data"); return
        grades = [s.grade for s in students]
        print(f"Avg: {sum(grades) / len(grades):.1f}")
        print(f"Max: {max(grades)} Min: {min(grades)}")
        print("Top 5:")
        for s in sorted(students, key=lambda x: x.grade, reverse=True)[:5]:
            print(f"  {s.name} - {s.grade}")

    def demo_ds(self):
        print("Array:", [s.name for s in self.db.all()[:3]])
        print("Dict:", {s.id: s.name for s in self.db.all()[:3]})
        print("Set:", self.db.majors)
        print("BST (first 5):")
        res = [];
        self.bst.inorder(self.bst.root, 5, res)
        for s in res: print(f"  {s}")
        dq = deque(["a", "b", "c"])
        print(f"Deque: {list(dq)} -> {dq.popleft()}")
        stack = ["x", "y", "z"]
        print(f"Stack: {stack} -> {stack.pop()}")

    def demo_algo(self):
        arr = [5, 3, 8, 1, 2]
        print(f"Bubble: {arr} -> {self.sort.bubble(arr.copy())}")
        print(f"Insertion: {arr} -> {self.sort.insertion(arr.copy())}")
        names = ["John", "Anna", "Mike"]
        print(f"Linear 'Anna': {self.search.linear(names, 'Anna')}")
        nums = [1, 3, 5, 7, 9]
        print(f"Binary 5: {self.search.binary(nums, 5)}")

    def run(self):
        print("Student System (max 50)")
        path = input("CSV path (or Enter for test): ").strip()
        if path and self.load_csv(path):
            pass
        else:
            print("Using test data")
            for i in range(5):
                s = Student(f"S{i + 1:03d}", f"Student {i + 1}", 70 + i * 5, 18 + i % 5, "CS")
                self.db.add(s);
                self.bst.insert(s)

        while True:
            print("\n1.Show 2.Add 3.Remove 4.Find 5.Sort 6.Analyze 7.DS 8.Algo 9.Exit")
            c = input("Choice: ").strip()
            if c == '1':
                self.show_all()
            elif c == '2':
                self.add()
            elif c == '3':
                self.remove()
            elif c == '4':
                self.find()
            elif c == '5':
                self.sort_students()
            elif c == '6':
                self.analyze()
            elif c == '7':
                self.demo_ds()
            elif c == '8':
                self.demo_algo()
            elif c == '9':
                break


if __name__ == "__main__":
    System().run()