from data_manager import save_data

def get_valid_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Loi: Gia tri khong duoc nho hon 0. Vui long nhap lai!")
                continue
            return value
        except ValueError:
            print("Loi: Ban phai nhap vao mot so! Vui long thu lai.")

def get_valid_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Loi: ID khong duoc nho hon 0. Vui long nhap lai!")
                continue
            return value
        except ValueError:
            print("Loi: ID phai la mot so nguyen! Vui long thu lai.")

def get_optional_float(prompt, current_value):
    while True:
        val = input(prompt)
        if val.strip() == "":
            return current_value
        try:
            float_val = float(val)
            if float_val < 0:
                print("Loi: Gia tri khong duoc nho hon 0!")
                continue
            return float_val
        except ValueError:
            print("Loi: Vui long nhap mot so hop le!")

def add_product(products):
    print("\n--- THEM SAN PHAM MOI ---")
    p_id = max([p['id'] for p in products], default=0) + 1
    
    name = input("Nhap ten san pham: ").strip()
    while not name:
        print("Ten san pham khong duoc de trong!")
        name = input("Nhap ten san pham: ").strip()
        
    price = get_valid_float("Nhap gia san pham: ")
    
    products.append({"id": p_id, "name": name, "price": price})
    save_data(products)
    print(f"Da them san pham '{name}' thanh cong!")

def show_products(products):
    if not products:
        print("\nDanh sach trong! Hay them san pham moi.")
        return
    print("\n--- DANH SACH SAN PHAM ---")
    print(f"{'ID':<5} | {'Ten San Pham':<25} | {'Gia':<10}")
    print("-" * 45)
    for p in products:
        print(f"{p['id']:<5} | {p['name']:<25} | {p['price']:<10.2f}")
    print("-" * 45)

def search_product(products):
    keyword = input("\nNhap ten san pham can tim: ").strip().lower()
    results = [p for p in products if keyword in p['name'].lower()]
    
    if results:
        print("\n--- KET QUA TIM KIEM ---")
        for p in results:
            print(f"ID: {p['id']} | Ten: {p['name']} | Gia: {p['price']}")
    else:
        print(f"Khong tim thay san pham nao chua tu khoa '{keyword}'.")

def update_product(products):
    if not products:
        print("\nDanh sach trong, khong co gi de sua!")
        return
        
    p_id = get_valid_int("\nNhap ID san pham can sua: ")
    for p in products:
        if p['id'] == p_id:
            new_name = input(f"Nhap ten moi (hien tai: '{p['name']}', an Enter de bo qua): ").strip()
            if new_name:
                p['name'] = new_name
                
            p['price'] = get_optional_float(f"Nhap gia moi (hien tai: {p['price']}, an Enter de bo qua): ", p['price'])
            
            save_data(products)
            print("Da cap nhat san pham thanh cong!")
            return
            
    print(f"Khong tim thay san pham voi ID = {p_id}.")

def delete_product(products):
    if not products:
        print("\nDanh sach trong, khong co gi de xoa!")
        return

    p_id = get_valid_int("\nNhap ID san pham can xoa: ")
    for i, p in enumerate(products):
        if p['id'] == p_id:
            confirm = input(f"Ban co chac muon xoa '{p['name']}'? (y/n): ").strip().lower()
            if confirm == 'y':
                del products[i]
                save_data(products)
                print("Da xoa thanh cong!")
            else:
                print("Da huy thao tac xoa.")
            return
            
    print(f"Khong tim thay san pham voi ID = {p_id}.")