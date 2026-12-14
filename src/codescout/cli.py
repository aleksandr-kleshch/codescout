from codescout.config import Settings


def main() -> None:
    settings = Settings()
    print("CodeScout started with the following settings:")
    print(f"OpenRouter Base URL: {settings.openrouter_base_url}")
    print(f"OpenRouter Model: {settings.model}")


if __name__ == "__main__":
    main()
