
import json

def score_accuracy(answer):
    return 1 if len(answer) > 10 else 0

def score_clarity(answer):
    return 1 if "." in answer else 0

def score_relevance(question, answer):
    return 1 if question.split()[0].lower() in answer.lower() else 0

def evaluate_response(q,a):
    acc = score_accuracy(a)
    clr = score_clarity(a)
    rel = score_relevance(q,a)
    total = acc + clr + rel

    if total == 3:
        label = "Good"
    elif total == 2:
        label = "Average"
    else:
        label = "Poor"

    return {
        "accuracy": acc,
        "clarity": clr,
        "relevance": rel,
        "total_score": total,
        "label": label
    }

def main():
    with open("responses.json") as f:
        data = json.load(f)

    results = []

    for item in data:
        result = evaluate_response(item["question"], item["answer"])
        item.update(result)
        results.append(item)

    with open("results.json","w") as f:
        json.dump(results,f,indent=4)

    print("Evaluation completed with multi-metric scoring.")

if __name__ == "__main__":
    main()
