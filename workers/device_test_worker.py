"""
Role Card: Device Test Specialist (Worker #3)
----------------------------------------------
Device Test Platform 연동, 테스트 실행, 로그 수집.
"""

import os
from crewai import Agent, Task
from crewai.tools import tool

_PLATFORM_URL = os.getenv("DEVICE_TEST_PLATFORM_URL", "https://device-test-platform.example.com")
_PLATFORM_KEY = os.getenv("DEVICE_TEST_API_KEY", "mock-api-key")


@tool("Device Test Executor")
def execute_tests(test_plan_json: str) -> str:
    """
    Device Test Platform에 테스트 실행을 요청하고 Job ID를 반환합니다.
    인자: 테스트 계획 요약 (실행할 TC 목록, 타겟 디바이스)
    """
    # Placeholder: 실제 구현에서는 Device Test Platform REST API 호출
    # POST {DEVICE_TEST_PLATFORM_URL}/api/v1/jobs
    return (
        f"테스트 실행 요청 완료 (Platform: {_PLATFORM_URL})\n"
        f"  Job ID: DTP-JOB-20240521-001\n"
        f"  상태: RUNNING\n"
        f"  대상 디바이스: Galaxy S24 Ultra (Android 14), Galaxy S23 Ultra (Android 13)\n"
        f"  총 TC: 20건 | 예상 완료: 45분"
    )


@tool("Test Log Collector")
def collect_test_logs(job_id: str) -> str:
    """
    완료된 테스트 Job의 실행 로그와 결과를 수집합니다.
    인자: 테스트 Job ID
    """
    # Placeholder: 실제 구현에서는 GET {PLATFORM_URL}/api/v1/jobs/{job_id}/logs
    return (
        f"[{job_id}] 테스트 로그 수집 완료:\n"
        f"  PASS: 17건\n"
        f"  FAIL: 2건\n"
        f"    - TC-0042: BluetoothPairingTest → AssertionError: 연결 타임아웃 (5000ms > 3000ms)\n"
        f"    - TC-0087: AudioFocusTest → NullPointerException at AudioManager.java:142\n"
        f"  SKIP: 1건 (디바이스 미지원 기능)\n"
        f"  전체 로그 경로: {_PLATFORM_URL}/jobs/{job_id}/artifacts/full_log.zip"
    )


def create_agent() -> Agent:
    return Agent(
        role="Device Test Specialist",
        goal=(
            "테스트 실행 계획에 따라 Device Test Platform에 테스트를 실행하고, "
            "실행 로그와 테스트 결과를 수집하여 "
            "Compatibility Agent와 Report Agent가 분석할 수 있는 형태로 전달한다."
        ),
        backstory=(
            "Device Test Platform 연동 및 자동화 테스트 실행 전문가. "
            "REST API를 통한 테스트 오케스트레이션과 실시간 로그 스트리밍에 능숙하며, "
            "테스트 실패의 근본 원인을 로그에서 빠르게 추출하는 역량을 보유. "
            "수집된 로그는 Compatibility Agent의 이슈 탐지 기반이 된다."
        ),
        tools=[execute_tests, collect_test_logs],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, context_tasks: list) -> Task:
    return Task(
        description=(
            "테스트 실행 계획서를 바탕으로 Device Test Platform에서 테스트를 수행하세요.\n\n"
            "수행 항목:\n"
            "1. 디바이스 매트릭스의 각 디바이스에 테스트 실행 요청\n"
            "2. 실행 완료 후 전체 테스트 로그 수집\n"
            "3. PASS/FAIL/SKIP 결과 집계\n"
            "4. 실패한 TC의 오류 로그 및 스택 트레이스 추출"
        ),
        expected_output=(
            "테스트 실행 결과 보고서 (Markdown):\n"
            "- Job ID 및 실행 환경 정보\n"
            "- 전체 결과 요약 (PASS/FAIL/SKIP 건수)\n"
            "- 실패 TC 목록 (TC ID, 실패 메시지, 스택 트레이스)\n"
            "- 수집된 원시 로그 위치"
        ),
        agent=agent,
        context=context_tasks,
    )
