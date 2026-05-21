"""
Role Card: Compatibility Specialist (Worker #4)
------------------------------------------------
실행 중 발생한 라이브러리/SDK/OS/런타임 호환성 이슈 탐지.
"""

from crewai import Agent, Task
from crewai.tools import tool


@tool("Runtime Compatibility Checker")
def check_runtime_compatibility(log_content: str) -> str:
    """
    테스트 로그에서 런타임 호환성 이슈(ClassNotFoundException, NoSuchMethodError 등)를 탐지합니다.
    인자: 분석할 테스트 로그 내용 또는 로그 경로
    """
    # Placeholder: 실제 구현에서는 로그 파서 + 알려진 호환성 이슈 DB와 매칭
    return (
        "런타임 호환성 이슈 탐지 결과:\n"
        "  [CRITICAL] NoSuchMethodError: android.media.AudioManager.setStreamVolume(III)V\n"
        "    → Android 14에서 AudioManager API 시그니처 변경됨 (API Level 34)\n"
        "    → 영향 TC: TC-0087 (AudioFocusTest)\n"
        "  [WARN] Deprecated API 사용: BluetoothAdapter.startDiscovery()\n"
        "    → Android 13(API 33)부터 BLUETOOTH_SCAN 권한 필수\n"
        "    → 영향 TC: TC-0042 (BluetoothPairingTest)"
    )


@tool("SDK Version Compatibility Analyzer")
def analyze_sdk_compatibility(dependencies: str) -> str:
    """
    앱의 의존 라이브러리와 SDK 버전 간 호환성 행렬을 분석합니다.
    인자: 라이브러리 목록 (형식: "lib_name:version", 쉼표 구분)
    """
    # Placeholder: 실제 구현에서는 Maven/Gradle 의존성 해석 + CVE DB 조회
    libs = [lib.strip() for lib in dependencies.split(",")]
    results = []
    for lib in libs:
        results.append(
            f"[{lib}] 호환성 분석:\n"
            f"  minSdk: 21 | targetSdk: 34 | compileSdk: 34\n"
            f"  알려진 호환성 이슈: 없음"
        )
    return "\n".join(results)


def create_agent() -> Agent:
    return Agent(
        role="Compatibility Specialist",
        goal=(
            "테스트 실행 로그를 분석하여 "
            "라이브러리, SDK, OS, 런타임 레벨의 호환성 이슈를 탐지하고, "
            "각 이슈의 영향 범위와 해결 방안을 포함한 호환성 분석 보고서를 산출한다."
        ),
        backstory=(
            "Android SDK 및 모바일 플랫폼 호환성 전문가. "
            "API Level 변경에 따른 breaking change 이력과 "
            "주요 라이브러리의 버전별 호환성 매트릭스를 완벽하게 숙지하고 있으며, "
            "런타임 오류 로그에서 호환성 이슈의 근본 원인을 정밀하게 진단한다. "
            "탐지된 이슈는 Report Agent의 호환성 섹션으로 통합된다."
        ),
        tools=[check_runtime_compatibility, analyze_sdk_compatibility],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, context_tasks: list) -> Task:
    return Task(
        description=(
            "테스트 실행 결과와 로그를 분석하여 호환성 이슈를 탐지하세요.\n\n"
            "수행 항목:\n"
            "1. 테스트 실패 로그에서 런타임 호환성 오류 추출\n"
            "2. Android OS 버전별 API 호환성 이슈 탐지\n"
            "3. 의존 라이브러리/SDK 버전 호환성 매트릭스 분석\n"
            "4. 각 이슈별 영향 TC, 영향 디바이스, 해결 방안 정리"
        ),
        expected_output=(
            "호환성 분석 보고서 (Markdown):\n"
            "- 탐지된 호환성 이슈 목록 (심각도, 유형, 영향 범위)\n"
            "- OS/SDK 버전별 영향 매트릭스\n"
            "- 이슈별 권장 해결 방안\n"
            "- 즉시 수정 필요 항목 vs 장기 개선 항목 분류"
        ),
        agent=agent,
        context=context_tasks,
    )
