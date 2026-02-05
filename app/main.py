from agents.date_checker import run_date_checks
from agents.llm_explainer import explain_summary


def main():
    input_file = "data/input/test.csv"

    print("\n=== Running Date Integrity Checks ===\n")

    summary = run_date_checks(input_file)

    print("Check Summary:")
    for key, value in summary.items():
        print(f" - {key}: {value}")

    print("\n=== AI Explanation (Local LLM) ===\n")

    explanation = explain_summary(summary)
    print(explanation)


if __name__ == "__main__":
    main()
