import json

def add_prompt(prompts):
    print("")

def show_list(prompts): # use branch for this feature
    print("")

def show_by_category(prompts):
    print("")

def search_prompt(prompts):
    print("")

def show_details(prompts):
    print("")

def manage_favorites(prompts):
    print("")

def show_favorites(prompts):
    print("")

def save_prompts(prompts, file_path):
    try:
        data_to_save = {"prompts": prompts}
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data_to_save, f, ensure_ascii=False, indent=4)
        
        print(f"✅ {file_path} 파일에 프롬프트 데이터를 저장합니다...")
    except Exception as e:
        print(f"⚠️ {file_path} 파일에 프롬프트 데이터를 저장하는 중 오류가 발생했습니다.")
        print(f"Error: {e}")