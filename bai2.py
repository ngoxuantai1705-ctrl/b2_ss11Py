'''
Phan tich:
    Dictionary employee gom 4 key:
    "employee_id", "full_name", "department", va "status".

1.
    Nguyen nhan gay loi:
    KeyError: 0 vi trong dictionary employee khong co key nao la so 0.

    Dictionary duoc truy cap bang key, khong phai index.

    Cach dung:
    employee_id = employee["employee_id"]

2.
    Nguyen nhan gay loi:
    KeyError: 'name' vi key "name" khong ton tai trong dictionary.

    Key dung la:
    full_name = employee["full_name"]

3.
    Nguyen nhan gay loi:
    Khong cap nhat gia tri cua key "status" ma lai tao them
    mot key moi la "employee_status".

    Cach dung:
    employee["status"] = "official"

4.
    Nguyen nhan gay loi:
    AttributeError vi dictionary khong co phuong thuc append().

    append() chi dung cho list.

    Cach dung:
    employee["base_salary"] = 15000000

5.
    Nguyen nhan gay loi:
    KeyError: 'team' vi dictionary khong co key "team".

    Muon xoa phong ban thi phai xoa key "department".

    Cach dung:
    del employee["department"]
'''
