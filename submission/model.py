"""Implement the planning rules yourself; no world implementation is supplied."""

from campus.contracts import Problem, WorldState


ACTIONS = ("UP", "RIGHT", "DOWN", "LEFT")
MOVES = {"UP": (-1, 0), "RIGHT": (0, 1), "DOWN": (1, 0), "LEFT": (0, -1)}

class CampusProblem(Problem):
    def __init__(self, specification):
        self.map = specification

    def get_initial_state(self):
        row, column = self.map.start
        return (row, column, False)

    def describe(self, state): #changing tuple shape to be like needed format
        row, column, has_key = state
        return WorldState(row, column, has_key)

    def is_goal(self, state):
        row, column, has_key = state
        if (row, column) != self.map.goal:
            return False
        return self.map.pickup is None or has_key

    def get_actions(self, state):
        if self.is_goal(state):
            return []
        row, column, has_key = state
        actions = []
        for action in ACTIONS:
            afected_row, afected_column = MOVES[action]
            newrow, newcolumn = row + afected_row, column + afected_column
            if not (0 <= newrow < self.map.height and 0 <= newcolumn < self.map.width):
                continue
            tile = self.map.rows[newrow][newcolumn]
            if tile == "#":
                continue
            if tile == "D" and not has_key:
                continue
            actions.append(action)
        return actions

    def get_successor(self, state, action):
        row, column, has_key = state
        affected_row, affected_column = MOVES[action]
        newrow, newcolumn = row + affected_row, column + affected_column
        if (newrow, newcolumn) == self.map.pickup:
            has_key = True
        return (newrow, newcolumn, has_key)

    def get_cost(self, state, action): #cost caluated from position i will take not one im in
        row, column, _ = state
        affected_row, affected_column = MOVES[action]
        tile = self.map.rows[row + affected_row][column + affected_column]
        return 5 if tile == "w" else 1
