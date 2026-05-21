# Code Review Report — Device Test Triage Multi-Agent Pipeline

**날짜:** 2026-05-21  
**리뷰 대상:** CrewAI 멀티에이전트 신규 구현 (migration_worksheet.md → 6-Worker 파이프라인)  
**리뷰어:** Code Reuse / Code Quality / Efficiency (3-agent parallel review)

---

## 요약

| 구분 | 발견 건수 | 수정 완료 | 스킵 (무효/과잉) |
|------|-----------|-----------|-----------------|
| 버그 | 1 | 1 | 0 |
| 품질 | 5 | 5 | 0 |
| 효율 | 3 | 3 | 0 |
| 정보성 | 3 | 0 | 3 |
| **합계** | **12** | **9** | **3** |

---

## Phase 1 — Code Reuse

### [BUG] `html_worker.py` — dashboard.html 이중 쓰기
- **위치:** `render_html_dashboard()` (tool) + `create_task()` `output_file=` 파라미터
- **원인:** 툴이 `open(html_path, "w")`로 직접 파일을 쓰고, Task의 `output_file=`이 완료 후 LLM 텍스트 출력으로 같은 경로를 덮어씀. 최종 파일이 HTML이 아닌 LLM 평문이 됨.
- **수정:** `create_task()`의 `output_file=f"{_OUTPUT_DIR}/dashboard.html"` 제거. 툴의 직접 쓰기만 유지.

### [QUALITY] `workers/__init__.py` — dead re-export
- **위치:** `workers/__init__.py` 전체
- **원인:** `crew.py`가 각 워커 모듈을 직접 import(`import workers.code_review_worker as cr`)하므로 `__init__.py`의 alias 재export는 사용되지 않음. Python이 패키지 import 시 `__init__.py`도 실행하여 6개 워커를 이중 import.
- **수정:** `__init__.py` 내용 전체 제거 (빈 파일로).

### [INFO] `_OUTPUT_DIR` 중복 정의 (3곳)
- **위치:** `report_worker.py:12`, `html_worker.py:12`, `main.py:84` (하드코딩)
- **판단:** 스킵. 모듈 경계가 명확히 분리되어 있고, 공통 config 모듈 도입은 현재 6파일 스코프에서 오버엔지니어링.

---

## Phase 2 — Code Quality

### [QUALITY] `report_worker.py:16` — 오해를 주는 파라미터명
- **위치:** `compile_report(sections_json: str)`
- **원인:** 파라미터명 `sections_json`이 JSON 파싱을 암시하지만 함수 내부에서 JSON을 파싱하지 않음. LLM이 JSON 직렬화 시도할 가능성.
- **수정:** `sections_json` → `sections_description`.

### [QUALITY] `crew.py` — 불필요한 섹션 주석
- **위치:** `build_crew()` 내 `# --- Agents ---`, `# --- Tasks (순서 의존성: ...)` 주석
- **원인:** 코드 구조 자체가 명확하여 주석이 추가 정보를 제공하지 않음.
- **수정:** 두 섹션 주석 제거.

### [QUALITY] `crew.py:51` — `str(result)` 구조 손실
- **위치:** `run()` 함수 `return str(result)`
- **원인:** `CrewOutput.__str__`은 `.raw`와 동일하나, `str()` 호출은 의도를 불명확하게 함. 또한 향후 `tasks_output`, `pydantic` 등 구조 데이터 접근 시 혼란.
- **수정:** `return str(result)` → `return result.raw`.

### [QUALITY] `main.py:84` — 출력 경로 하드코딩
- **위치:** `print("\n[산출물] output/report.md, output/dashboard.html 확인")`
- **원인:** `OUTPUT_DIR` env var이 기본값 외 값으로 설정된 경우 안내 메시지가 잘못된 경로를 출력.
- **수정:** `os.getenv("OUTPUT_DIR", "output")`로 동적 참조.

### [INFO] 모듈 레벨 env var 캡처 순서 의존성
- **위치:** `report_worker.py:12`, `html_worker.py:12`, `device_test_worker.py:11-12`
- **원인:** 워커 모듈 상단의 `os.getenv()` 호출이 `load_dotenv()` 이전에 다른 진입점에서 import될 경우 기본값으로 고정됨.
- **판단:** 스킵. 현재 단일 진입점(`main.py`)에서 `load_dotenv()`가 import 전에 실행되어 안전. 테스트 진입점 추가 시 재검토.

---

## Phase 3 — Efficiency

### [EFFICIENCY] `html_worker.py` — `os.makedirs` 매 호출마다 실행
- **위치:** `render_html_dashboard()` 내부 (구 line 148)
- **원인:** `_OUTPUT_DIR`는 모듈 상수인데 디렉토리 생성을 매 툴 호출마다 반복.
- **수정:** `os.makedirs(_OUTPUT_DIR, exist_ok=True)`를 모듈 초기화 시점(`_OUTPUT_DIR` 정의 직후)으로 호이스트.

### [EFFICIENCY] `test_planning_worker.py` — `device_map` 매 호출마다 재생성
- **위치:** `build_device_matrix()` 내부 `device_map = {...}`
- **원인:** 순수 상수 dict가 함수 바디에 정의되어 매 호출마다 재할당됨.
- **수정:** 모듈 상수 `_DEVICE_MAP = {...}`으로 호이스트, 함수 내 참조로 변경.

### [INFO] `Process.hierarchical` 자동 병렬화 미지원
- **위치:** `crew.py` `build_crew()`
- **원인:** CrewAI의 `Process.hierarchical`은 Manager LLM이 한 번에 하나씩 태스크를 위임하는 직렬 구조. `context=` 의존성 그래프를 분석해 독립 브랜치를 병렬 실행하지 않음. 실제 병렬화가 필요하면 `Process.parallel` 또는 외부 async 오케스트레이션 필요.
- **판단:** 스킵. 아키텍처 선택의 문제이며, 현재 파이프라인의 선형 의존성 구조에서는 문제없음. 성능 요구사항 발생 시 재검토.

---

## 수정 파일 목록

| 파일 | 변경 내용 |
|------|----------|
| `workers/html_worker.py` | double-write 제거 (`output_file=` 삭제), `os.makedirs` 호이스트 |
| `workers/report_worker.py` | `sections_json` → `sections_description` |
| `workers/test_planning_worker.py` | `_DEVICE_MAP` 모듈 상수 추출 |
| `workers/__init__.py` | dead re-export 전체 제거 |
| `crew.py` | 불필요 섹션 주석 제거, `str(result)` → `result.raw` |
| `main.py` | 출력 경로 하드코딩 → `os.getenv()` 동적 참조 |
