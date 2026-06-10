"""
PHẦN (1): PHÂN TÍCH LỖI (CODE REVIEW)

1. Giải thích lỗi ZeroDivisionError:
   - Khi chương trình duyệt đến tuyển thủ "ShowMaker", dữ liệu số mạng bị hạ gục 
     (Deaths) bằng chuỗi "0". Khi qua hàm ép kiểu int("0"), giá trị trở thành số 0.
   - Theo công thức: KDA = (Kills + Assists) / Deaths, toán học không cho phép 
     chia cho số 0. Do đó Python ném ra ngoại lệ ZeroDivisionError và làm sập 
     (crash) hệ thống ngay lập tức, khiến các tuyển thủ phía sau không được xử lý.

2. Nếu xóa ShowMaker thì xử lý đến Chovy sẽ gặp lỗi gì? Vì sao?
   - Chương trình sẽ ném ra ngoại lệ "ValueError".
   - Vì số mạng chết (Deaths) của Chovy đang có giá trị là chuỗi chữ "ba". 
     Hàm int("ba") không thể chuyển đổi một chuỗi ký tự chữ thành số nguyên, 
     dẫn đến sai định dạng dữ liệu đầu vào.

3. Đánh giá cách đặt tên biến và đề xuất chuẩn Clean Code:
   - Các biến cũ (ds, x, n, k, d, a) quá ngắn, viết tắt vô nghĩa, vi phạm Clean Code.
   - Đề xuất đổi tên (Self-documenting code):
     + ds -> tournament_data (Dữ liệu giải đấu)
     + x  -> player_record   (Hồ sơ tuyển thủ)
     + n  -> player_name     (Tên tuyển thủ)
     + k  -> kills           (Số mạng hạ gục)
     + d  -> deaths          (Số mạng bị hạ gục)
     + a  -> assists         (Số mạng hỗ trợ)

4. Lợi ích của việc tách hàm calculate_kda:
   - Tuân thủ nguyên tắc DRY (Don't Repeat Yourself): Tập trung logic tính toán 
     vào một nơi, dễ dàng tái sử dụng ở các module khác (như tính MVP, báo cáo).
   - Tăng tính Modular: Tách biệt rõ ràng giữa "Logic tính toán" và "Giao diện hiển thị".
"""

tournament_data = [
    ("Faker", "10", "2", "8"),       
    ("ShowMaker", "15", "0", "10"),  
    ("Chovy", "12", "ba", "5"),      
    ("Gumayusi", "8", "1", "12")    
]

def calculate_kda(kills: str, deaths: str, assists: str) -> float:
    """
    Hàm chuyên biệt đảm nhận logic tính toán chỉ số KDA.
    Ép kiểu dữ liệu và thực hiện phép tính toán học.
    """
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    
    if int_deaths == 0:
        raise ZeroDivisionError()
        
    return (int_kills + int_assists) / int_deaths


def display_kda_leaderboard(player_stats_list):
    """Hàm duyệt danh sách hồ sơ tuyển thủ và hiển thị kết quả, có bẫy lỗi xử lý."""
    print("\n--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_stats_list:
        player_name = player_record[0]
        kills = player_record[1]
        deaths = player_record[2]
        assists = player_record[3]
        
        try:
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            continue 
            
        except ValueError:
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            continue  


def main():
    """Hàm main điều hướng chính, chứa menu chức năng hệ thống sử dụng match-case."""
    while True:
        print("\n========================================")
        print("    HỆ THỐNG THỐNG KÊ RIKKEI ESPORTS")
        print("========================================")
        print("1. Xem bảng xếp hạng KDA tuyển thủ")
        print("2. Thoát chương trình")
        print("----------------------------------------")
        
        user_choice = input("Vui lòng chọn chức năng (1-2): ").strip()
        
        match user_choice:
            case "1":
                display_kda_leaderboard(tournament_data)
            case "2":
                print("\nĐã đóng hệ thống Rikkei Esports. Tạm biệt!")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng chọn đúng 1 hoặc 2.")

if __name__ == "__main__":
    main()