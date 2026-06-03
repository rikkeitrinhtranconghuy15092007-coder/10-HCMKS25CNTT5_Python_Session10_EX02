# ================================================
#   HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC
#   Music Playlist Management System
# ================================================

def print_header():
    print("\n" + "="*65)
    print(" " * 15 + "HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC")
    print("="*65)


def view_playlist(playlist):
    print("\n" + "-"*65)
    print(" " * 20 + "DANH SÁCH PHÁT HIỆN TẠI")
    print("-"*65)
    
    if not playlist:
        print("Danh sách phát hiện đang trống!")
        return
    
    for i, song in enumerate(playlist, 1):
        print(f"{i:2d}. {song}")
    
    print("-"*65)
    print(f"Tổng số bài hát: {len(playlist)}")
    print("-"*65)


def add_song(playlist):
    print("\n--- THÊM BÀI HÁT ---")
    print("[1] Thêm vào cuối danh sách")
    print("[2] Chèn vào vị trí cụ thể")
    
    try:
        choice = int(input("\nChọn cách thêm (1-2): "))
        
        song_name = input("Nhập tên bài hát: ").strip()
        if not song_name:
            print("Lỗi: Tên bài hát không được để trống!")
            return
        
        if choice == 1:
            # Thêm vào cuối
            playlist.append(song_name)
            print(f"✅ Đã thêm '{song_name}' vào cuối danh sách.")
            
        elif choice == 2:
            # Chèn theo vị trí
            if not playlist:
                print("Danh sách đang trống. Bài hát sẽ được thêm vào vị trí đầu tiên.")
                playlist.append(song_name)
            else:
                index = int(input(f"Nhập vị trí muốn chèn (1 - {len(playlist)+1}): "))
                if index < 1 or index > len(playlist) + 1:
                    print("Lỗi: Vị trí không hợp lệ.")
                    return
                playlist.insert(index - 1, song_name)
                print(f"✅ Đã chèn '{song_name}' vào vị trí {index}.")
        else:
            print("Lựa chọn không hợp lệ.")
            return
            
        print(f"Danh sách hiện có {len(playlist)} bài hát.")
        
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")


def delete_song(playlist):
    if not playlist:
        print("\nDanh sách phát hiện đang trống!")
        return
    
    print("\n--- XÓA BÀI HÁT ---")
    print("[1] Xóa theo số thứ tự")
    print("[2] Xóa theo tên bài hát")
    
    try:
        choice = int(input("\nChọn cách xóa (1-2): "))
        
        if choice == 1:
            # Xóa theo vị trí
            view_playlist(playlist)
            index = int(input(f"\nNhập số thứ tự bài hát muốn xóa (1 - {len(playlist)}): "))
            
            if index < 1 or index > len(playlist):
                print("Lỗi: Vị trí không hợp lệ.")
                return
            
            deleted_song = playlist.pop(index - 1)
            print(f"✅ Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
            
        elif choice == 2:
            # Xóa theo tên
            song_name = input("Nhập tên bài hát muốn xóa: ").strip()
            if not song_name:
                print("Lỗi: Tên bài hát không được để trống!")
                return
            
            # Tìm bài hát (không phân biệt hoa thường)
            found = False
            for i in range(len(playlist)):
                if playlist[i].lower() == song_name.lower():
                    deleted_song = playlist.pop(i)
                    print(f"✅ Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
                    found = True
                    break
            
            if not found:
                print("Không tìm thấy bài hát trong danh sách phát.")
                
        else:
            print("Lựa chọn không hợp lệ.")
            
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")


def sort_and_extract(playlist):
    if not playlist:
        print("\nDanh sách phát hiện đang trống!")
        return
    
    print("\n--- SẮP XẾP VÀ TRÍCH XUẤT ---")
    print("[1] Sắp xếp theo thứ tự bảng chữ cái (A-Z)")
    print("[2] Trích xuất 3 bài hát đầu tiên")
    print("[3] Trích xuất 3 bài hát cuối cùng")
    
    try:
        choice = int(input("\nChọn chức năng (1-3): "))
        
        if choice == 1:
            # Sắp xếp A-Z
            sorted_list = sorted(playlist)
            print("\nDanh sách sau khi sắp xếp (A-Z):")
            for i, song in enumerate(sorted_list, 1):
                print(f"{i:2d}. {song}")
            
        elif choice == 2:
            # 3 bài đầu
            print("\n3 bài hát đầu tiên:")
            for i in range(min(3, len(playlist))):
                print(f"{i+1}. {playlist[i]}")
            
        elif choice == 3:
            # 3 bài cuối
            print("\n3 bài hát cuối cùng:")
            start = max(0, len(playlist) - 3)
            for i in range(start, len(playlist)):
                print(f"{i+1}. {playlist[i]}")
            
        else:
            print("Lựa chọn không hợp lệ.")
            
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")


def main():
    playlist = []
    
    while True:
        print_header()
        print("\n[1] Thêm bài hát vào danh sách phát")
        print("[2] Xem danh sách phát")
        print("[3] Xóa bài hát khỏi danh sách")
        print("[4] Sắp xếp và Trích xuất danh sách")
        print("[5] Thoát chương trình")
        print("-" * 65)
        
        try:
            choice = int(input("\nMời bạn chọn chức năng (1-5): "))
            
            if choice == 1:
                add_song(playlist)
            elif choice == 2:
                view_playlist(playlist)
            elif choice == 3:
                delete_song(playlist)
            elif choice == 4:
                sort_and_extract(playlist)
            elif choice == 5:
                print("\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5.")
                
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")
        
        input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()