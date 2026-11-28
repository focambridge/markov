# markov

Two small experiments in modelling how a candidate works through an exam as a Markov decision process, using random simulation.

## test.py: exam simulation

Simulates a candidate taking a five-question English exam, then repeats the simulation 1,000 times and reports averages.

**Questions.** Later questions are harder, worth more marks and take longer. Each question also has weights for skipping and struggling; the three weights are normalised when an outcome is drawn.

| Question | Weight for a correct answer | Marks | Time if answered correctly |
|---|---|---|---|
| Q1 | 0.70 | 5 | 8 min |
| Q2 | 0.60 | 10 | 10 min |
| Q3 | 0.50 | 10 | 12 min |
| Q4 | 0.40 | 25 | 14 min |
| Q5 | 0.30 | 50 | 16 min |

**Each step.** The candidate usually answers the current question. With a 10% chance they review it instead, which costs 3 minutes and raises that question's correct-answer weight by 0.15. An answer attempt has one of three outcomes:

- **Correct:** the marks and time are added, confidence rises by 1, and the candidate moves on.
- **Skip:** the candidate moves on with no marks.
- **Struggle:** 5 minutes are lost, confidence falls by 3, and the candidate stays on the same question.

**Ending.** The exam ends when the last question is passed, when confidence falls below -9 (the candidate gives up), or when the 80-minute time limit is reached.

**Output.** After 1,000 runs, the script prints:

- the average score and average time used
- skip, review and struggle rates
- a count of how each run ended: completed, gave up or out of time

```bash
python3 test.py
```

## generate_test.py: random exam parameters

Generates randomised parameters for richer versions of the simulation:

- **Base probabilities for each of five questions:** correct, incorrect, skip, struggle and review, normalised to sum to 1.
- **Confidence variants:** a "less confident" and a "more confident" version of each question's probabilities.
- **Marks:** a random allocation of 100 marks across five questions (`S1` to `S5`), weighted by each question's probability of a correct answer.

The results are printed to the terminal.

```bash
python3 generate_test.py
```

## Requirements

Python 3, standard library only.

## Licence

MIT. See [LICENSE](LICENSE).
