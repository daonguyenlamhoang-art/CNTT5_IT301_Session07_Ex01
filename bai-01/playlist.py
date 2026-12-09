class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, code):
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, code):
        position = 0
        current = self.head
        while current is not None:
            if current.value == code:
                return position
            current = current.next
            position += 1
        return None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    print("Số bài:", playlist.count())
    print("Vị trí của ZM003:", playlist.find("ZM003"))
    print("Danh sách phát:", playlist.to_text())
    print("Vị trí của ZM999:", playlist.find("ZM999"))
    print("Danh sách phát:", playlist.to_text())

    empty = Playlist()
    print("Số bài của danh sách mới:", empty.count())
