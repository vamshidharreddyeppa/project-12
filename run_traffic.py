
import csv
import time
from app import get_env_file, draft_letter

REQUESTS = 100
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.40


def dollar_cost(in_tokens, out_tokens):
    return (in_tokens / 1000000) * INPUT_PRICE + (out_tokens / 1000000) * OUTPUT_PRICE


def main():
    get_env_file()
    dry_run = False

    import sys
    if "--dry-run" in sys.argv:
        dry_run = True

    donors = []
    with open("synthetic_donors.csv", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            donors.append(row)

    total_in = 0
    total_out = 0
    ok = 0

    log = open("traffic-run.log", "w")
    log.write("Project 12 traffic run\n")
    log.write("model: gpt-4.1-nano\n")
    log.write("requests planned: " + str(REQUESTS) + "\n")
    log.write("dry_run: " + str(dry_run) + "\n\n")

    for i in range(REQUESTS):
        d = donors[i % len(donors)]
        try:
            text, usage = draft_letter(d["donor_name"], d["amount"], d["program"], d["city"], dry_run=dry_run)
            ok += 1
            total_in += usage["prompt_tokens"]
            total_out += usage["completion_tokens"]
            log.write("request " + str(i + 1) + ": ok, input=" + str(usage["prompt_tokens"]) + ", output=" + str(usage["completion_tokens"]) + "\n")
        except Exception as e:
            log.write("request " + str(i + 1) + ": failed, " + str(e) + "\n")

        if not dry_run:
            time.sleep(0.2)

    predicted = dollar_cost(total_in, total_out)
    log.write("\ncompleted requests: " + str(ok) + "\n")
    log.write("input tokens: " + str(total_in) + "\n")
    log.write("output tokens: " + str(total_out) + "\n")
    log.write("estimated cost usd: " + format(predicted, ".6f") + "\n")
    log.close()

    with open("usage-summary.txt", "w") as f:
        f.write("Project 12 usage summary\n")
        f.write("Provider: OpenAI-compatible API\n")
        f.write("Model: gpt-4.1-nano\n")
        f.write("Requests attempted: " + str(REQUESTS) + "\n")
        f.write("Requests completed: " + str(ok) + "\n")
        f.write("Input tokens: " + str(total_in) + "\n")
        f.write("Output tokens: " + str(total_out) + "\n")
        f.write("Input price: $0.10 per 1M tokens\n")
        f.write("Output price: $0.40 per 1M tokens\n")
        f.write("Estimated API cost: $" + format(predicted, ".6f") + "\n")
        f.write("Dry run: " + str(dry_run) + "\n")

    print("completed", ok, "requests")
    print("input tokens", total_in)
    print("output tokens", total_out)
    print("estimated cost", format(predicted, ".6f"))


if __name__ == "__main__":
    main()
