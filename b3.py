from fastapi import FastAPI, HTTPException

app = FastAPI()

# Lưu dữ liệu bằng Dict để tra cứu nhanh
orders_db = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}


@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        # Kiểm tra đơn hàng có tồn tại hay không
        if order_id not in orders_db:
            raise HTTPException(
                status_code=404,
                detail="Không tìm thấy đơn hàng"
            )

        return {
            "message": "Lấy thông tin thanh toán thành công",
            "data": orders_db[order_id]
        }

    except HTTPException:
        raise

    except Exception:
        # Chặn lỗi thô, không để lộ Stack Trace
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, vui lòng thử lại sau."
        )