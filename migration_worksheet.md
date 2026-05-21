# Migration Worksheet — Network Worker 추가

**날짜:** 2026-05-21  
**마이그레이션 유형:** Worker 확장 (기존 5 Worker → 6 Worker)

---

## 추가된 에이전트 Role Card

| 속성 | 내용 |
|------|------|
| **Role** | Network / Connectivity Specialist |
| **Goal** | build diff에서 WiFi·5G·BT·TCP/IP·DNS 회귀를 탐지하고 `WorkerVerdict(domain='Network')` 를 산출한다 |
| **Backstory** | Galaxy 연결성 품질 7년 경력. 무선 프로토콜 핸드오프·소켓 타임아웃·DNS 캐싱 버그 감지 특화. 연결성 결함은 고객 이탈과 직결되므로 보수적 판단을 원칙으로 한다. |
| **allow_delegation** | False |
| **Tools** | diff_reader, module_lookup, severity_estimator |
| **max_iter** | 4 |

---

## 변경 파일 요약

| 파일 | 변경 내용 |
|------|----------|
| `crew/schemas.py` | `Domain.NETWORK = "Network"` 추가; `worker_verdicts` max_length 5→6 |
| `crew/tools.py` | `area_classifier` Network 패턴 9종 추가; `severity_estimator` base score Network=3 추가 |
| `crew/manager.py` | 도메인 목록 "5개→6개" 반영 (goal·backstory·task description·expected_output) |
| `crew/workers/network_worker.py` | 신규 생성 — Network Specialist Agent + Task |
| `crew/workers/__init__.py` | `network_worker`, `network_task` export 추가 |
| `crew/main_crew.py` | Crew agents·tasks 목록에 network_worker·task 등록 (7 Agent·7 Task) |

---

## Network 도메인 탐지 패턴

| 회귀 유형 | 탐지 경로 패턴 |
|----------|--------------|
| WiFi 핸드오프 | `wifi/`, `\bnetwork/` |
| 5G 연결 절차 | `\b5g/`, `\btelephony/` |
| BT 페어링 | `bluetooth/` |
| 소켓 타임아웃 | `\bsocket`, `\bhttp` |
| DNS 조회 | `dns/`, `\bconnectivity/` |

---

## 실행 방법

```bash
cd m5_build_triage_crew
python main.py --diff ./sample_diff.txt --build-id GA-2026-05-21 --no-tracing
# worker_verdicts에 domain='Network' 항목이 포함되어 있는지 확인
```
