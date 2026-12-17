from pathlib import Path
import re

if __name__ == "__main__":
    raw = input("WhatsApp number including country code (India: 91 followed by 10 digits): ")
    number = re.sub(r"[ ()-]", "", raw.strip()).removeprefix("+")
    if not re.fullmatch(r"[1-9][0-9]{6,14}", number) or (number.startswith("91") and len(number) != 12):
        raise SystemExit("Invalid format. Include the country code and omit any leading zero.")
    print("Visitors can see this number in the WhatsApp link:", "+" + number)
    if input("Save this destination? (y/n) ").strip().lower() in ("y", "yes"):
        Path(__file__).resolve().with_name(".whatsapp").write_text(number, encoding="utf-8")
        print("Saved. Start or restart Django.")
