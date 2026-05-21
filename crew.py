"""
Crew 조립: Device Test Triage Multi-Agent Pipeline
---------------------------------------------------
Manager(계층 조율) + Worker 6명이 순차 파이프라인으로 동작.

실행 흐름:
  Code Review → Test Planning → Device Test → Compatibility → Report → HTML Dashboard
"""

from crewai import Crew, Process

from build_manager import create_manager
import workers.code_review_worker as cr
import workers.test_planning_worker as tp
import workers.device_test_worker as dt
import workers.compat_worker as co
import workers.report_worker as rp
import workers.html_worker as ht


def build_crew(source_diff: str) -> Crew:
    manager        = create_manager()
    code_reviewer  = cr.create_agent()
    test_planner   = tp.create_agent()
    device_tester  = dt.create_agent()
    compat_checker = co.create_agent()
    reporter       = rp.create_agent()
    html_renderer  = ht.create_agent()

    task_code_review  = cr.create_task(code_reviewer, source_diff)
    task_test_plan    = tp.create_task(test_planner,   [task_code_review])
    task_device_test  = dt.create_task(device_tester,  [task_test_plan])
    task_compat       = co.create_task(compat_checker, [task_device_test])
    task_report       = rp.create_task(reporter,       [task_code_review, task_device_test, task_compat])
    task_html         = ht.create_task(html_renderer,  [task_report])

    return Crew(
        agents=[code_reviewer, test_planner, device_tester, compat_checker, reporter, html_renderer],
        tasks=[task_code_review, task_test_plan, task_device_test, task_compat, task_report, task_html],
        manager_agent=manager,
        process=Process.hierarchical,
        verbose=True,
    )


def run(source_diff: str) -> str:
    crew = build_crew(source_diff)
    result = crew.kickoff()
    return result.raw
