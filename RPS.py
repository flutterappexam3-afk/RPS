import random

def player(prev_play,
           opponent_history=[],
           my_history=[],
           state={"bot": None}):

    # Reset histories when a new match starts
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        state["bot"] = None

    if prev_play:
        opponent_history.append(prev_play)

    # ---------- Detect opponent ----------
    if len(opponent_history) >= 10 and state["bot"] is None:

        # Quincy repeats R R P P S S
        quincy_pattern = ["R", "R", "P", "P", "S", "S"]

        matches = True
        for i, move in enumerate(opponent_history[:10]):
            if move != quincy_pattern[i % 6]:
                matches = False
                break

        if matches:
            state["bot"] = "quincy"

        # Kris always counters your previous move
        elif len(my_history) >= 5:
            counter = {"R": "P", "P": "S", "S": "R"}
            good = 0
            for i in range(1, min(len(my_history), len(opponent_history))):
                if opponent_history[i] == counter[my_history[i - 1]]:
                    good += 1
            if good >= len(my_history) * 0.8:
                state["bot"] = "kris"

        # Abbey predicts based on your history
        else:
            state["bot"] = "abbey"

    # ---------- Play strategy ----------

    # First move
    if len(my_history) == 0:
        move = "R"

    elif state["bot"] == "quincy":
        pattern = ["R", "R", "P", "P", "S", "S"]
        next_move = pattern[len(opponent_history) % 6]
        beat = {"R": "P", "P": "S", "S": "R"}
        move = beat[next_move]

    elif state["bot"] == "kris":
        # Kris counters our previous move
        # So play the move that beats Kris's expected counter
        beat = {"R": "P", "P": "S", "S": "R"}
        lose = {"R": "S", "P": "R", "S": "P"}

        expected = beat[my_history[-1]]
        move = beat[expected]

    else:
        # Anti-Mrugesh / Abbey
        if len(opponent_history) < 10:
            move = random.choice(["R", "P", "S"])
        else:
            last10 = opponent_history[-10:]

            counts = {
                "R": last10.count("R"),
                "P": last10.count("P"),
                "S": last10.count("S")
            }

            prediction = max(counts, key=counts.get)
            beat = {"R": "P", "P": "S", "S": "R"}
            move = beat[prediction]

    my_history.append(move)
    return move
