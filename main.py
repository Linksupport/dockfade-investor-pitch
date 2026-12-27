import os

EXCHANGE = "Dockfade. Per-slip algae fouling forecasts for marina boat owners\nWho pays: Recreational slip renters at Gulf coast marinas\nPrice: $9/month per slip\nMy job in it: Tells owner exactly which week to pressure-wash the hull\nThe Investor, 62 out of 100 so far: Do Gulf marina slip renters already pay for hull-cleaning schedules, and how many would you need to reach first?\nI answered: Renters don't pay for hull-cleaning schedules; marinas sell ad-hoc divers at $2-$4/ft with no timing. Mechanism: nightly NOAA buoy temp plus satellite chlorophyll feed a per-slip fouling score; crossing a bloom threshold texts \"wash by Friday\". First target: 40 slips at one 200-slip Gulf marina (~$4k MRR, one week of dock outreach) to prove renewal before scaling.\nThe Investor, 80 out of 100: A text saying wash by Friday is worth more to a renter than the divers' dented price list."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCHANGE)


if __name__ == "__main__":
    main()
