"""Implement generic BFS, DFS, UCS, greedy, and A*; shared helpers are allowed."""

from campus.contracts import Node, reconstruct
from collections import deque


def BreadthFirstSearch(problem, initial_state):
    # goal ==start am4y
    if problem.is_goal(initial_state):
        return []
    queue = deque()     # (state, list of actions that lead here)
    queue.append((initial_state, []))
    seen_states = set() #for representing in graph way state we pass once it is done 
    seen_states.add(initial_state)
    
    while len(queue) > 0:
        current_state, path_so_far = queue.popleft() #oldest item is out fifo
        legal_actions = problem.get_actions(current_state)
        for action in legal_actions:
            next_state = problem.get_successor(current_state, action)
            if next_state in seen_states: #state fe set aslan 
                continue
            new_path = path_so_far + [action]
            if problem.is_goal(next_state): #4of state deh goal wala la2
                return new_path

            seen_states.add(next_state)
            queue.append((next_state, new_path))

    return None


def DepthFirstSearch(problem, initial_state):
    if problem.is_goal(initial_state): #nfs el kalam
        return []
    stack = []
    stack.append((initial_state, []))

    expanded_states = set()

    while len(stack) > 0:
        current_state, path_so_far = stack.pop() #lifo take newset item out 
        if current_state in expanded_states: #law l2etha f set skip
            continue
        if problem.is_goal(current_state):
            return path_so_far
        expanded_states.add(current_state)
        legal_actions = problem.get_actions(current_state)
        for action in legal_actions:
            next_state = problem.get_successor(current_state, action)
            if next_state not in expanded_states:
                new_path = path_so_far + [action]
                stack.append((next_state, new_path))

    return None


def UniformCostSearch(problem, initial_state):
    raise NotImplementedError("Implement UCS")


def AStarSearch(problem, initial_state, heuristic):
    raise NotImplementedError("Implement A*")


def BestFirstSearch(problem, initial_state, heuristic):
    raise NotImplementedError("Implement greedy best-first search")


def solve(problem, algorithm="astar", heuristic=None):
    """Supplied dispatcher; implement the five entry points above."""
    functions = {"bfs": BreadthFirstSearch, "dfs": DepthFirstSearch, "ucs": UniformCostSearch, "greedy": BestFirstSearch, "astar": AStarSearch}
    if algorithm not in functions:
        raise ValueError(algorithm)
    initial_state = problem.get_initial_state()
    if algorithm in {"greedy", "astar"}:
        estimate = heuristic or (lambda state: 0)
        return functions[algorithm](problem, initial_state, lambda current_problem, state: estimate(state))
    return functions[algorithm](problem, initial_state)
