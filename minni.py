import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

ERROR_CODES = {
    "E01": "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!",
    "E02": "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!",
    "E03": "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!",
    "E04": "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!",
    "E05": "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
}


def find_device(devices_list, device_id):
    for device in devices_list:
        if device["id"] == device_id:
            return device
    return None


def input_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value < 0:
                raise ValueError

            return value

        except ValueError:
            logger.error(ERROR_CODES["E03"])
            print(ERROR_CODES["E03"])


def show_devices(devices_list):
    logger.debug(f"Hiển thị {len(devices_list)} thiết bị")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"\n{'MÃ THIẾT BỊ':<15}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<30}"
        f"{'CHỈ SỐ CŨ':>15}"
        f"{'CHỈ SỐ MỚI':>15}"
        f"{'TRẠNG THÁI':>15}"
    )

    print("-" * 90)

    for device in devices_list:
        print(
            f"{device['id']:<15}"
            f"{device['location']:<30}"
            f"{device['old_index']:>15.2f}"
            f"{device['new_index']:>15.2f}"
            f"{device['status']:>15}"
        )


def update_indices(devices_list):
    logger.debug("Thực hiện cập nhật chỉ số")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip()

    device = find_device(devices_list, device_id)

    if not device:
        logger.error(ERROR_CODES["E01"])
        print(ERROR_CODES["E01"])
        return

    old_index = input_positive_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_positive_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            logger.error(ERROR_CODES["E02"])
            print(ERROR_CODES["E02"])
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logger.info(
        f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}"
    )

    print(
        f"[Thành công]: Đã cập nhật chỉ số cho thiết bị {device_id}"
    )


def trigger_overload_alert(devices_list):
    logger.debug("Kiểm tra trạng thái quá tải")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input("Nhập mã thiết bị cần cập nhật trạng thái: ").strip()

    device = find_device(devices_list, device_id)

    if not device:
        logger.error(ERROR_CODES["E01"])
        print(ERROR_CODES["E01"])
        return

    if device["status"] == "Overload":
        logger.error(ERROR_CODES["E04"])
        print(ERROR_CODES["E04"])
        return

    consumption = (
        device["new_index"]
        - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
        )

        print(
            f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD"
        )
    else:
        print(
            "[Thông báo]: Thiết bị chưa vượt ngưỡng tiêu thụ."
        )


def calculate_energy_financials(devices_list):
    logger.debug(
        f"Đang tính toán chi phí năng lượng cho {len(devices_list)} thiết bị"
    )

    if not devices_list:
        return 0.0, 0.0, 0.0

    total_kwh = sum(
        device["new_index"] - device["old_index"]
        for device in devices_list
    )

    base_cost = total_kwh * 3000

    discount_percent = 3.0 if total_kwh >= 50000 else 0.0

    final_cost = (base_cost * (1 - discount_percent / 100))

    return (total_kwh,discount_percent,final_cost)

def show_financial_report(devices_list):
    total_kwh, discount_percent, final_cost = (
        calculate_energy_financials(devices_list)
    )

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
    print(f"Tổng điện tiêu thụ: {total_kwh:,.2f} kWh")
    print(f"Chiết khấu: {discount_percent}%")
    print(f"Tổng tiền sau chiết khấu: {final_cost:,.0f} VND")


def show_menu():
    print("\n===== SMART ENERGY MONITOR =====")
    print("1. Xem danh sách thiết bị")
    print("2. Cập nhật chỉ số điện")
    print("3. Kích hoạt cảnh báo quá tải")
    print("4. Tính tổng điện và chi phí")
    print("5. Thoát")


def main():
    devices_list = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 10000,
            "new_index": 16000,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Mechanical Shop B",
            "old_index": 5000,
            "new_index": 8000,
            "status": "Normal"
        },
        {
            "id": "M03",
            "location": "Assembly Area",
            "old_index": 12000,
            "new_index": 13500,
            "status": "Normal"
        }
    ]

    while True:

        show_menu()

        try:
            choice = int(
                input("Nhập lựa chọn của bạn: ")
            )

            match choice:

                case 1:
                    show_devices(devices_list)

                case 2:
                    update_indices(devices_list)

                case 3:
                    trigger_overload_alert(devices_list)

                case 4:
                    show_financial_report(devices_list)

                case 5:
                    print("Đã thoát chương trình.")
                    break

                case _:
                    print(ERROR_CODES["E05"])

        except ValueError:
            logger.error(ERROR_CODES["E05"])
            print(ERROR_CODES["E05"])

if __name__ == "__main__":
    main()