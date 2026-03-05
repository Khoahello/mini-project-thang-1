from data_manager import load_data
import product_manager

def main():
    while True:
        products = load_data() 
        
        print("\n" + "="*25)
        print("QUAN LY SAN PHAM")
        print("="*25)
        print("1. Them san pham")
        print("2. Xem danh sach")
        print("3. Tim kiem theo ten")
        print("4. Sua san pham")
        print("5. Xoa san pham")
        print("0. Thoat")
        print("="*25)
        
        choice = input("Chon chuc nang (0-5): ").strip()
        
        if choice == '1': 
            product_manager.add_product(products)
        elif choice == '2': 
            product_manager.show_products(products)
        elif choice == '3': 
            product_manager.search_product(products)
        elif choice == '4': 
            product_manager.update_product(products)
        elif choice == '5': 
            product_manager.delete_product(products)
        elif choice == '0': 
            print("Ket thuc.")
            break
        else: 
            print("Lua chon khong hop le. Vui long nhap so tu 0 den 5!")

if __name__ == "__main__":
    main()