class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


MAX_SHOWS = 5


class ContinueList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, value):
        node_moi = Node(value)
        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            node_moi.next = self.head
            self.head = node_moi

    def add_last(self, value):
        node_moi = Node(value)
        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

    def count(self):
        dem = 0
        hien_tai = self.head
        while hien_tai is not None:
            dem = dem + 1
            hien_tai = hien_tai.next
        return dem

    def find(self, value):
        chi_so = 0
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.value == value:
                return chi_so
            chi_so = chi_so + 1
            hien_tai = hien_tai.next
        return None

    def remove(self, value):
        if self.head is None:
            return False

        # Trường hợp xóa trúng node đầu (head)
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        # Trường hợp xóa node ở giữa hoặc node cuối (tail)
        truoc = self.head
        hien_tai = self.head.next
        while hien_tai is not None:
            if hien_tai.value == value:
                truoc.next = hien_tai.next
                if hien_tai is self.tail:
                    self.tail = truoc
                return True
            truoc = hien_tai
            hien_tai = hien_tai.next

        return False

    def to_text(self):
        hien_tai = self.head
        ket_qua = ""
        while hien_tai is not None:
            ket_qua += str(hien_tai.value) + " -> "
            hien_tai = hien_tai.next
        ket_qua += "None"
        return ket_qua


def chuan_hoa_ten(text):
    if not isinstance(text, str):
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    ten = text.strip()
    if len(ten) < 1 or len(ten) > 40:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    return ten


def watch(shows, text):
    ten = chuan_hoa_ten(text)

    # Nếu chương trình đã có: gỡ vị trí cũ rồi đưa lên đầu, không trùng
    if shows.find(ten) is not None:
        shows.remove(ten)
        shows.add_first(ten)
        return None

    # Nếu chưa có: đưa lên đầu danh sách
    shows.add_first(ten)

    # Nếu vượt quá MAX_SHOWS (5): cắt bỏ phần tử cuối (tail)
    if shows.count() > MAX_SHOWS:
        bi_loai = shows.tail.value
        shows.remove(bi_loai)
        return bi_loai

    return None


def finish(shows, text):
    ten = text.strip() if isinstance(text, str) else ""
    da_xoa = shows.remove(ten)
    if da_xoa is False:
        raise ValueError(f"Không có {ten} trong danh sách xem tiếp")
    return ten


def next_show(shows):
    if shows.head is None:
        return None
    return shows.head.value


def make_list():
    shows = ContinueList()
    shows.add_last("Cà phê sáng")
    shows.add_last("V-League vòng 5")
    shows.add_last("Thời sự 19h")
    shows.add_last("Phim tối thứ Bảy")
    return shows
