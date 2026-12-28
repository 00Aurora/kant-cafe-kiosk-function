# 카페 키오스크 2 - 함수로 묶기
# 이 코드는 이미 잘 돌아갑니다. TODO 1번부터 하나씩 함수로 만들어 보세요.
# 하나 바꿀 때마다 실행해서 결과가 전과 똑같은지 확인하세요.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []

# ===== 함수 만드는 곳 =====
# 아래 키오스크 코드를 보고 함수로 만들어 보세요. 매개변수와 return은 직접 정합니다.

# TODO 1. print_menu : 메뉴판을 출력한다
def print_menu(dict_menus):
    for menu in dict_menus:
        print(f"{menu['id']}. {menu['name']} - {menu['price']}원")

# TODO 2. find_menu : 번호에 맞는 메뉴를 찾는다
def find_menu(dict_menus, choice):
        selected = None
        for menu in dict_menus:
            if menu["id"] == choice:
                selected = menu
                return selected
        
# TODO 3. add_to_cart : 고른 메뉴를 장바구니에 담는다
def add_to_cart(selected):
    cart.append({"name": selected["name"], "price": selected["price"], "count": count})

# TODO 4. calc_total : 장바구니의 합계를 구한다
def calc_total(cart):
    if len(cart) == 0:
        print("주문 내역이 없습니다.")
    else:
        print("=== 영수증 ===")
    for item in cart:
        amount = item["price"] * item["count"]
        print(f"{item['name']} x {item['count']} = {amount}원")

    total = 0
    for item in cart:
        total += amount
    return total
    
# TODO 5. print_receipt : 영수증을 출력한다
def print_receipt(total):
    print(f"합계: {total}원")
    #도전과제
    print(f"할인: -{calc_discount(total)}원")
    print(f"결제 금액: {total-calc_discount(total)}원")

# 도전과제 할인 금액을 구하는 `calc_discount` 함수를 만들어 보세요.
def calc_discount(total, per = 10):
    if total >= 10000:
            discount = total * per // 100
            return discount
    else:
        return 0

# ===== 키오스크 시작 =====
print("=== 카페 키오스크 ===")
# todo 1번
print_menu(menus)
print("0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))
    if choice == 0:
        break
    #todo 2번
    selected = find_menu(menus, choice)

    if selected is None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue

    count = int(input("수량: "))
    if count < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue
    #todo 3번
    add_to_cart(selected)
#todo 4번,5번
print_receipt(calc_total(cart))
