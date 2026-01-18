# Prisoner's Dilemma Programming Contest

## Problem Statement

You are challenged to implement a winning strategy for the classic **Prisoner's Dilemma** game in game theory. Two programs compete against each other over multiple turns, and each program must decide whether to **cooperate** or **defect** on every turn.

### Scoring System

The points awarded for each turn depend on what both programs choose:

| Program 1 | Program 2 | Program 1 Points | Program 2 Points |
|-----------|-----------|------------------|------------------|
| Cooperate | Cooperate | 3                | 3                |
| Cooperate | Defect    | 0                | 5                |
| Defect    | Cooperate | 5                | 0                |
| Defect    | Defect    | 1                | 1                |

### Key Insights

- **Mutual Cooperation**: Best collective outcome (6 total points)
- **Betrayal**: Highest individual gain (5 points) but at expense of opponent (0 points)
- **Mutual Defection**: Worst collective outcome (2 total points)
- **The Dilemma**: Defecting always yields higher immediate payoff, but mutual cooperation yields better long-term results

## Goal

**Your objective**: Implement the `program1_cooperate()` method to maximize Program 1's total points over 500 turns.

Currently, both programs use a random strategy. Your challenge is to develop a smarter strategy that can:
- Exploit predictable opponents
- Adapt to different opponent strategies
- Build and maintain cooperation when beneficial
- Protect against exploitation

## Contest Rules

1. You may **ONLY** modify the `program1_cooperate()` method in `GameManager.py`
2. Your function must return `True` (cooperate) or `False` (defect)
3. You have access to the game's history through `self.prev_turns`:
   - `self.prev_turns['program1']`: List of your previous moves
   - `self.prev_turns['program2']`: List of opponent's previous moves
   - `self.prev_turns['total']`: Current scores `[program1_score, program2_score]`
4. You have access to `self.turn_count`: Current turn number
5. You have access to `self.turn_limit`: Total number of turns (default: 500)
6. No external libraries beyond Python standard library
7. No modification of any other methods or game logic

## Instructions

### Running the Game

1. Execute the game manager:
```bash
python GameManager.py
```

2. Enter the number of turns when prompted (default: 500)

3. If a previous game exists, you'll be asked whether to flush the results

4. The game will run all turns and display:
   - Total points for each program
   - The winner

### Implementing Your Strategy

Edit the `program1_cooperate()` method in `GameManager.py`:

```python
def program1_cooperate(self) -> bool:
    # Your strategy here
    # Return True to cooperate, False to defect
    
    # Example: Access game history
    # my_previous_moves = self.prev_turns['program1']
    # opponent_previous_moves = self.prev_turns['program2']
    # my_score, opponent_score = self.prev_turns['total']
    # current_turn = self.turn_count
    
    return True  # or False
```

### Famous Strategies to Consider

1. **Always Cooperate**: Always return `True` (naive but trusting)
2. **Always Defect**: Always return `False` (exploitative)
3. **Tit-for-Tat**: Cooperate first, then copy opponent's last move
4. **Tit-for-Two-Tats**: Only defect after opponent defects twice in a row
5. **Grudger**: Cooperate until opponent defects once, then always defect
6. **Random**: Current implementation (baseline to beat)
7. **Pavlov (Win-Stay, Lose-Shift)**: Repeat last move if it scored well, change if not

Your strategy can be more sophisticated than these examples!

## Evaluation

Your success will be measured by:
1. **Primary**: Total points accumulated by Program 1
2. **Bonus**: Strategy robustness against different opponent strategies
3. **Extra Credit**: Strategy simplicity and elegance

## Tips for Success

- **Analyze history**: Look at patterns in opponent behavior
- **Adapt**: Different opponents require different strategies
- **Balance**: Find the sweet spot between cooperation and self-protection
- **Early game matters**: First few moves can set the tone
- **Endgame strategy**: Consider how behavior might change near turn limit
- **Test extensively**: Try your strategy against various opponent behaviors

## Files

- `GameManager.py`: Main game logic and where you implement your strategy
- `prev_turns.json`: Stores game history (created automatically)

## Background: The Prisoner's Dilemma

This game models many real-world scenarios:
- Business competition vs. cooperation
- International relations and treaties
- Environmental cooperation (tragedy of the commons)
- Software license cooperation (open source vs. proprietary)

The dilemma demonstrates that individual rationality (defecting) can lead to worse collective outcomes than cooperation, yet cooperation requires trust and reciprocity.

## Winning

Beat the baseline random strategy consistently, and strive to achieve the highest possible score against a variety of opponent strategies. The best strategies often involve:
- Being nice (cooperate initially)
- Being forgiving (don't hold grudges forever)
- Being retaliatory (punish defection)
- Being clear (make your pattern obvious to encourage cooperation)

Good luck, and may the best strategy win!
