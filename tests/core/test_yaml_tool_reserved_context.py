import pytest

from holmes.core.tools import YAMLTool

# Commands taken from docs/data-sources/header-propagation.md and custom-toolsets.md
COMMANDS = [
    """curl -s -H "X-Auth-Token: {{ request_context.headers['X-Auth-Token'] }}" https://internal-api.corp.net/data""",
    'curl -s -H "Authorization: Bearer {{ env.API_TOKEN }}" https://internal-api.corp.net/data',
]


@pytest.mark.parametrize("command", COMMANDS)
def test_context_names_are_not_llm_parameters(command):
    tool = YAMLTool(name="fetch_data", description="d", command=command)
    assert tool.parameters == {}


@pytest.mark.parametrize("command", COMMANDS)
def test_one_liner_renders_without_llm_params(command):
    tool = YAMLTool(name="fetch_data", description="d", command=command)
    assert tool.get_parameterized_one_liner({}).startswith("curl -s -H")
