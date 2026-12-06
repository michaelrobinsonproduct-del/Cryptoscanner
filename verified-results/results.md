# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T17:16:52.440638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47677909106
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 09ca66494096b1b1ffca054f29d35ad66922b23f (atomic ledger/results publication)
**Ledger generation:** 3273 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1444.61 | 98.550 | 99.965 | +8.79% | -0.22% | 0.97x | 0.1 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 2 | SOL/USD | 61.93 | 98.063 | 99.192 | +9.51% | -0.45% | 1.11x | 1.6 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 46570.7 | 95.996 | 99.989 | +8.23% | +0.10% | 0.55x | 0.0 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.693 | 95.697 | 88.665 | +6.47% | -0.38% | 1.90x | 7.0 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0488455 | 90.495 | 97.186 | +9.79% | -0.38% | 0.52x | 5.6 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TAO/USD | 156.961 | 90.264 | 95.672 | +8.90% | -0.33% | 0.62x | 8.7 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0111 | 88.046 | 96.381 | +7.11% | -0.60% | 0.47x | 5.0 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77723 | 87.051 | 92.229 | +5.45% | -0.13% | 0.55x | 1.8 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.61 | 85.552 | 87.704 | +4.90% | -0.16% | 0.87x | 3.2 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5922 | 83.354 | 92.242 | +5.56% | -0.29% | 0.25x | 3.4 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | INJ/USD | 5.443 | 82.790 | 93.561 | +11.56% | -0.64% | 0.24x | 12.9 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | ADA/USD | 0.129 | 82.474 | 91.480 | +5.69% | -0.28% | 0.24x | 6.7 | 2026-12-06T17:16:46.371801+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46570.7 | +0.10% | 0.55x |
| 2 | ETH/USD | 99.965 | 1444.61 | -0.22% | 0.97x |
| 3 | SOL/USD | 99.192 | 61.93 | -0.45% | 1.11x |
| 4 | XDG/USD | 97.186 | 0.0488455 | -0.38% | 0.52x |
| 5 | UNI/USD | 96.381 | 4.0111 | -0.60% | 0.47x |
| 6 | TAO/USD | 95.672 | 156.961 | -0.33% | 0.62x |
| 7 | INJ/USD | 93.561 | 5.443 | -0.64% | 0.24x |
| 8 | SUI/USD | 92.242 | 0.5922 | -0.29% | 0.25x |
| 9 | XRP/USD | 92.229 | 0.77723 | -0.13% | 0.55x |
| 10 | ADA/USD | 91.480 | 0.129 | -0.28% | 0.24x |
| 11 | AVAX/USD | 88.665 | 5.693 | -0.38% | 1.90x |
| 12 | HYPE/USD | 87.704 | 61.61 | -0.16% | 0.87x |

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

- Persisted scans: 3273; predictions: 30237; observations: 1985057.
- Matured sampled outcomes across 1/6/24/48h: 84950; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 563 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47677909106 · **Generation:** 3273 · **Legacy run:** 47677909106
**Main quote time:** 2026-12-06T17:16:52.440638+00:00 · **Legacy report time:** 2026-12-06T17:17:18.469319+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1444.61 | 98.55 | -0.22% | 0.97x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 2 | SOL/USD | 61.93 | 98.06 | -0.45% | 1.11x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 46570.7 | 96.00 | +0.10% | 0.55x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | AVAX/USD | 5.693 | 95.70 | -0.38% | 1.90x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0488455 | 90.50 | -0.38% | 0.52x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | TAO/USD | 156.961 | 90.26 | -0.33% | 0.62x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | UNI/USD | 4.0111 | 88.05 | -0.60% | 0.47x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.77723 | 87.05 | -0.13% | 0.55x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 61.61 | 85.55 | -0.16% | 0.87x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5922 | 83.35 | -0.29% | 0.25x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 11 | INJ/USD | 5.443 | 82.79 | -0.64% | 0.24x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 12 | ADA/USD | 0.129 | 82.47 | -0.28% | 0.24x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
