from search import Search, baseline

cases = [
    ("How long are temporary badges valid?", "access"),
    ("Where do I return borrowed laptops?", "hardware"),
    ("When are database backups scheduled?", "backup"),
    ("Can I renew library loans?", "library"),
    ("When should I submit receipts?", "travel"),
    ("Where can I get a parking permit?", "parking"),
    ("Are lunch vouchers valid today?", "food"),
    ("How far ahead can we book meeting rooms?", "rooms"),
    ("What is the WiFi password?", None),
    ("How much is the annual bonus?", None),
    ("Can I bring a dog to work?", None),
    ("Where can I leave my car?", "parking"),
    ("Does travel insurance cover illness?", None),
]
if __name__ == "__main__":
    engine = Search()
    for label, query in [
        ("Overlap", baseline),
        ("TF-IDF", lambda q: engine.query(q)[0]),
    ]:
        misses = [(q, y, query(q)) for q, y in cases if query(q) != y]
        print(f"{label} correct: {len(cases)-len(misses)}/{len(cases)}")
        for q, y, pred in misses:
            print(f"  {q} expected {y}, got {pred}")
