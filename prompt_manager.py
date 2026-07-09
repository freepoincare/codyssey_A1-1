import os
import json
import time
from utils import print_prompt_list, print_category_menu, no_prompt_msg

def save_prompts(prompts, file_path):
    try:
        data_to_save = {"prompts": prompts}
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data_to_save, f, ensure_ascii=False, indent=4)
        #print("\n✅ 데이터를 저장합니다...")
        time.sleep(1)  # 1초 대기
    except Exception as e:
        print(f"⚠️ {file_path} 파일에 프롬프트 데이터를 저장하는 중 오류가 발생했습니다.")
        print(f"Error: {e}")

def add_prompt(prompts, file_path):
	print("\n=== 📌 프롬프트 추가 📌 ===")
	print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
	title = content = category = "" # empty
	cancel_message = "\n메인 메뉴로 돌아갑니다..."
	fixed_categories = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화"]
	existing_categories = sorted({p["category"] for p in prompts if p["category"] not in fixed_categories and p["category"] != "기타"}) # Sets {} remove duplicates, unordered
	all_categories = fixed_categories + existing_categories + ["기타"]

	while not title: # if title is empty, ask again
		title = input("제목: ").strip()
		if title.lower() == 'q':
			print(cancel_message)
			time.sleep(1)  # 1초 대기
			return
		if not title:
			print("\n❗제목은 비어 있을 수 없습니다. 제목을 입력하세요.")
			continue
		if any(p["title"].lower() == title.lower() for p in prompts): # avoid the same title
			print("\n❗이미 같은 제목의 프롬프트가 있습니다. 다른 제목을 입력하세요.")
			title = ""

	while not content:
		print("\n내용:")
		print("(여러 줄 입력 가능)")
		print("(입력을 마치려면 새 줄에 '<<END>>'만 입력하세요.)")
		print("(첫 줄에서 q를 입력하면 메인 메뉴로 돌아갑니다.)")
		print("-" * 50)
		content_lines = []
		while True:
			try:
				line = input()
				if not content_lines and line.strip().lower() == 'q':
					print(cancel_message)
					time.sleep(1)
					return
				if line.strip().upper() == "<<END>>": # 사용자가 <<END>>를 치면 입력 종료
					break
				content_lines.append(line)
			except EOFError: # 입력 스트림 종료(Ctrl+D/Ctrl+Z 등) 시 입력을 종료
				break
		content = "\n".join(content_lines).strip()
		if not content:
			print("\n❗내용은 비어 있을 수 없습니다. 내용을 입력하세요.")

	show_category_menu = True
	while not category:
		if show_category_menu:	
			print(f"\n카테고리 선택 (1-{len(all_categories)} 사이의 숫자 선택 또는 새 카테고리명 입력):")
			print_category_menu(all_categories)
		choice = " ".join(input("선택: ").split()) 	# 예) "  영상    생성  " -> "영상 생성"
		#choice = input("선택: ").strip()			# 예) "  영상    생성  " -> "영상    생성"
		show_category_menu = False
		if choice.lower() == 'q':
			print(cancel_message)
			time.sleep(1)  # 1초 대기
			return
		elif choice.isdigit():
			index = int(choice) - 1
			if 0 <= index < len(all_categories):
				category = all_categories[index]
			else:
				print("\n❗올바른 번호 또는 카테고리명을 입력하세요.")
				continue
		elif choice:	# Any non-empty text becomes a new category
			category = choice
		else:
			print("\n❗카테고리는 비어 있을 수 없습니다. 카테고리를 입력하세요.")
	new_prompt = {"title": title, "content": content, "category": category, "favorite": False, "views": 0}
	prompts.append(new_prompt)
	save_prompts(prompts, file_path)
	print("\n✅ 프롬프트가 추가되었습니다! 메인 메뉴로 돌아갑니다...")
	time.sleep(1)  # 1초 대기

# use branch for this feature
def show_list(prompts):
	print("\n=== 📋 프롬프트 목록 📋 ===")
	if not prompts:
		print("⚠️  프롬프트가 없습니다.")
	else:
		print_prompt_list(prompts)
		print(f"\n총 {len(prompts)}개의 프롬프트")
	input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")

def show_by_category(prompts):
	if not prompts: # not needed, but just to ensure
		print("\n저장된 프롬프트가 없습니다. 메인 메뉴로 돌아갑니다...")
		time.sleep(1)
		return
	choice = ""
	fixed_categories = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화"]
	existing_categories = sorted({p["category"] for p in prompts if p["category"] not in fixed_categories and p["category"] != "기타"}) # Sets {} remove duplicates, unordered
	all_categories = fixed_categories + existing_categories + ["기타"]

	show_category_menu = True
	while True:
		if show_category_menu:
			print("\n==== 🏷️  카테고리별 조회 🏷️  ====")
			print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
			print(f"1-{len(all_categories)} 사이의 숫자를 입력해 주세요.")
			print_category_menu(all_categories)
		choice = input("선택: ").strip()
		if choice == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif choice.isdigit():
			index = int(choice) - 1
			if 0 <= index < len(all_categories):
				category = all_categories[index]
			else:
				print(f"\n❗올바른 번호를 입력하세요. (1-{len(all_categories)} 사이 숫자)")
				show_category_menu = False
				continue	
		else:
			print(f"\n❗올바른 번호를 입력하세요. (1-{len(all_categories)} 사이 숫자)")
			show_category_menu = False
			continue
		print(f"\n[{category}] 카테고리 프롬프트:")
		count = 0
		for p in prompts:
			if p["category"] == category:
				count += 1
				favorite = "⭐" if p['favorite'] else ""
				print(f"{count}. {p['title']} {favorite}")
		if count == 0:
			print("⚠️  해당 카테고리에 프롬프트가 없습니다.")
		else:
			print(f"\n총 {count}개의 프롬프트")
		input("\nEnter 키를 누르면 카테고리 메뉴로 돌아갑니다...")
		show_category_menu = True

def search_prompt(prompts):
	print("\n=== 💻 프롬프트 검색 💻 ===")
	print("(검색어는 제목 또는 내용에서 검색됩니다)")
	print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
	while True:
		keyword = input("검색어: ").strip().lower() # case-insensitive search
		if keyword == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif not keyword:
			print("\n❗검색어는 비어 있을 수 없습니다. 검색어를 입력하세요.")
			continue
		print("\n검색 결과:")
		count = 0
		for p in prompts:
			if keyword in p["title"].lower() or keyword in p["content"].lower(): # case-insensitive search
				count += 1
				favorite = "⭐" if p['favorite'] else ""
				print(f"{count}. [{p['category']}] {p['title']} {favorite}")
		if count == 0:
			print("⚠️  검색 결과가 없습니다.\n")
		else:
			print(f"\n총 {count}개의 프롬프트를 찾았습니다.\n")

def show_details(prompts, file_path):
	print("\n=== 🔍 프롬프트 상세 보기 🔍 ===")
	if not prompts:
		no_prompt_msg()
		return
	print("*"*32)
	print_prompt_list(prompts)
	print("*"*32)
	print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
	count = len(prompts)
	print(f"(1-{count} 사이의 숫자 입력)")
	while True:
		choice = input("번호 입력: ").strip().lower()
		if choice == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			break
		if not choice.isdigit() or int(choice) < 1 or int(choice) > count:
			print(f"\n⚠️  잘못된 입력입니다. 1-{count} 사이의 숫자를 입력하세요")
			continue
		choice = int(choice)
		prompt = prompts[choice - 1]
		print("\n"+"-"*50)
		print(f"제목: {prompt['title']}")
		print(f"카테고리: {prompt['category']}")
		favorite = "⭐️" if prompt["favorite"] else ""
		print(f"즐겨찾기: {favorite}")
		print("-"*50)
		print("내용:")
		print(prompt['content'])
		print("-"*50)
		prompt['views'] += 1
		save_prompts(prompts, file_path)
		input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")
		return

def manage_favorites(prompts, file_path):
	print("\n=== 🌟 즐겨찾기 관리 🌟 ===")
	if not prompts:
		no_prompt_msg()
		return
	print("*"*27)
	print_prompt_list(prompts)
	print("*"*27)
	print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
	while True:
		action = input("작업 선택 (a: ☆ 추가, r: ☆ 해제, q: 메인 메뉴): ").strip().lower()
		if action == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif action in ('a', 'r'):
			break
		else:
			print("\n⚠️  잘못된 입력입니다. a, r, q 중 하나를 입력하세요.")
	changed = False
	count = len(prompts)
	while True:
		choice = input(f"프롬프트 번호 입력 (1-{count} 사이 숫자): ").strip().lower()
		if choice == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		if not choice.isdigit() or int(choice) < 1 or int(choice) > count:
			print(f"\n⚠️  잘못된 입력입니다. 1-{count} 사이의 숫자를 입력하세요")
			continue
		choice = int(choice)
		prompt = prompts[choice - 1]
		if action == 'a':
			if prompt["favorite"]:
				print(f"'{prompt['title']}' 프롬프트는 이미 즐겨찾기에 있습니다!")
			else:
				prompt["favorite"] = True
				print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
				changed = True
		else: # action == 'r'
			if not prompt["favorite"]:
				print(f"'{prompt['title']}' 프롬프트는 이미 즐겨찾기에 없습니다!")
			else:
				prompt["favorite"] = False
				print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에서 해제했습니다!")
				changed = True
		input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")
		break
	if changed:
		save_prompts(prompts, file_path)

def show_favorites(prompts):
	print("\n=== ⭐️ 즐겨찾기 목록 ⭐️ ===")
	count = 0
	for p in prompts:
		if p["favorite"]:
			count += 1
			print(f"{count}. [{p['category']}] {p['title']} ⭐️")
	if count == 0:
		print("⚠️  즐겨찾기 프롬프트가 없습니다.")
	else:
		print(f"\n총 {count}개의 즐겨찾기")
	input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")

def export_by_category(prompts):
	print("\n=== 📤 파일로 내보내기 📤 ===")
	if not prompts:
		no_prompt_msg()
		return
	print("(전체 프롬프트를 카테고리별 Markdown 파일로 내보냅니다)")
	while True:
		answer = input("파일로 내보내시겠습니까? (Yes/No): ").strip().lower()
		if answer in ('no', 'n'):
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)
			return
		elif answer in ('yes', 'y'):
			break
		else:
			print("\n⚠️  잘못된 입력입니다. Yes/No 중 하나를 입력하세요.")
	os.makedirs("docs", exist_ok=True)
	categories = {}
	for prompt in prompts:
		category = prompt["category"]
		if category not in categories:
			categories[category] = []
		categories[category].append(prompt)
	for category, prompt_list in categories.items():
		filename = category.replace(" ", "_")
		with open(f"docs/{filename}.md", "w", encoding="utf-8") as f:
			f.write(f"# {category}\n\n")
			for i, prompt in enumerate(prompt_list, 1):
				favorite = "⭐" if prompt['favorite'] else ""
				f.write(f"## {i}. {prompt['title']} {favorite}\n\n")
				f.write(f"{prompt['content']}\n\n")
				f.write("---\n\n")
	print("전체 프롬프트를 docs/ 폴더 내에 .md 파일로 저장했습니다.")
	input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")

def update_prompt(prompts, file_path):
	print("\n=== ✏️  프롬프트 수정/삭제 ✏️  ===")
	if not prompts:
		no_prompt_msg()
		return
	print("*"*32)
	print_prompt_list(prompts)
	print("*"*32)
	print("(메인 메뉴로 돌아가려면 'q'를 입력하고 Enter 키를 누르세요)\n")
	while True:
		action = input("작업 선택 (e: 수정, d: 삭제, q: 메인 메뉴): ").strip().lower()
		if action == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif action in ('e', 'd'):
			break
		else:
			print("\n⚠️  잘못된 입력입니다. e, d, q 중 하나를 입력하세요.")
	count = len(prompts)
	while True:
		choice = input(f"프롬프트 번호 입력 (1-{count} 사이 숫자): ").strip().lower()
		if choice == 'q':
			print("\n메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		if not choice.isdigit() or int(choice) < 1 or int(choice) > count:
			print(f"\n⚠️  잘못된 입력입니다. 1-{count} 사이의 숫자를 입력하세요")
			continue
		choice = int(choice)
		prompt = prompts[choice - 1]
		if action == 'e':
			edit_prompt(prompts, file_path, prompt)
			break
		else: # action == 'd'
			delete_prompt(prompts, file_path, choice - 1)
			break

def edit_prompt(prompts, file_path, prompt):
	new_title = new_content = ""

	print(f"\n현재 제목: {prompt['title']}")
	while not new_title:
		new_title = input("새 제목: ").strip()
		if not new_title:
			print("\n❗제목은 비어 있을 수 없습니다. 제목을 입력하세요.")
		if any(p["title"].lower() == new_title.lower() for p in prompts): # avoid the same title
			print("\n❗이미 같은 제목의 프롬프트가 있습니다. 다른 제목을 입력하세요.")
			new_title = ""

	print("\n현재 내용:")
	print(prompt['content'])
	while not new_content:
		print("\n새 내용:")
		print("(여러 줄 입력 가능)")
		print("(입력을 마치려면 새 줄에 '<<END>>'만 입력하세요.)")
		print("-" * 50)
		content_lines = []
		while True:
			try:
				line = input()
				if line.strip().upper() == "<<END>>": # 사용자가 <<END>>를 치면 입력 종료
					break
				content_lines.append(line)
			except EOFError: # 입력 스트림 종료(Ctrl+D/Ctrl+Z 등) 시 입력을 종료
				break
		new_content = "\n".join(content_lines).strip() # strip removes spaces (" "), tabs ("\t"), newlines ("\n"), etc.
		if not new_content:
			print("\n❗내용은 비어 있을 수 없습니다. 내용을 입력하세요.")

	while True:
		is_really_edit = input("정말 수정하시겠습니까? (Yes/No): ").strip().lower()
		if is_really_edit in ('yes', 'y'):
			prompt["title"] = new_title
			prompt["content"] = new_content
			save_prompts(prompts, file_path)
			print("\n✅ 프롬프트가 수정되었습니다! 메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif is_really_edit in ('no', 'n'):
			print("\n수정을 취소했습니다. 메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		else:
			print("\n⚠️  잘못된 입력입니다. Yes/No 중 하나를 입력하세요.")

def delete_prompt(prompts, file_path, index):
	while True:
		is_really_delete = input("정말 삭제하시겠습니까? (Yes/No): ").strip().lower()
		if is_really_delete in ('yes', 'y'):
			deleted = prompts.pop(index)
			save_prompts(prompts, file_path)
			print(f"\n'{deleted['title']}' 프롬프트를 삭제했습니다. 메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		elif is_really_delete in ('no', 'n'):
			print("\n삭제를 취소했습니다. 메인 메뉴로 돌아갑니다...")
			time.sleep(1)  # 1초 대기
			return
		else:
			print("\n⚠️  잘못된 입력입니다. Yes/No 중 하나를 입력하세요.")

def show_top_prompts(prompts):
	print("\n=== 🔥 Top 프롬프트 목록 🔥 ===")
	if not prompts:
		no_prompt_msg()
		return
	sorted_prompts = sorted(prompts, key=lambda p: p["views"], reverse=True)
	for i, sp in enumerate(sorted_prompts, 1):
		favorite = " ⭐" if sp['favorite'] else ""
		print(f"{i}. [{sp['category']}] {sp['title']}{favorite} (조회수: {sp['views']})")
	print(f"\n총 {len(sorted_prompts)}개의 프롬프트")
	input("\nEnter 키를 누르면 메인 메뉴로 돌아갑니다...")