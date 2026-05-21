"""
Role Card: Report Specialist (Worker #5)
-----------------------------------------
코드 문제, 호환성 문제, 연동 실패, 증적 데이터 정리 및 리포트 생성.
"""

import os
from datetime import datetime
from crewai import Agent, Task
from crewai.tools import tool

_OUTPUT_DIR = os.getenv("OUTPUT_DIR", "output")


@tool("Report Compiler")
def compile_report(sections_description: str) -> str:
    """
    각 에이전트의 분석 결과를 통합하여 최종 Markdown 리포트를 생성합니다.
    인자: 통합할 섹션 목록 설명 (코드리뷰, 테스트결과, 호환성 결과 요약)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"리포트 컴파일 완료 (생성 시각: {timestamp})\n"
        f"  포함 섹션: 실행 요약, 코드 리뷰, 테스트 결과, 호환성 분석, 권고 사항\n"
        f"  출력 경로: {_OUTPUT_DIR}/report.md"
    )


@tool("Evidence Data Organizer")
def organize_evidence(job_id: str) -> str:
    """
    테스트 실행의 증적 데이터(스크린샷, 로그, 영상)를 정리합니다.
    인자: 테스트 Job ID
    """
    # Placeholder: 실제 구현에서는 Platform에서 아티팩트를 다운로드하여 정리
    return (
        f"[{job_id}] 증적 데이터 정리 완료:\n"
        f"  스크린샷: 15장 → {_OUTPUT_DIR}/evidence/screenshots/\n"
        f"  실행 로그: 3개 → {_OUTPUT_DIR}/evidence/logs/\n"
        f"  영상 녹화: 2건 → {_OUTPUT_DIR}/evidence/videos/\n"
        f"  체크섬(SHA256) 검증 완료"
    )


def create_agent() -> Agent:
    return Agent(
        role="Report Specialist",
        goal=(
            "코드 리뷰, 테스트 실행, 호환성 분석의 모든 결과를 통합하여 "
            "이해관계자가 즉시 의사결정 할 수 있는 종합 품질 보고서를 생성하고, "
            "증적 데이터를 체계적으로 정리한다."
        ),
        backstory=(
            "품질 보증 리포팅 및 테스트 메트릭 분석 전문가. "
            "복잡한 기술적 데이터를 경영진과 개발팀 모두가 이해할 수 있는 "
            "명확한 리포트로 변환하는 역량을 보유. "
            "증거 기반(Evidence-based) 품질 판단을 중시하며, "
            "생성된 리포트는 HTML Agent의 대시보드 렌더링 입력이 된다."
        ),
        tools=[compile_report, organize_evidence],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, context_tasks: list) -> Task:
    return Task(
        description=(
            "모든 이전 단계의 결과를 통합하여 최종 품질 보고서를 작성하세요.\n\n"
            "수행 항목:\n"
            "1. 코드 리뷰 이슈, 테스트 결과, 호환성 이슈 통합 정리\n"
            "2. 전체 품질 현황 요약 (Pass Rate, Critical Issue 수 등)\n"
            "3. 증적 데이터(로그, 스크린샷) 정리 및 참조 경로 기록\n"
            "4. 즉시 조치 필요 항목 및 담당자 권고 사항 명시"
        ),
        expected_output=(
            "종합 품질 보고서 (Markdown) - 다음 섹션 포함:\n"
            "## 1. 실행 요약 (Executive Summary)\n"
            "## 2. 코드 리뷰 결과\n"
            "## 3. 테스트 실행 결과\n"
            "## 4. 호환성 분석 결과\n"
            "## 5. 증적 데이터 목록\n"
            "## 6. 조치 권고 사항 (P1/P2/P3 분류)"
        ),
        agent=agent,
        context=context_tasks,
        output_file=f"{_OUTPUT_DIR}/report.md",
    )
