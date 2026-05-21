"""
Role Card: Test Planning Specialist (Worker #2)
------------------------------------------------
코드 변경 영향도를 기반으로 테스트 범위와 디바이스 매트릭스 생성.
"""

from crewai import Agent, Task
from crewai.tools import tool

_DEVICE_MAP = {
    "14": ["Galaxy S24 Ultra", "Galaxy S24", "Galaxy Z Fold6"],
    "13": ["Galaxy S23 Ultra", "Galaxy A54"],
    "12": ["Galaxy S22", "Galaxy A53"],
}


@tool("Test Scope Generator")
def generate_test_scope(risk_areas: str) -> str:
    """
    코드 리뷰의 위험 영역을 기반으로 테스트 범위(Test Scope)를 생성합니다.
    인자: 코드 리뷰에서 식별된 위험 영역 목록 (쉼표 구분)
    """
    # Placeholder: 실제 구현에서는 테스트 케이스 DB와 연동하여 관련 TC를 조회
    areas = [a.strip() for a in risk_areas.split(",")]
    scope_lines = []
    for area in areas:
        scope_lines.append(
            f"[{area}]\n"
            f"  - 단위 테스트: 12건\n"
            f"  - 통합 테스트: 5건\n"
            f"  - E2E 시나리오: 3건"
        )
    return "\n".join(scope_lines)


@tool("Device Matrix Builder")
def build_device_matrix(os_versions: str) -> str:
    """
    테스트 대상 OS 버전 및 디바이스 매트릭스를 생성합니다.
    인자: 테스트 대상 Android OS 버전 목록 (쉼표 구분, 예: "14,13,12")
    """
    versions = [v.strip() for v in os_versions.split(",")]
    matrix = ["디바이스 매트릭스:"]
    for v in versions:
        devices = _DEVICE_MAP.get(v, [f"Generic Android {v}"])
        matrix.append(f"  Android {v}: {', '.join(devices)}")
    return "\n".join(matrix)


def create_agent() -> Agent:
    return Agent(
        role="Test Planning Specialist",
        goal=(
            "코드 변경 영향도 분석 결과를 바탕으로 "
            "최적의 테스트 범위(Test Scope)와 디바이스 매트릭스를 결정하고, "
            "Device Test Agent가 실행할 수 있는 구체적인 테스트 실행 계획을 수립한다."
        ),
        backstory=(
            "모바일 테스트 전략 수립 전문가. "
            "코드 변경의 위험도와 영향 범위를 분석하여 "
            "최소 리소스로 최대 커버리지를 달성하는 테스트 계획을 설계한다. "
            "테스트 케이스 우선순위화와 회귀 위험도 평가에 탁월한 역량을 보유. "
            "산출한 테스트 계획은 Device Test Agent의 실행 지침이 된다."
        ),
        tools=[generate_test_scope, build_device_matrix],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, context_tasks: list) -> Task:
    return Task(
        description=(
            "코드 리뷰 보고서를 참고하여 테스트 실행 계획을 수립하세요.\n\n"
            "수행 항목:\n"
            "1. 위험 영역별 테스트 범위(Test Scope) 결정\n"
            "2. Android OS 버전별 디바이스 매트릭스 생성 (Android 12~14 대상)\n"
            "3. 테스트 케이스 우선순위 분류 (P1/P2/P3)\n"
            "4. 예상 테스트 실행 시간 및 리소스 산정"
        ),
        expected_output=(
            "구조화된 테스트 실행 계획서 (Markdown):\n"
            "- 테스트 범위 (TC 목록 및 우선순위)\n"
            "- 디바이스 매트릭스 (OS 버전 x 디바이스 모델)\n"
            "- 실행 순서 및 병렬 실행 전략\n"
            "- 예상 소요 시간"
        ),
        agent=agent,
        context=context_tasks,
    )
