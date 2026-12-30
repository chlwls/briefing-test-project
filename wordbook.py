"""단어장 CLI - 메뉴 화면"""

words = {}  # 영어 단어: 뜻


def show_menu():
    print("\n===== 단어장 =====")
    print("1. 단어 추가")
    print("2. 단어 목록")
    print("3. 퀴즈")
    print("0. 종료")


def add_word():
    eng = input("영어 단어: ").strip()
    kor = input("뜻: ").strip()
    if not eng or not kor:
        print("빈칸 없이 입력해 주세요.")
        return
    words[eng] = kor
    print(f"'{eng}' 을(를) 추가했습니다. (총 {len(words)}개)")


def main():
    while True:
        show_menu()
        choice = input("번호를 고르세요: ")
        if choice == "0":
            print("종료합니다.")
            break
        elif choice == "1":
            add_word()
        else:
            print("아직 준비 중인 기능입니다.")


if __name__ == "__main__":
    main()
