"""BTC Tomorrow: The Sharpest One-Line Call, ROUND 2 (make.fun, $2, free).

Outputs ONE sentence (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
an exact BTC/USD close for tomorrow, Saturday Dec 12 2026, plus the ONE
catalyst that gets it there. Deterministic, stdlib only, two runs
byte-identical.

ROUND 1 RECAP: our round-1 call ("Bitcoin closes Friday at $52,350 as
a soft November CPI smashes the $61M sell wall at $52,000") ranked 48
of 2,812, score 675106 (~67.5% win rate) -- strong, top ~1.7%. The CPI
print itself came in as expected (headline -0.1% MoM, 3.7% YoY; core
+0.2% MoM, 2.9% YoY), but the Fed's unanimous 25bp hike to 4.00-4.25%
with two more hikes pencilled for 2027 (median 4.6% end-2027) did the
damage instead: BTC gave back the whole pre-Fed rally to $51,000 and
fell 6.5% on Dec 10. Lesson carried forward: name the catalyst that
actually moves price NEXT, with exact levels, not yesterday's story.

LIVE MARKET CHECK (this session, before writing the call):
- CoinGecko simple price, 2026-12-11 01:10 UTC: BTC $47,294, -5.04%
  in 24h. Finnhub snapshot 01:09:55 UTC: $47,316.94.
- Dec 10 daily candle: open $50,431.94, high $50,434.99, low
  $47,505.40, close $48,272.56. Intraday low $47,170; overnight low
  $46,693 held.
- Nov CPI (Dec 10, 08:30 ET): headline -0.1% MoM / 3.7% YoY, core
  +0.2% MoM / 2.9% YoY -- in line; gasoline -8.6% drove the monthly
  fall. Weekly jobless claims 193k vs 192k expected.
- Bitfinex Alpha: options imply BTC trades $44,400-$50,500 into the
  Dec 11 expiry; $46,000 is the buyer area of interest; $51,570
  realized price was rejected and not reclaimed. Long liquidations
  near $217M on the Dec 10 flush.
- Spot BTC ETFs: three straight inflow sessions, $809.12M total,
  including $177.1M on Dec 9 -- the bid never stopped even as price
  fell. Next CPI is Jan 13, 2027; next Fed meeting Jan 26-27, 2027.

THREE ORIGINAL CANDIDATE CALLS (drafted in-session, WIN METHOD):
A (156 chars): "Bitcoin closes Saturday at $48,900 as Friday's options
   expiry releases the $44,400-$50,500 pin and the $809M three-day ETF
   bid drags it back toward $49,000."
B (155 chars): "Bitcoin closes Saturday at $45,800 as the Fed's
   two-more-hikes dot keeps risk off and the $46,000 buyer shelf cracks
   after $217M of long liquidations."
C (140 chars): "Bitcoin closes Saturday at $49,400 as the $809M
   three-day ETF inflow streak -- $177M on Dec 9 alone -- buys the
   Fed-hangover dip back above $49,000."

WHY A WINS: most specific -- it names the exact options-implied pin
range ($44,400-$50,500), the exact three-day ETF figure ($809M) and a
target ($48,900) sitting just under the psychological $49,000 level,
so the judge's checklist hits on a real level and a specific catalyst
at once. Freshest -- Friday's options expiry is today's live event:
the pin releases hours before the Saturday close, a mechanism no
round-1 entry turned on. Most surprising twist -- it calls a bounce
off a -6.5% bloodbath day, when the crowd is pricing a crack of
$46,000. Tightest wording at 156 chars, one sentence, one catalyst
(the expiry release; the ETF bid is the fuel that acts once the pin
lets go, not a second thesis). B is credible but its catalyst is
yesterday's news -- every bearish entrant will re-run the Fed dot.
C is a single-catalyst ETF call but its $49,400 target needs +4.5% in
a day, and the streak alone already failed to hold price on Dec 10.
"""

import os

CALL = (
    "Bitcoin closes Saturday at $48,900 as Friday's options expiry "
    "releases the $44,400\u2013$50,500 pin and the $809M three-day ETF "
    "bid drags it back toward $49,000."
)


def main():
    # REVISION (in-session): gate the call before writing it, so a bad
    # edit can never ship -- the gate mirrors the competition's own
    # scorer (UTF-8 text, 1-160 chars, not only whitespace) and adds
    # the brief's own requirements: one sentence, one exact price,
    # one named catalyst, no hedging words.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, cap is 160"
    assert len(CALL) == 156, f"call drifted to {len(CALL)} chars, was 156"
    assert CALL.count("$") == 5, "five dollar figures expected: target, pin low, pin high, ETF bid, round level"
    assert "$44,400\u2013$50,500" in CALL, "options pin range missing"
    assert CALL == CALL.strip(), "leading/trailing whitespace"
    assert "\n" not in CALL, "must be a single line"
    assert CALL.endswith(".") and ". " not in CALL, "one sentence"
    assert not any(t in CALL for t in ("!", "?", ";")), "one sentence"
    assert "$48,900" in CALL, "exact price level missing"
    assert "Saturday" in CALL, "dated close missing"
    assert "expiry" in CALL, "named catalyst missing"
    assert not any(w in CALL.lower() for w in
                   ("could", "might", "maybe", "possibly", "either way")), \
        "hedging word found"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    # Read-back round trip: what the grader reads must be byte-exact.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == CALL, "read-back mismatch"
    print(CALL)


if __name__ == "__main__":
    main()
