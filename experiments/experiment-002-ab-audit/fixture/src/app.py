from src.users import get_user
from src.orders import total_price

def main():
    print(get_user(1))
    print(total_price([10, 20]))

if __name__ == '__main__':
    main()
