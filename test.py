import random

# Markov Decision Process for an English Exam
# States - at start, looking at question X, finished
# Choices - Answer with ease, because known. Struggle to answer, skip, review.


class EnglishExamMDP:
    def __init__(self):
        self.states = ["Q1", "Q2", "Q3", "Q4", "Q5", "exam_complete", "give_up", "out_of_time"]
        self.actions = ["answer", "skip", "review"]

        # Question-specific probabilities
        self.question_probs = {
            "Q1": {"correct": 0.7, "skip": 0.1, "struggle": 0.15},
            "Q2": {"correct": 0.6, "skip": 0.12, "struggle": 0.23},
            "Q3": {"correct": 0.5, "skip": 0.15, "struggle": 0.3},
            "Q4": {"correct": 0.4, "skip": 0.18, "struggle": 0.37},
            "Q5": {"correct": 0.3, "skip": 0.2, "struggle": 0.45}
        }

        # Time required for correct answers, distributed across 60 minutes
        self.question_times = {
            "Q1": 8, "Q2": 10, "Q3": 12, "Q4": 14, "Q5": 16
        }

        self.question_marks = {
            "Q1": 5, "Q2": 10, "Q3": 10, "Q4": 25, "Q5": 50
        }

        self.review_probability = 0.1  # Constant probability of reviewing
        self.review_boost = 0.15  # Reviewing increases correctness probability
        self.max_time = 80  # Exam time limit

        self.state = "Q1"  # Start at first question
        self.total_time = 0
        self.total_confidence = 0
        self.total_score = 0
        self.struggled = 0
        self.skipped = 0
        self.reviewed = 0

    def apply_review(self, question):
        """Boost correctness probability when a question is reviewed"""
        if question in self.question_probs:
            self.question_probs[question]["correct"] = min(1.0, self.question_probs[question]["correct"] + self.review_boost)
        self.total_time += 3  # Reviewing costs 3 minutes

    def step(self, action):
        """Executes one step in the Markov model"""
        if self.state in ["exam_complete", "give_up"]:
            return  # Exam is finished

        if self.total_time >= self.max_time:
            print(f"Time limit reached ({self.max_time} mins). Submitting exam.")
            self.state = "exam_complete"
            return

        if action == "review":
            self.apply_review(self.state)
            print(f"Reviewed {self.state}. Increased correctness probability.")
            self.reviewed+=1
            return  # Stay in the same state after reviewing

        # Get probabilities for current question
        probs = self.question_probs.get(self.state, {})
        outcome = random.choices(["correct", "skip", "struggle"], 
                                 [probs["correct"], probs["skip"], probs["struggle"]])[0]

        # Handle outcome
        if outcome == "correct":
            self.total_score += self.question_marks.get(self.state, 20)
            self.total_time += self.question_times.get(self.state, 12)
            self.state = f"Q{int(self.state[1]) + 1}" if self.state != "Q5" else "exam_complete"
            self.total_confidence +=1

        elif outcome == "skip":
            self.state = f"Q{int(self.state[1]) + 1}" if self.state != "Q5" else "exam_complete"
            self.skipped+=1

        elif outcome == "struggle":
            self.total_time += 5  # Extra 5 minutes for struggling
            self.total_confidence -= 3
            print(f"Struggling on {self.state}. Time: {self.total_time}, Confidence Loss: {self.total_confidence}")
            self.struggled+=1

        print(f"Action: {action}, Outcome: {outcome}, Next State: {self.state}, Score: {self.total_score}, Time: {self.total_time}, Confidence Loss: {self.total_confidence}\n\n")

        # Check stopping conditions
        if self.total_confidence < -9:
            print(f"Confidence TOO LOW AT ({self.total_confidence}), giving up!")
            self.state = "give_up"

    def run_exam(self):
        """Simulates the entire exam as a Markov process"""
        while self.state not in ["exam_complete", "give_up", "out_of_time"]:
            if self.total_time >= self.max_time:
                print(f"Time limit reached ({self.max_time} mins). Submitting exam.")
                self.state = "out_of_time"
                break

            if random.random() < self.review_probability:
                action = "review"
            else:
                action = "answer"

            self.step(action)

        print(f"Final State: {self.state}, Total Time: {self.total_time}, Score: {self.total_score}, Confidence Loss: {self.total_confidence}")
        return self.total_score, self.total_time, self.total_confidence, self.state, self.skipped, self.reviewed, self.struggled

# Run multiple trials
def run_multiple_trials(num_trials=1000):
    total_scores = []
    total_times = []
    total_confidence = 0
    total_skipped = 0
    total_reviewed = 0
    total_struggled = 0
    skipped = 0
    reviewed = 0
    struggled = 0
    outcomes = {}

    for _ in range(num_trials):
        exam = EnglishExamMDP()
        score, time_used, confidence, state, skipped, reviewed, struggled = exam.run_exam()
        total_scores.append(score)
        total_times.append(time_used)
        outcomes[state] = outcomes.get(state, 0) + 1
        total_confidence+=confidence
        total_skipped+=skipped
        total_reviewed+=reviewed
        total_struggled+=struggled

    # Compute averages
    avg_score = sum(total_scores) / num_trials
    avg_time = sum(total_times) / num_trials
    skipped_rate = (total_skipped / (num_trials*5)) * 100
    reviewed_rate = (total_reviewed / (num_trials*5)) * 100
    struggle_rate = (total_struggled / (num_trials*5)) * 100
    

    # Output results
    print(f"Trials: {num_trials}")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Average Time Used: {avg_time:.2f} minutes")
    print(f"Skipped Rate: {skipped_rate:.2f}% (questions skipped overall)")
    print(f"Review Rate: {reviewed_rate:.2f}% (questions reviewed overall)")
    print(f"Struggle Rate: {struggle_rate:.2f}% (struggle overall)")
    print(outcomes)



# Run exam
#exam_mdp = EnglishExamMDP()
#exam_mdp.run_exam()

# Run simulation
run_multiple_trials(1000)