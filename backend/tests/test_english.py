from concurrent.futures import ThreadPoolExecutor

from flask import Flask

from app.services.zep_tools import AgentInterview, InterviewResult
from app.utils.locale import get_language_instruction, get_locale, set_locale, t


def test_english_is_used_for_missing_and_unsupported_locales():
    app = Flask(__name__)
    for headers in ({}, {"Accept-Language": "xx-XX"}, {"Accept-Language": "en-US"}):
        with app.test_request_context(headers=headers):
            assert get_locale() == "en"
            assert t("common.ready") == "Ready"
            assert get_language_instruction() == "Please respond in English."

    with ThreadPoolExecutor(max_workers=1) as worker:
        assert worker.submit(get_locale).result() == "en"
        worker.submit(set_locale, "xx").result()
        assert worker.submit(get_locale).result() == "en"


def test_interview_markers_and_quotes():
    answer = "I will attend the meeting tomorrow."
    interview = AgentInterview(
        agent_name="Sam",
        agent_role="Student",
        agent_bio="Class representative",
        question="1. What will you do?",
        response=f"[Twitter response]\nQuestion 1: {answer}",
        key_quotes=["Question 1: What will you do?", answer],
    )
    report = InterviewResult(
        interview_topic="Meeting",
        interview_questions=[interview.question],
        interviews=[interview],
        interviewed_count=1,
        total_agents=2,
        summary="One student plans to attend.",
    ).to_text()
    assert "**Interviewees:** 1 / 2" in report
    assert "#### Interview #1: Sam" in report
    assert f'**Key quotes:**\n> "{answer}"' in report
    assert '> "Question' not in report
    assert "### Interview summary and key insights" in report
