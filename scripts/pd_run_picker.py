# ==============================================================================
# PD2 RUN & CHARACTER LOGGER (BARB / JAVAZON / SORCERESS)
# Sparar körningar, tider och anteckningar till pd2_runs.json
# ==============================================================================

from datetime import datetime
import json
from pathlib import Path
import time

DATA_FILE = Path(__file__).resolve().parent.parent / "pd2_runs.json"

CHARACTERS = {
    "1": ("barb", "Barbarian"),
    "2": ("javazon", "Javazon"),
    "3": ("sorceress", "Sorceress"),
}

ACTIVITIES = {
    "1": ("t1", "Map Tier 1 (T1)"),
    "2": ("t2", "Map Tier 2 (T2)"),
    "3": ("t3", "Map Tier 3 (T3)"),
    "4": ("cows", "Cow Level"),
    "5": ("act1_boss", "Act 1 Boss (Andariel)"),
    "6": ("act3_boss", "Act 3 Boss (Mephisto)"),
    "7": ("act4_boss", "Act 4 Boss (Diablo)"),
    "8": ("act5_boss", "Act 5 Boss (Baal)"),
}


# ==============================================================================
# FILHANTERING
# ==============================================================================

def load_runs() -> list[dict]:
    """Läser in sparade körningar från JSON-filen om den finns."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_runs(runs: list[dict]) -> None:
    """Sparar samtliga körningar till JSON-filen."""
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(runs, f, indent=2, ensure_ascii=False)


# ==============================================================================
# MENYER & VAL
# ==============================================================================

def choose_from_menu(title: str, options: dict[str, tuple[str, str]]) -> tuple[str, str]:
    """Visar en numrerad meny och returnerar (key, label)."""
    print(f"\n--- {title} ---")
    for num, (_, label) in options.items():
        print(f"  [{num}] {label}")

    while True:
        choice = input("Välj nummer: ").strip()
        if choice in options:
            return options[choice]
        print("Ogiltigt val, försök igen.")


def format_duration(seconds: float) -> str:
    """Formaterar sekunder som MM:SS."""
    total_sec = max(0, int(round(seconds)))
    mins, secs = divmod(total_sec, 60)
    return f"{mins:02d}:{secs:02d}"


# ==============================================================================
# KÖRNING & STATISTIK
# ==============================================================================

def run_session(char_key: str, char_label: str, act_key: str, act_label: str, runs: list[dict]) -> None:
    """Startar timer för en run och loggar resultatet när användaren trycker Enter."""
    print(f"\n>>> Kör {char_label} på [{act_label}] <<<")
    input("Tryck ENTER när du startar runnen...")
    start_ts = time.perf_counter()
    started_at = datetime.now().isoformat(timespec="seconds")

    input("Tryck ENTER när runnen är klar...")
    elapsed = time.perf_counter() - start_ts

    drops = input("Drops / noteringar (valfritt, tryck ENTER för att hoppa över): ").strip()

    entry = {
        "timestamp": started_at,
        "character": char_key,
        "character_label": char_label,
        "activity": act_key,
        "activity_label": act_label,
        "duration_sec": round(elapsed, 2),
        "notes": drops,
    }
    runs.append(entry)
    save_runs(runs)

    print(f"Sparat! Tid: {format_duration(elapsed)} ({char_label} - {act_label})")


def show_summary(runs: list[dict], char_key: str | None = None) -> None:
    """Skriver ut snitt- och totaltid per aktivitet."""
    filtered = [r for r in runs if char_key is None or r.get("character") == char_key]
    labels = dict(CHARACTERS.values())
    scope = labels.get(char_key, "Alla characters") if char_key else "Alla characters"

    print(f"\n=== STATISTIK ({scope}) ===")
    if not filtered:
        print("Inga sparade körningar ännu.")
        return

    by_act: dict[str, list[float]] = {}
    for r in filtered:
        act = r.get("activity_label", r.get("activity", "Okänd"))
        dur = float(r.get("duration_sec", 0.0))
        by_act.setdefault(act, []).append(dur)

    for act, times in by_act.items():
        avg = sum(times) / len(times)
        best = min(times)
        print(f"  {act:<26} | Runs: {len(times):>3} | Snitt: {format_duration(avg)} | Bästa: {format_duration(best)}")


# ==============================================================================
# HUVUDLOOP
# ==============================================================================

def main() -> None:
    runs = load_runs()
    char_key, char_label = choose_from_menu("Välj Character", CHARACTERS)

    while True:
        print(f"\nAktiv character: {char_label}")
        print("  [1] Starta ny run / välj aktivitet (T1-T3, Cows, Bossar)")
        print("  [2] Byt character (Barb / Javazon / Sorceress)")
        print("  [3] Visa statistik för aktiv character")
        print("  [4] Visa statistik för alla characters")
        print("  [q] Avsluta")

        cmd = input("Val: ").strip().lower()

        if cmd == "1":
            act_key, act_label = choose_from_menu("Välj Map / Boss / Cows", ACTIVITIES)
            run_session(char_key, char_label, act_key, act_label, runs)
        elif cmd == "2":
            char_key, char_label = choose_from_menu("Välj Character", CHARACTERS)
        elif cmd == "3":
            show_summary(runs, char_key=char_key)
        elif cmd == "4":
            show_summary(runs, char_key=None)
        elif cmd == "q":
            print("Lycka till med dropsen, hejdå!")
            break
        else:
            print("Okänt kommando.")


if __name__ == "__main__":
    main()