"""
Role Card: Code Review Specialist (Worker #1)
----------------------------------------------
소스 코드 변경사항의 정적 분석, 버그·취약점 탐지, 테스트 위험 식별.
"""

from crewai import Agent, Task
from crewai.tools import tool


@tool("Static Code Analyzer")
def analyze_code_diff(file_paths: str) -> str:
    """
    소스 코드 diff를 정적 분석하여 버그, 보안 취약점, 코드 스멜을 탐지합니다.
    인자: 분석할 파일 경로 목록 (쉼표 구분)
    """
    # Placeholder: 실제 구현에서는 pylint/flake8/SonarQube/ESLint 등과 연동
    files = [f.strip() for f in file_paths.split(",")]
    results = []
    for f in files:
        results.append(
            f"[{f}]\n"
            f"  CRITICAL: 잠재적 null pointer 역참조 가능성 (line 42)\n"
            f"  WARN: 미처리 예외 경로 존재 (line 118)\n"
            f"  INFO: 미사용 import 3건"
        )
    return "\n".join(results)


@tool("Dependency Impact Analyzer")
def analyze_dependency_impact(module_name: str) -> str:
    """
    변경된 모듈의 의존성 영향도를 분석합니다.
    인자: 변경된 모듈명
    """
    # Placeholder: 실제 구현에서는 dependency graph 분석 도구와 연동
    return (
        f"[{module_name}] 의존성 영향도 분석:\n"
        f"  직접 의존 모듈: NetworkManager, BluetoothController, AudioService\n"
        f"  간접 의존 모듈: 7개\n"
        f"  위험도: HIGH (핵심 서비스 레이어 변경)"
    )


def create_agent() -> Agent:
    return Agent(
        role="Code Review Specialist",
        goal=(
            "소스 코드 변경사항(diff)에 대한 정적 분석을 수행하여 "
            "버그, 보안 취약점, 테스트 위험 요소를 식별하고 "
            "구조화된 이슈 목록과 테스트 위험 영역 보고서를 산출한다."
        ),
        backstory=(
            "Android/iOS 모바일 앱 코드베이스 정적 분석 전문가. "
            "SonarQube, Coverity 기반의 엔터프라이즈 코드 품질 게이트를 설계했으며, "
            "변경된 코드가 테스트에 미치는 위험 영향도를 빠르게 파악하는 역량을 보유. "
            "코드 리뷰 결과는 Test Planning Agent의 핵심 입력이 된다."
        ),
        tools=[analyze_code_diff, analyze_dependency_impact],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, source_diff: str) -> Task:
    return Task(
        description=(
            f"다음 소스 코드 변경사항을 분석하세요:\n\n{source_diff}\n\n"
            "수행 항목:\n"
            "1. 변경된 모듈 및 컴포넌트 목록 추출\n"
            "2. 정적 분석 도구를 통한 잠재적 버그·보안 취약점 탐지\n"
            "3. 테스트 위험 영역 식별 및 심각도 분류 (HIGH/MEDIUM/LOW)\n"
            "4. 변경의 영향을 받는 의존 모듈 분석"
        ),
        expected_output=(
            "구조화된 코드 리뷰 보고서 (Markdown):\n"
            "- 변경 파일 및 컴포넌트 목록\n"
            "- 발견된 이슈 목록 (파일명, 라인, 심각도, 설명)\n"
            "- 테스트 위험 영역 (HIGH/MEDIUM/LOW 분류)\n"
            "- 영향받는 의존성 모듈 목록"
        ),
        agent=agent,
    )
