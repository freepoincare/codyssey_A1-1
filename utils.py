def print_prompt_list(prompts):
    for i, p in enumerate(prompts, 1):
        if p['favorite']:
            print(f"{i}. [{p['category']}] {p['title']} ⭐️")
        else:
            print(f"{i}. [{p['category']}] {p['title']}")

def print_category_menu():
    print("-" * 32)
    print("1) 텍스트 생성")
    print("2) 이미지 생성")
    print("3) 영상 생성")
    print("4) 페르소나")
    print("5) 자동화")
    print("6) 기타")
    print("-" * 32)

def no_prompt_msg():
    print("⚠️  프롬프트가 없습니다.")
    input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")