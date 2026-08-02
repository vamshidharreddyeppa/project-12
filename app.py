
import os
import sys
from openai import OpenAI


def get_env_file():
    if os.path.exists(".env"):
        with open(".env") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k,v = line.split("=",1)
                    os.environ.setdefault(k.strip(), v.strip())


def make_prompt(name, amount, program, city):
    return (
        "Write a short thank-you letter for a donor. "
        "Use only this fake donor record. "
        f"Name: {name}. Amount: ${amount}. Program: {program}. City: {city}. "
        "Keep it warm, simple, and under 120 words."
    )


def draft_letter(name, amount, program, city, dry_run=False):
    prompt = make_prompt(name, amount, program, city)

    if dry_run:
        text = f"Dear {name}, thank you for your ${amount} gift for {program}. Your support helps Grace & Mercy Relief serve people near {city}. We are grateful for your kindness."
        return text, {"prompt_tokens": 55, "completion_tokens": 45, "total_tokens": 100}

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "replace_with_real_key":
        raise SystemExit("OPENAI_API_KEY is missing. Create .env from .env.example or use --dry-run.")

    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-nano")

    client = OpenAI(api_key=api_key, base_url=base_url)
    res = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You help Grace & Mercy Relief write donor thank-you notes. Do not use real personal data."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=140,
        temperature=0.4,
    )

    usage = res.usage
    token_info = {
        "prompt_tokens": usage.prompt_tokens,
        "completion_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens,
    }
    return res.choices[0].message.content.strip(), token_info


def main():
    get_env_file()
    dry_run = "--dry-run" in sys.argv
    text, usage = draft_letter("Anita Rao", "25", "food kits", "Plano", dry_run=dry_run)
    print(text)
    print("usage:", usage)


if __name__ == "__main__":
    main()
