# m4_role_cards

멀티 에이전트 시스템(CrewAI 등)의 설계 단계인 **'Role Card' 정의 모음**입니다. AI 에이전트들이 가져야 할 페르소나, 목표, 배경 설정을 정형화된 양식으로 관리하는 설계도 역할을 합니다.

## 1. 프로젝트 개요
이 프로젝트는 Galaxy nightly build의 차이점(diff)을 분석하고 평가하는 **Build Triage Crew**를 구성하기 위한 에이전트들의 상세 명세서입니다. 여기서 정의된 Role Card는 실제 구동 코드인 M5 모듈에서 에이전트 인스턴스로 변환됩니다.

## 2. 프로젝트 구조
```text
m4_role_cards/
├── build_manager.py        # 전체 작업을 조율하는 매니저 에이전트 설계
└── workers/                # 5개 도메인별 전문 워커 에이전트 설계
    ├── ui_worker.py        # UI/UX Specialist
    ├── perf_worker.py      # Performance Specialist
    ├── compat_worker.py    # Compatibility Specialist
    ├── l10n_worker.py      # Localization Specialist
    └── knox_worker.py      # Knox Security Specialist
```

## 3. 핵심 설계 원칙 (Role Card 3대 요소)
각 에이전트는 다음의 3가지 핵심 속성을 기반으로 설계되었습니다.

| 속성 | 설명 | 작성 원칙 |
| :--- | :--- | :--- |
| **Role** | 에이전트의 직책 | 1줄 직책명 (Specialist, Manager 등) |
| **Goal** | 에이전트의 구체적 목표 | "무엇을 산출하는가"를 명확히 기술 |
| **Backstory** | 에이전트의 전문성 배경 | 의사결정 권위와 우선순위 가치 명시 |

## 4. 에이전트 관계 (Hierarchical 구조)
본 시스템은 매니저가 업무를 위임하고 최종 결과를 통합하는 계층형 구조를 따릅니다.

```text
      [ Build Triage Manager ]
      (업무 분배 / 최종 리포트 통합 / 위임 가능)
                │
    ┌───────────┼───────────┬───────────┬───────────┐
    ▼           ▼           ▼           ▼           ▼
 [UI Specialist] [Perf Spec.] [Compat Spec.] [L10n Spec.] [Knox Spec.]
```

*   **Manager**: `allow_delegation = True` (하위 에이전트에게 작업 지시 가능)
*   **Worker**: `allow_delegation = False` (자신의 전문 분야 분석에 집중)

## 5. 특징
*   **설계와 구현의 분리**: 에이전트의 페르소나를 코드가 아닌 설정(Role Card)으로 먼저 정의하여 시스템의 논리적 구조를 명확히 함.
*   **확장성**: 새로운 전문 분야가 필요한 경우 `workers/` 폴더에 새로운 Role Card를 추가함으로써 쉽게 확장 가능.
