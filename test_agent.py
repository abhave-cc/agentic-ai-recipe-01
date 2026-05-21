from agent import choose_tool, agent_loop


def test_weather_goal_selects_weather_tool():
    assert choose_tool("What is the weather today?") == "weather_tool"


def test_calculation_goal_selects_calculator_tool():
    assert choose_tool("Calculate 2 + 2") == "calculator_tool"


def test_agent_loop_returns_result():
    response = agent_loop("Help me plan my day")
    assert response["selected_tool"] == "general_response_tool"
    assert "result" in response