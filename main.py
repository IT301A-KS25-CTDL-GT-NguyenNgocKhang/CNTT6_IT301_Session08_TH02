from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    print("--- MENU FPT PLAY ---")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")
    print("Chọn chức năng (1-5): ", end="")


def main():
    shows = make_list()

    while True:
        show_menu()
        try:
            chon = input()
        except EOFError:
            break
        chon = chon.strip()

        if chon == "1":
            # Xem danh sách
            print(shows.to_text())
            print(f"Có {shows.count()} chương trình")

        elif chon == "2":
            # Mở một chương trình
            print("Nhập tên chương trình: ", end="")
            ten_nhap = input()
            try:
                da_bo = watch(shows, ten_nhap)
                print(f"Đang xem: {ten_nhap.strip()}.")
                if da_bo is not None:
                    print(f"Đã bỏ chương trình cũ nhất: {da_bo}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif chon == "3":
            # Xem tiếp
            tiep = next_show(shows)
            if tiep is None:
                print("Danh sách xem tiếp đang trống.")
            else:
                print(f"Tiếp tục xem: {tiep}")

        elif chon == "4":
            # Đánh dấu đã xem xong
            print("Nhập tên chương trình đã xem xong: ", end="")
            ten_nhap = input()
            try:
                xong = finish(shows, ten_nhap)
                print(f"Đã xem xong {xong}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif chon == "5":
            # Thoát
            print("Hẹn gặp lại trên FPT Play!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
