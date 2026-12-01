
# PHÂN TÍCH VÀ THIẾT KẾ
#
# 1. INPUT / OUTPUT
#
# discounted_price(price, percent):
# - Input: price là số nguyên, percent từ 1 đến 90.
# - Output: giá sau giảm, làm tròn xuống hàng nghìn,
#   không thấp hơn 1000 đồng.
# - Percent sai: phát sinh ValueError.
#
# apply_discount_in_place(prices, percent):
# - Input: list giá và phần trăm giảm.
# - Output: None.
# - Sửa trực tiếp list ban đầu, không tạo list mới.
# - Percent sai: báo lỗi trước khi sửa list.
#
# discounted_copy(prices, percent):
# - Input: list giá và phần trăm giảm.
# - Output: list mới chứa giá sau giảm.
# - Giữ nguyên list ban đầu và thứ tự sản phẩm.
# - List rỗng: trả về [].
#
# total_after_discount(prices, percent):
# - Input: list giá và phần trăm giảm.
# - Output: một số nguyên là tổng giá sau giảm.
# - Không tạo list mới.
# - List rỗng: trả về 0.
#
# 2. CÔNG THỨC LÀM TRÒN
#
# Giá sau giảm:
# price * (100 - percent) / 100
#
# Làm tròn xuống hàng nghìn bằng số nguyên:
# rounded = (price * (100 - percent) // 100 // 1000) * 1000
#
# Giá cuối cùng:
# max(1000, rounded)
#
# Ví dụ giảm 15%:
# 259000 -> 220150 -> 220000
# 99000  -> 84150  -> 84000
# 1500   -> 1275   -> 1000
#
# 3. PHÂN TÍCH BỘ NHỚ
#
# apply_discount_in_place:
# Trước: prices -> List A [259000, 99000, 1490000, 1500]
# Sau:   prices -> List A [220000, 84000, 1266000, 1000]
# Chỉ có 1 list. Nội dung list cũ bị thay đổi.
#
# discounted_copy:
# prices -> List A [259000, 99000, 1490000, 1500]
# result -> List B [220000, 84000, 1266000, 1000]
# Có 2 list. List A được giữ nguyên, List B là bản xem trước.
# Không viết result = prices vì hai biến sẽ cùng trỏ List A.
#
# total_after_discount:
# prices -> List A [259000, 99000, 1490000, 1500]
# total = 1571000
# Chỉ có 1 list và một biến tổng, không tạo list mới.
#
# 4. KIỂM TRA PHẦN TRĂM
#
# discounted_price kiểm tra percent ở đầu hàm.
# Với 200.000 sản phẩm, discounted_copy gọi hàm này
# 200.000 lần nên phép kiểm tra cũng chạy 200.000 lần.
# Mỗi lần kiểm tra O(1), tổng thời gian vẫn là O(n).
#
# Các hàm xử lý list cũng kiểm tra percent trước khi duyệt.
# Nếu percent sai, apply_discount_in_place báo lỗi trước
# khi sửa bất kỳ phần tử nào, nên không có chuyện giảm giá
# được một nửa list rồi mới phát sinh lỗi.
#
# 5. ĐỘ PHỨC TẠP
#
# Hàm                         Thời gian    Bộ nhớ phụ
# discounted_price            O(1)         O(1)
# apply_discount_in_place     O(n)         O(1)
# discounted_copy             O(n)         O(n)
# total_after_discount        O(n)         O(1)
#
# Với 200.000 sản phẩm:
# - discounted_copy tạo thêm list có 200.000 phần tử.
# - apply_discount_in_place sửa list hiện có.
# - total_after_discount chỉ dùng biến tổng.
#
# Màn hình Áp dụng không dùng discounted_copy rồi gán đè
# vì sẽ tạo thêm 200.000 phần tử không cần thiết.
#
# 6. KẾT LUẬN
#
# - Xem trước: dùng discounted_copy.
# - Áp dụng: dùng apply_discount_in_place.
# - Tính tổng: dùng total_after_discount.
# - Cả ba hàm đều dùng discounted_price để thống nhất
#   quy tắc giảm giá và làm tròn.


def validate_percent(percent):
    if not isinstance(percent, int) or isinstance(percent, bool) or percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")


def discounted_price(price, percent):
    validate_percent(percent)

    new_price = (price * (100 - percent) // 100 // 1000) * 1000

    return max(1000, new_price)


def apply_discount_in_place(prices, percent):
    validate_percent(percent)

    
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    validate_percent(percent)

    
    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    validate_percent(percent)

    
    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print(f"Giá 259.000đ giảm 15%: {discounted_price(259000, 15)}")

    preview = discounted_copy(prices, 15)
    print(f"Xem trước: {preview} | giá gốc: {prices}")

    total = total_after_discount(prices, 15)
    print(f"Tổng nếu mua mỗi món một cái: {total}")

    result = apply_discount_in_place(prices, 15)
    print(f"Áp dụng tại chỗ trả về: {result}")
    print(f"Giá sau khi áp dụng: {prices}")

    empty_prices = []
    empty_preview = discounted_copy(empty_prices, 15)
    empty_total = total_after_discount(empty_prices, 15)
    print(f"Gian hàng trống: {empty_preview} {empty_total}")

    try:
        discounted_price(259000, 95)
    except ValueError as error:
        print(f"Giảm 95%: {error}")
