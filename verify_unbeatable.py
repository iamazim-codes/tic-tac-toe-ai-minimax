"""Plays every possible sequence of human moves against the AI and counts the results."""
import tictactoe_ai as t


def run(board):
    results = {"AI wins": 0, "Draws": 0, "Human wins": 0}

    def human_turn(b):
        won, _ = t.winner(b)
        if won or t.is_full(b):
            results["AI wins" if won == t.AI else "Human wins" if won == t.HUMAN else "Draws"] += 1
            return
        for i in range(9):
            if b[i] == t.EMPTY:
                nb = b[:]
                nb[i] = t.HUMAN
                if t.winner(nb)[0] or t.is_full(nb):
                    human_turn(nb)
                else:
                    nb[t.best_move(nb)[0]] = t.AI
                    human_turn(nb)

    human_turn(board)
    return results


print("Human moves first:", run([t.EMPTY] * 9))
b = [t.EMPTY] * 9
b[t.best_move(b)[0]] = t.AI
print("AI moves first   :", run(b))
