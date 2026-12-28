from app.api.simulation import optimize_interview_prompt
from app.services.report_agent import SECTION_SYSTEM_PROMPT_TEMPLATE
from app.utils.locale import get_language_instruction, simulation_language


def test_language_is_scoped_to_explicit_project_header():
    requirement = "Simulation language: pt-BR\r\nDiscuss a product."
    language = simulation_language(requirement)
    assert language == "Brazilian Portuguese"
    assert language in get_language_instruction(requirement)
    prompt = optimize_interview_prompt("Example?", language)
    assert language in prompt
    assert optimize_interview_prompt(prompt, language) == prompt
    section = SECTION_SYSTEM_PROMPT_TEMPLATE.format(
        language=language, report_title="", report_summary="",
        simulation_requirement=requirement, section_title="", tools_description="",
    )
    assert "into Brazilian Portuguese" in section
    assert "into English" not in section
    for other in ("", "Simulation language: xx", "Example\n" + requirement):
        assert simulation_language(other) == "English"
        assert get_language_instruction(other) == "Please respond in English."
