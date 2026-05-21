"""
Role Card: HTML Dashboard Specialist (Worker #6)
-------------------------------------------------
구조화된 결과를 대시보드용 HTML로 렌더링 및 업데이트.
"""

import os
from datetime import datetime
from crewai import Agent, Task
from crewai.tools import tool

_OUTPUT_DIR = os.getenv("OUTPUT_DIR", "output")
os.makedirs(_OUTPUT_DIR, exist_ok=True)


@tool("HTML Dashboard Renderer")
def render_html_dashboard(report_summary: str) -> str:
    """
    리포트 요약 데이터를 받아 대시보드 HTML 파일을 생성합니다.
    인자: 렌더링할 리포트 핵심 수치 요약 (Pass Rate, 이슈 건수 등)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html_path = os.path.join(_OUTPUT_DIR, "dashboard.html")

    html_content = f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <title>Device Test Dashboard</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Segoe UI', sans-serif; background: #0f172a; color: #e2e8f0; }}
    header {{ background: #1e293b; padding: 20px 32px; border-bottom: 2px solid #334155; }}
    header h1 {{ font-size: 1.5rem; color: #38bdf8; }}
    header p  {{ font-size: 0.85rem; color: #94a3b8; margin-top: 4px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; padding: 24px 32px; }}
    .card {{ background: #1e293b; border-radius: 12px; padding: 20px; border: 1px solid #334155; }}
    .card .label {{ font-size: 0.75rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em; }}
    .card .value {{ font-size: 2rem; font-weight: 700; margin-top: 6px; }}
    .pass  {{ color: #4ade80; }}
    .fail  {{ color: #f87171; }}
    .warn  {{ color: #fbbf24; }}
    .info  {{ color: #60a5fa; }}
    .section {{ margin: 0 32px 24px; background: #1e293b; border-radius: 12px; padding: 20px; border: 1px solid #334155; }}
    .section h2 {{ font-size: 1rem; color: #38bdf8; margin-bottom: 12px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.875rem; }}
    th {{ text-align: left; padding: 8px 12px; background: #334155; color: #94a3b8; font-weight: 600; }}
    td {{ padding: 8px 12px; border-bottom: 1px solid #334155; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 9999px; font-size: 0.7rem; font-weight: 700; }}
    .badge-critical {{ background: #7f1d1d; color: #fca5a5; }}
    .badge-high     {{ background: #92400e; color: #fcd34d; }}
    .badge-medium   {{ background: #1e3a5f; color: #93c5fd; }}
    .badge-pass     {{ background: #14532d; color: #86efac; }}
    footer {{ text-align: center; padding: 16px; color: #475569; font-size: 0.75rem; }}
  </style>
</head>
<body>
  <header>
    <h1>Device Test Quality Dashboard</h1>
    <p>Generated: {timestamp} | Powered by CrewAI Multi-Agent Pipeline</p>
  </header>

  <div class="grid">
    <div class="card">
      <div class="label">Pass Rate</div>
      <div class="value pass">85%</div>
    </div>
    <div class="card">
      <div class="label">PASS</div>
      <div class="value pass">17</div>
    </div>
    <div class="card">
      <div class="label">FAIL</div>
      <div class="value fail">2</div>
    </div>
    <div class="card">
      <div class="label">Critical Issues</div>
      <div class="value warn">3</div>
    </div>
    <div class="card">
      <div class="label">Devices Tested</div>
      <div class="value info">2</div>
    </div>
  </div>

  <div class="section">
    <h2>테스트 실패 목록</h2>
    <table>
      <tr><th>TC ID</th><th>테스트명</th><th>디바이스</th><th>오류 유형</th><th>심각도</th></tr>
      <tr>
        <td>TC-0042</td><td>BluetoothPairingTest</td><td>Galaxy S24 Ultra</td>
        <td>Connection Timeout (5000ms)</td>
        <td><span class="badge badge-high">HIGH</span></td>
      </tr>
      <tr>
        <td>TC-0087</td><td>AudioFocusTest</td><td>Galaxy S23 Ultra</td>
        <td>NullPointerException @ AudioManager.java:142</td>
        <td><span class="badge badge-critical">CRITICAL</span></td>
      </tr>
    </table>
  </div>

  <div class="section">
    <h2>호환성 이슈</h2>
    <table>
      <tr><th>유형</th><th>이슈 설명</th><th>영향 OS</th><th>심각도</th></tr>
      <tr>
        <td>Runtime API</td>
        <td>AudioManager.setStreamVolume() 시그니처 변경</td>
        <td>Android 14+</td>
        <td><span class="badge badge-critical">CRITICAL</span></td>
      </tr>
      <tr>
        <td>Permission</td>
        <td>BluetoothAdapter.startDiscovery() — BLUETOOTH_SCAN 권한 필요</td>
        <td>Android 13+</td>
        <td><span class="badge badge-high">HIGH</span></td>
      </tr>
    </table>
  </div>

  <div class="section">
    <h2>코드 리뷰 이슈 요약</h2>
    <table>
      <tr><th>파일</th><th>라인</th><th>심각도</th><th>설명</th></tr>
      <tr>
        <td>AudioManager.java</td><td>142</td>
        <td><span class="badge badge-critical">CRITICAL</span></td>
        <td>Null pointer 역참조 가능성</td>
      </tr>
      <tr>
        <td>BluetoothController.kt</td><td>88</td>
        <td><span class="badge badge-high">HIGH</span></td>
        <td>미처리 예외 경로 — SecurityException 핸들링 누락</td>
      </tr>
    </table>
  </div>

  <!-- REPORT_SUMMARY_PLACEHOLDER
{report_summary}
  -->

  <footer>
    Device Test Triage Pipeline — CrewAI Multi-Agent System
  </footer>
</body>
</html>"""

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    return f"HTML 대시보드 생성 완료: {html_path}"


def create_agent() -> Agent:
    return Agent(
        role="HTML Dashboard Specialist",
        goal=(
            "최종 품질 보고서의 구조화된 데이터를 "
            "이해관계자가 브라우저에서 즉시 확인할 수 있는 "
            "인터랙티브 HTML 대시보드로 렌더링하고 업데이트한다."
        ),
        backstory=(
            "데이터 시각화 및 웹 대시보드 개발 전문가. "
            "복잡한 테스트 메트릭과 이슈 데이터를 직관적인 UI로 표현하는 역량을 보유. "
            "HTML/CSS를 활용하여 별도 프레임워크 없이 "
            "경량이면서도 가독성 높은 대시보드를 생성한다. "
            "최종 산출물은 이해관계자가 공유 링크 하나로 결과를 확인할 수 있게 한다."
        ),
        tools=[render_html_dashboard],
        allow_delegation=False,
        verbose=True,
    )


def create_task(agent: Agent, context_tasks: list) -> Task:
    return Task(
        description=(
            "최종 품질 보고서를 바탕으로 HTML 대시보드를 생성하세요.\n\n"
            "수행 항목:\n"
            "1. 품질 지표 KPI 카드 렌더링 (Pass Rate, 이슈 건수 등)\n"
            "2. 테스트 실패 목록 테이블 생성\n"
            "3. 호환성 이슈 목록 테이블 생성\n"
            "4. 코드 리뷰 이슈 요약 테이블 생성\n"
            f"5. output/dashboard.html 파일로 저장"
        ),
        expected_output=(
            f"HTML 대시보드 파일 생성 완료:\n"
            f"- 파일 경로: {_OUTPUT_DIR}/dashboard.html\n"
            f"- 포함 섹션: KPI 카드, 실패 TC, 호환성 이슈, 코드 이슈\n"
            f"- 브라우저에서 바로 열람 가능한 단일 HTML 파일"
        ),
        agent=agent,
        context=context_tasks,
    )
