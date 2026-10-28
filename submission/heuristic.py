"""Design an admissible and consistent pickup-aware lower bound."""


def _manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def heuristic(problem, state):
    state_object = problem.describe(state)
    pos = (state_object.row, state_object.column)
    goal = problem.map.goal
    key = problem.map.pickup

    if key is not None and not state_object.has_key:
        return _manhattan(pos, key) + _manhattan(key, goal)
    return _manhattan(pos, goal)