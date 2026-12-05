import os

TAGLINE = "Nightshift measures the real x402 agent-payments economy on-chain, corrections published."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)

if __name__ == "__main__":
    main()
