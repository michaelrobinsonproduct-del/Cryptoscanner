# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:42:38.290438+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46788971054
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ffd6cf2264e3d5c725ef9152f3cee9ace5f83f83 (atomic ledger/results publication)
**Ledger generation:** 2665 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CSPR/USD | 0.0017705 | 67.030 | 61.865 | +4.47% | +1.16% | 0.94x | 0.6 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.01484 | 57.150 | 50.611 | +4.29% | +2.32% | 0.50x | 33.8 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XMR/USD | 390.76 | 53.946 | 57.493 | +0.67% | +0.53% | 0.38x | 4.4 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8271 | 49.438 | 50.733 | +0.42% | +0.56% | 0.59x | 14.5 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TRX/USD | 0.289075 | 40.353 | 46.942 | +0.28% | +0.11% | 0.28x | 1.6 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SKY/USD | 0.05126 | 35.397 | 36.990 | +0.95% | -0.08% | 0.88x | 9.8 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | DRV/USD | 0.419 | 17.563 | 33.585 | +0.40% | -2.70% | 0.75x | 18.1 | 2026-12-02T01:42:33.149571+00:00 | Not calibrated | WEAK 9/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CSPR/USD | 61.865 | 0.0017705 | +1.16% | 0.94x |
| 2 | XMR/USD | 57.493 | 390.76 | +0.53% | 0.38x |
| 3 | TRUMP/USD | 50.733 | 0.8271 | +0.56% | 0.59x |
| 4 | WLFI/USD | 50.611 | 0.01484 | +2.32% | 0.50x |
| 5 | TRX/USD | 46.942 | 0.289075 | +0.11% | 0.28x |
| 6 | SKY/USD | 36.990 | 0.05126 | -0.08% | 0.88x |
| 7 | DRV/USD | 33.585 | 0.419 | -2.70% | 0.75x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 2665; predictions: 24130; observations: 1615651.
- Matured sampled outcomes across 1/6/24/48h: 65059; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 262 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46788971054 · **Generation:** 2665 · **Legacy run:** 46788971054
**Main quote time:** 2026-12-02T01:42:38.290438+00:00 · **Legacy report time:** 2026-12-02T01:43:25.281476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CSPR/USD | 0.0017705 | 67.03 | +1.16% | 0.94x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | WLFI/USD | 0.01484 | 57.15 | +2.32% | 0.50x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 3 | XMR/USD | 390.76 | 53.95 | +0.53% | 0.38x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRUMP/USD | 0.8271 | 49.44 | +0.56% | 0.59x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | TRX/USD | 0.289075 | 40.35 | +0.11% | 0.28x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 6 | SKY/USD | 0.05126 | 35.40 | -0.08% | 0.88x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | DRV/USD | 0.419 | 17.56 | -2.70% | 0.75x | WEAK 9/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59755.4 | 54.60 | +0.06% | 1.01x | 159799 | MODERATE 52/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
