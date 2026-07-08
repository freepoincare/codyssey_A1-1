def print_prompt_list(prompts):
    for i, p in enumerate(prompts, 1):
        if p['favorite']:
            print(f"{i}. [{p['category']}] {p['title']} ⭐️")
        else:
            print(f"{i}. [{p['category']}] {p['title']}")

def print_category_menu(all_categories):
    print("-" * 32)
    for i, category in enumerate(all_categories, 1):
        print(f"{i}) {category}")
    print("-" * 32)

def no_prompt_msg():
    print("⚠️  프롬프트가 없습니다.")
    input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")