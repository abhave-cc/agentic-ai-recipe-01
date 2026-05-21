def choose_tool(goal: str) -> str:
    goal_lower = goal.lower()

    if "weather" in goal_lower:
        return "weather_tool"

    if "calculate" in goal_lower or "add" in goal_lower:
        return "calculator_tool"

    return "general_response_tool"


def run_tool(tool_name: str, goal: str) -> str:
    if tool_name == "weather_tool":
        return "I would call a weather API here."

    if tool_name == "calculator_tool":
        return "I would call a calculator tool here."

    return f"I can help with: {goal}"


def agent_loop(goal: str) -> dict:
    tool = choose_tool(goal)
    result = run_tool(tool, goal)

    return {
        "goal": goal,
        "selected_tool": tool,
        "result": result
    }