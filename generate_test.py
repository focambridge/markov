import random

def generate_question_probs():
    probs = {}
    for i in range(1, 6):
        q_id = f"Q{i}"
        
        # Assign a random probability to "correct" biased towards higher values
        correct = random.uniform(0.3, 0.7)  # Range controls difficulty
        incorrect = 1.0 - correct  # Everything else depends on incorrect
        
        # Adjust skip, struggle, and review
        skip = random.uniform(0.05, incorrect * 0.3)  # Small, but scales with incorrect
        struggle = random.uniform(0.05, incorrect * 0.4)  # Slightly higher than skip
        review = random.uniform(0.02, incorrect * 0.2)  # Smallest bump
        
        # Normalize to ensure the sum is 1
        total = correct + incorrect + skip + struggle + review
        correct /= total
        incorrect /= total
        skip /= total
        struggle /= total
        review /= total

        probs[q_id] = {
            "correct": round(correct, 3),
            "incorrect": round(incorrect, 3),
            "skip": round(skip, 3),
            "struggle": round(struggle, 3),
            "review": round(review, 3),
        }
    
    return probs

import random

def adjust_probs(original_probs, confidence_change):
    """Modify probabilities based on confidence change:
       - If confidence_change < 0 (less confident): lower correct, increase incorrect, skip, struggle, decrease review.
       - If confidence_change > 0 (more confident): increase correct, decrease incorrect, skip, struggle, increase review.
    """
    adjusted_probs = {}
    for q_id, probs in original_probs.items():
        correct = probs["correct"]
        incorrect = probs["incorrect"]
        skip = probs["skip"]
        struggle = probs["struggle"]
        review = probs["review"]

        change = abs(confidence_change) * 0.1  # Scale the adjustment

        # Less confident: reduce correct, increase incorrect, increase skip/struggle, reduce review
        if confidence_change < 0:
            correct -= change
            incorrect += change
            skip += change * 0.5
            struggle += change * 0.5
            review -= change * 0.5
        # More confident: increase correct, decrease incorrect, decrease skip/struggle, increase review
        elif confidence_change > 0:
            correct += change
            incorrect -= change
            skip -= change * 0.5
            struggle -= change * 0.5
            review += change * 0.5

        # Ensure values stay within bounds
        correct = max(0.05, min(correct, 0.9))
        incorrect = max(0.05, min(incorrect, 0.9))
        skip = max(0.01, min(skip, 0.2))
        struggle = max(0.01, min(struggle, 0.2))
        review = max(0.01, min(review, 0.2))

        # Normalize to sum to 1
        total = correct + incorrect + skip + struggle + review
        correct /= total
        incorrect /= total
        skip /= total
        struggle /= total
        review /= total

        adjusted_probs[f"{q_id}_lessconfident" if confidence_change < 0 else f"{q_id}_moreconfident"] = {
            "correct": round(correct, 3),
            "incorrect": round(incorrect, 3),
            "skip": round(skip, 3),
            "struggle": round(struggle, 3),
            "review": round(review, 3),
        }

    return adjusted_probs

# Generate original probabilities
original_question_probs = generate_question_probs()

def generate_stochastic_scores(original_probs):
    # Extract correct probabilities
    correct_probs = {q: probs["correct"] for q, probs in original_probs.items()}
    
    # Add a stochastic element (randomized weights around the original difficulty)
    noisy_weights = {q: prob * random.uniform(0.8, 1.2) for q, prob in correct_probs.items()}  # ±20% variation
    
    # Scale to sum to 100
    total_weight = sum(noisy_weights.values())
    scaled_scores = {q: round((weight / total_weight) * 100) for q, weight in noisy_weights.items()}
    
    # Adjust rounding to ensure total is exactly 100
    total_scaled = sum(scaled_scores.values())
    diff = 100 - total_scaled  # Difference from 100 due to rounding
    
    # Adjust a random question slightly to fix rounding issue
    if diff != 0:
        adjust_q = random.choice(list(scaled_scores.keys()))
        scaled_scores[adjust_q] += diff

    # Generate the stochastic score set in S1, S2, ... S5 format
    stochastic_scores = {
        f"S{i+1}": {"score": score, "incorrect": 0, "skip": 0, "struggle": 0, "review": 0}
        for i, (q, score) in enumerate(scaled_scores.items())
    }
    
    return stochastic_scores

stochastic_scores = generate_stochastic_scores(original_question_probs)

# Generate lessconfident and moreconfident variants
lessconfident_probs = adjust_probs(original_question_probs, confidence_change=-1)
moreconfident_probs = adjust_probs(original_question_probs, confidence_change=1)

# Combine all into one dictionary
all_question_probs = {**original_question_probs, **lessconfident_probs, **moreconfident_probs}

# Print results
for q, p in all_question_probs.items():
    print(q, p)


for q, p in stochastic_scores.items():
    print(q, p)
