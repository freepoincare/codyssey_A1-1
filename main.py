import json
import os
import time
from default_prompts import DEFAULT_PROMPTS
from prompt_manager import *

file_path = "prompts.json"

def load_prompts():
    if not os.path.exists(file_path):
        print(f"⚠️  {file_path} 파일이 존재하지 않습니다. 기본 데이터를 생성합니다.")
        save_prompts(DEFAULT_PROMPTS, file_path) # 초기에 prompts.json 파일이 없으면 DEFAULT_PROMPTS 이용하여 생성. 내가 prompts.json를 직접 생성하지 않고 프로그램을 통해 생성.
        return DEFAULT_PROMPTS
    else:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data["prompts"]
        except (json.JSONDecodeError, IOError, KeyError) as e:
            print(f"⚠️  {file_path} 파일을 불러오는 중 오류가 발생했습니다.")
            print(f"Error: {e}")
            print("기본 데이터를 생성합니다.")
            save_prompts(DEFAULT_PROMPTS, file_path)
            return DEFAULT_PROMPTS

def show_main_menu():
    print("\n" + "💎" * 18)
    print("       프롬프트 관리 프로그램")
    print("💎" * 18)
    print("1. 📌 프롬프트 추가")
    print("2. 📋 프롬프트 목록")
    print("3. 🏷️  카테고리별 조회")
    print("4. 💻 프롬프트 검색")
    print("5. 🔍 프롬프트 상세 보기")
    print("6. 🌟 즐겨찾기 관리")
    print("7. ⭐️ 즐겨찾기 목록")
    print("8. 📤 파일로 내보내기")
    print("9. ✏️  프롬프트 수정/삭제")
    print("10.🔥 Top 프롬프트 목록")
    print("0. 🛑 종료")
    print("💎" * 18)

def run_program(prompts):
    while True:
        show_main_menu()
        choice = input("선택: ").strip()
        if choice == "1":
            add_prompt(prompts, file_path)
        elif choice == "2":
            show_list(prompts)
        elif choice == "3":
            show_by_category(prompts)
        elif choice == "4":
            search_prompt(prompts)
        elif choice == "5":
            show_details(prompts, file_path)
        elif choice == "6":
            manage_favorites(prompts, file_path)
        elif choice == "7":
            show_favorites(prompts)
        elif choice == "8":
            export_by_category(prompts)
        elif choice == "9":
            update_prompt(prompts, file_path)
        elif choice == "10":
            show_top_prompts(prompts)
        elif choice == "0":
            print("\n프로그램을 종료합니다...")
            break
        else:
            print("\n⚠️  잘못된 입력입니다. 0-10 사이의 숫자를 입력하세요.")
            time.sleep(1)  # 1초 대기

def main():
    prompts = load_prompts()
    try:
        run_program(prompts)
    except (KeyboardInterrupt, EOFError): # Ctrl+C 또는 Ctrl+D 입력 시 프로그램 종료
        print("\n\n비정상 종료: 프로그램을 종료합니다...")
    finally:
        save_prompts(prompts, file_path)

if __name__ == "__main__":
    main()