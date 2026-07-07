# 나만의 프롬프트 관리 프로그램 (Prompt Manager)

## 1. 프로젝트 소개

Python으로 구현한 생성형 AI 프롬프트들을 체계적으로 관리하는 **콘솔 기반 프롬프트 관리 프로그램**이다.

프롬프트를 추가, 조회, 검색, 수정, 삭제, 즐겨찾기 관리할 수 있으며, JSON 파일을 이용해 데이터를 저장하고 Markdown 파일로 내보내는 기능도 제공한다.

* **개발 기간:** 2026.7.1(Wed) ~ 2026.7.7(Tue) (40시간)
* **개발 언어:** Python 3.12.10
* **버전 관리:** Git / GitHub

---

## 2. 주요 기능 및 특징

```text
💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎
            프롬프트 관리 프로그램
💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎
1. 📌 프롬프트 추가
2. 📋 프롬프트 목록
3. 🏷️ 카테고리별 조회
4. 💻 프롬프트 검색
5. 🔍 프롬프트 상세 보기
6. 🌟 즐겨찾기 관리
7. ⭐ 즐겨찾기 목록
8. 📤 파일로 내보내기
9. ✏️ 프롬프트 수정/삭제
10.🔥 Top 프롬프트 목록
0. 🛑 종료
💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎💎
```

### 📑 핵심 비즈니스 로직
* **기본 데이터 자동 생성:** 프로그램 최초 실행 시 `prompts.json` 파일이 없으면 `default_prompts.py`에 등록된 3개 이상의 검증된 기본 프롬프트를 자동으로 로드하고 저장.
* **프롬프트 추가 (`add_prompt`):** 제목, 내용, 카테고리를 입력받아 프롬프트 추가. (빈 값 입력 방지 및 `q` 입력 시 취소 기능 제공)
* **프롬프트 목록 보기 (`show_list`):** 저장된 모든 프롬프트의 카테고리, 제목, 즐겨찾기 상태(⭐)를 일람.
* **카테고리별 조회 (`show_by_category`):** 카테고리 번호 선택을 통해 원하는 카테고리의 프롬프트만 필터링하여 확인. (지원 카테고리: 텍스트/이미지/영상 생성, 페르소나, 자동화, 기타)
* **프롬프트 검색 (`search_prompt`):** 대소문자를 구분하지 않고(Case-insensitive) 제목이나 내용에 키워드(keyword)가 포함된 프롬프트를 검색.
* **상세 보기 및 조회수 증가 (`show_details`):** 프롬프트의 상세 내용을 확인하며, 조회 시마다 사용 횟수(조회수)가 누적됨.
* **즐겨찾기 관리 (`manage_favorites`):** 특정 프롬프트를 즐겨찾기에 추가(`a`)하거나 해제(`r`).
* **즐겨찾기 목록 (`show_favorites`):** 즐겨찾기에 추가된 프롬프트만 따로 모아서 봄.

### 🎁 보너스 및 확장 기능
* **데이터 영속화 (JSON):** 프로그램 종료 및 비정상 종료(`Ctrl+C`, `Ctrl+D`) 시에도 데이터가 사라지지 않고 `prompts.json`에 안전하게 저장 및 보관됨. 프로그램을 다시 실행해도 데이터 유지. JSON 파일이 없거나 손상된 경우 기본 데이터 자동 생성.
* **파일로 내보내기 (`export_by_category`):** 전체 프롬프트를 카테고리별로 분류하여 `docs/` 폴더 내에 개별 Markdown(`.md`) 파일로 자동 추출함.
* **프롬프트 수정 및 삭제 (`update_prompt`):** 기존에 등록된 프롬프트의 제목과 내용을 수정하거나 영구 삭제할 수 있음.
* **Top 프롬프트 목록 보기 (`show_top_prompts`):** 누적된 조회수를 기반으로 내림차순 정렬된 Top 프롬프트 목록을 제공.

### 🛡️ 예외/상황 처리
* 잘못된 메뉴 입력
* 빈 입력값
* JSON 파일 오류
* 파일 저장/불러오기 오류
* `Ctrl + C` / `Ctrl + D` 종료

---

## 3. 지원 프롬프트 카테고리 안내

프로그램 내에서 프롬프트는 목적에 따라 다음과 같이 6개의 카테고리로 분류되어 관리된다.

| 카테고리명 | 설명 | 예시 프롬프트 |
| --- | --- | --- |
| **텍스트 생성** | 블로그 글, 이메일, 보고서 등 문서나 글을 작성할 때 사용 | 블로그 글 작성 도우미, 뉴스 요약 |
| **이미지 생성** | AI 이미지 생성 모델(GPT image, Midjourney, DALL-E 등)의 프롬프트나 키워드 관리 | 제품 썸네일 생성, 캐릭터 디테일 묘사 |
| **영상 생성** | 유튜브 쇼츠, 광고 스크립트 및 영상 연출 지시문 작성 | 숏폼 광고 스크립트, 스토리보드 생성 |
| **페르소나** | LLM에게 특정 역할(전문가, 상담사 등)이나 성격을 부여 | 10년 차 IT 컨설턴트, 실적 분석 파트너 |
| **자동화** | 반복적인 업무 프로세스나 노코드 툴 연동용 규칙 지정 | 이메일 자동 분류 규칙, 데이터 파싱 프롬프트 |
| **기타** | 위의 5가지 분류에 속하지 않는 모든 범용 프롬프트 | 단순 번역기, 코드 리팩토링 요청 |

---

## 4. 개발 환경 및 실행 방법

### ⚙️ 개발 환경
* **OS:** Windows (Powershell, Git Bash 환경)
* **Language:** Python 3.12.10
* **Editor:** VSCode (Python Extension, Korean Language Pack 설치)

### 🛠️ 실행 방법

* 실행 환경: Python 3.12.10

```bash
git clone git@github.com:freepoincare/codyssey_A1-1.git         # 저장소 복제
cd codyssey_A1-1                                                # 프로젝트 폴더로 이동
python main.py                                                  # 프로그램 실행
```

---

## 5. 디렉터리 구조 (Directory Structure)

본 프로젝트는 구조적인 코드 품질 향상을 위해 기능별로 모듈을 분리하여 설계되었다.

```text
.
├── main.py             # 프로그램 시작 파일 (메인 메뉴 루프 및 예외 처리)
├── prompt_manager.py   # 주요 기능 구현
├── utils.py            # 공통 함수
├── default_prompts.py  # 최초 실행 시 활용되는 기본 프롬프트 데이터
├── prompts.json        # 영속적으로 저장되는 데이터 베이스 파일 (없으면 자동 생성)
├── docs/               # Markdown 파일로 내보내기 폴더 (자동 생성)
├── images/             # README 문서에 첨부된 이미지 모음
├── .gitignore          # 불필요한 환경 설정 및 캐시 파일 추적 제외
└── README.md           # 프로젝트 가이드 문서
```

---

## 6. 데이터 구조 예시

`prompts.json` 및 내부 메모리에서 프롬프트는 딕셔너리 구조를 취하며, 추가된 보너스 요구사항(조회수)는 `views`로 관리된다.

```json
{
    "prompts": [
        {
            "title": "기술 기업 실적 분석 요약 보고서 생성",
            "content": "당신은 전문 금융 분석가입니다...",
            "category": "텍스트 생성",
            "favorite": false,
            "views": 5
        },
        {
            "title": "실적 분석 파트너 페르소나",
            "content": "당신은 IT 컨설턴트로서...",
            "category": "페르소나",
            "favorite": true,
            "views": 12
        },
        {
            "title": "뉴스 요약 프롬프트",
            "content": "당신은 AI 뉴스 전문 편집자입니다...",
            "category": "자동화",
            "favorite": false,
            "views": 7
        }        
    ]
}
```

---

## 7. 개발 환경 설정 및 확인

Python과 Git 버전 확인 명령어:
```bash
python --version
git --version
```

Git 설정 및 확인 명령어:
```bash
git config --global user.name "my_name"	        # user 이름 설정
git config --global user.email "my_email"	    # user 이메일 설정
git config --global init.defaultBranch main     # 기본 branch 이름을 main으로 설정
git config --global --list                      # Git 설정 확인
```

<details>
<summary>[설정 확인 스크린샷]</summary>

### (1) VSCode와 Github 연동, Python 확장, Python & Git 버전 확인 스크린샷:

<img src="images/vscode_python_github.jpg" />

<br>

### (2) Git 설정 및 확인 스크린샷:

<img src="images/git_config.jpg" width="700" />

</details>

---

## 8. Git 사용 내역

사용한 주요 Git 명령어:
```bash
git init
git add
git commit
git push
git pull
git checkout
git merge
git clone
git log
```

<details>
<summary>[스크린샷 1: git]</summary>

### (1) `git log --oneline --graph` 스크린샷 (todo):

<img src="./images/git_log_oneline_graph.jpg" width="700" />

<br>

### (2) `git init` 스크린샷:

<img src="./images/git_init.jpg" width="500" />

<br>

### (3) `git add, commit, push` 스크린샷:

<p align="left">
  <table>
    <tr>
      <td align="left" valign="top">
        <figcaption>git add & commit:</figcaption>
        <img src="./images/git_add_commit.jpg" width="400">
      </td>
      <td align="left" valign="top">
        <figcaption>git commit & push:</figcaption>
        <img src="./images/git_commit_push.jpg" width="400">
      </td>
    </tr>
  </table>
</p>

### (4) `git checkout` 스크린샷:

<img src="./images/git_checkout_2.jpg" />

<br>

### (5) `git merge` 스크린샷:

<img src="./images/git_merge_2.jpg" />

<br>

### (6) `git pull` 스크린샷:

(Github 에서 바로 README 수정 후, 로컬에서 git pull함)

<img src="./images/git_pull.jpg" width="500" />

<br>

</details>

<details>
<summary>[스크린샷 2: git clone]</summary>

### (1) `git clone` 스크린샷:

(공개 저장소를 내려받음)

<img src="./images/git_clone.jpg" width="500" />

<br>

### (2) 폴더 구조 확인 스크린샷:

<img src="./images/ls_-R_after_git_clone.jpg" />

<br>

### (3) 로그 확인 스크린샷:

<img src="./images/git_log_after_git_clone.jpg" width="600" />

<br>

</details>

<details>
<summary>[참고: git init]</summary>
<br>

Github에서 저장소를 생성 후, 로컬에서 처음 해야 할 일:

```bash
$ git init
# 파일 작성
$ git add .                                     
$ git status
$ git commit -m "first commit"
# git commit --amend -m "modified message"      # 커밋 메시지 수정하려면
$ git branch -M main
$ git remote add origin git@github.com:freepoincare/codyssey_A1-1.git
$ git push -u origin main                       # -u: upstream(추적 브랜치) => 이후 git push만
```

<br>
</details>

---

## 9. 프로그램 실행 화면

### 🏠 프로그램 메인 메뉴

<img src="./images/main_menu.jpg" width="500" />

<details>
<summary>[프로그램 기능 스크린샷]</summary>

### 📌 프롬프트 추가

<img src="./images/add_prompt.jpg" width="300" />

---

### 📋 프롬프트 목록

<img src="./images/show_list.jpg" width="300" />

---

### 🏷️ 카테고리별 조회

<img src="./images/show_by_category.jpg" width="300" />

---

### 💻 프롬프트 검색

<img src="./images/search_prompt.jpg" width="300" />

---

### 🔍 프롬프트 상세 보기

<img src="./images/show_details.jpg" width="700" />

---

### 🌟 즐겨찾기 관리

<p align="left">
  <table>
    <tr>
      <td align="left" valign="top">
        <figcaption>즐겨찾기 추가:</figcaption>
        <img src="./images/manage_favorites_a.jpg" width="300">
      </td>
      <td align="left" valign="top">
        <figcaption>즐겨찾기 해제:</figcaption>
        <img src="./images/manage_favorites_r.jpg" width="300">
      </td>
    </tr>
  </table>
</p>

---

### ⭐ 즐겨찾기 목록

<img src="./images/show_favorites.jpg" width="300" />

---

### 📤 파일로 내보내기

<img src="./images/export_by_category.jpg" width="300" />

---

### ✏️ 프롬프트 수정/삭제

<p align="left">
  <table>
    <tr>
      <td align="left" valign="top">
        <figcaption>프롬프트 수정:</figcaption>
        <img src="./images/edit_prompt.jpg" width="300">
      </td>
      <td align="left" valign="top">
        <figcaption>프롬프트 삭제:</figcaption>
        <img src="./images/delete_prompt.jpg" width="300">
      </td>
    </tr>
  </table>
</p>

### 🔥 Top 프롬프트 목록

<img src="./images/show_top_prompts.jpg" width="300" />

### 🛑 프로그램 종료

<img src="./images/program_end.jpg" width="300" />

</details>

---

## 10. 향후 개선 사항

본 프로젝트의 확장성과 완성도를 높이기 위해 향후 아래와 같은 핵심 기능들을 추가하여 프로그램 고도화를 고려해 볼 수 있다.

- **다중 사용자 지원 (Multi-user Support):** 개별 사용자 계정 시스템을 도입하여 사용자별 독립적인 프롬프트 관리 환경을 제공.
- **다중 키워드 검색 (Multi-keyword Search):** 복수 키워드 및 상세 필터링 기능을 추가하여 검색 정확도를 대폭 향상.
- **동적 카테고리 관리:** 고정된 카테고리 외에 사용자가 직접 카테고리를 생성, 수정, 삭제할 수 있는 기능을 지원.

<!--
- 태그(Tag) 기능
- 프롬프트 통계 기능
- 자동 백업 기능
- 단위 테스트(Unit Test)
- 컬러 콘솔 UI (Rich Console Output): `colorama` 또는 `rich` 라이브러리를 활용하여 가시성이 뛰어난 터미널 UI를 구축.
-->

---

<details>
<summary>[활용된 Python 기능]</summary>
<br>

- 함수(Function)
- 리스트(List)
- 딕셔너리(Dictionary)
- 조건문(if)
- 반복문(for, while)
- 예외 처리(try-except-finally)
- JSON 파일 입출력
- 모듈 분리(import)
- enumerate()
- lambda를 이용한 정렬(sorted)
- 파일 및 디렉터리 관리(os)

<br>
</details>
