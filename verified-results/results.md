# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:07:19.171219+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51169145847
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0273bc744f5235a16b9026c1657c5fd4ffcfbefd (atomic ledger/results publication)
**Ledger generation:** 5067 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.050527 | 113.792 | 94.528 | +5.94% | +0.85% | 3.27x | 4.1 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.337 | 99.625 | 79.909 | +4.22% | +0.94% | 2.64x | 7.3 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47279.5 | 94.964 | 89.829 | +5.07% | +0.98% | 1.03x | 1.3 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 68.14 | 93.916 | 84.700 | +4.56% | +1.36% | 1.24x | 4.4 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10542 | 92.527 | 95.729 | +9.37% | -1.13% | 1.24x | 8.5 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | OP/USD | 0.0623 | 89.938 | 71.949 | +6.68% | +0.60% | 4.26x | 8.0 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 7 | ONDO/USD | 0.15608 | 85.639 | 88.718 | +5.69% | +0.73% | 0.33x | 12.2 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5682 | 83.412 | 64.505 | +1.61% | +0.78% | 2.71x | 3.5 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1529.93 | 82.045 | 74.825 | +2.97% | +0.69% | 1.38x | 2.0 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | GEN/USD | 0.03424 | 81.369 | 82.575 | +11.97% | +0.97% | 0.39x | 2.9 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 60.06 | 78.748 | 78.571 | +3.61% | +0.49% | 0.77x | 3.3 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | MON/USD | 0.00801 | 75.253 | 74.558 | +7.81% | -0.37% | 1.26x | 12.5 | 2026-12-22T21:07:12.520548+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.729 | 0.10542 | -1.13% | 1.24x |
| 2 | XDG/USD | 94.528 | 0.050527 | +0.85% | 3.27x |
| 3 | XBT/USD | 89.829 | 47279.5 | +0.98% | 1.03x |
| 4 | ONDO/USD | 88.718 | 0.15608 | +0.73% | 0.33x |
| 5 | HYPE/USD | 84.700 | 68.14 | +1.36% | 1.24x |
| 6 | GEN/USD | 82.575 | 0.03424 | +0.97% | 0.39x |
| 7 | VVV/USD | 79.909 | 30.337 | +0.94% | 2.64x |
| 8 | SOL/USD | 78.571 | 60.06 | +0.49% | 0.77x |
| 9 | ETH/USD | 74.825 | 1529.93 | +0.69% | 1.38x |
| 10 | MON/USD | 74.558 | 0.00801 | -0.37% | 1.26x |
| 11 | OP/USD | 71.949 | 0.0623 | +0.60% | 4.26x |
| 12 | SUI/USD | 64.505 | 0.5682 | +0.78% | 2.71x |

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

- Persisted scans: 5067; predictions: 49429; observations: 3060622.
- Matured sampled outcomes across 1/6/24/48h: 144421; gap abstentions: 49248. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51169145847 · **Generation:** 5067 · **Legacy run:** 51169145847
**Main quote time:** 2026-12-22T21:07:19.171219+00:00 · **Legacy report time:** 2026-12-22T21:08:12.221267+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.050527 | 113.79 | +0.85% | 3.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 30.337 | 99.63 | +0.94% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47279.5 | 94.96 | +0.98% | 1.03x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD ⭐ | 68.14 | 93.92 | +1.36% | 1.24x | STRONG 92/100 | HIGH 62/100 | Watch |
| 5 | ALGO/USD | 0.10542 | 92.53 | -1.13% | 1.24x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 6 | OP/USD | 0.0623 | 89.94 | +0.60% | 4.26x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 7 | ONDO/USD | 0.15608 | 85.64 | +0.73% | 0.33x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 8 | SUI/USD | 0.5682 | 83.41 | +0.78% | 2.71x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD ⭐ | 1529.93 | 82.04 | +0.69% | 1.38x | STRONG 96/100 | HIGH 55/100 | Watch |
| 10 | GEN/USD | 0.03424 | 81.37 | +0.97% | 0.39x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 60.06 | 78.75 | +0.49% | 0.77x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | MON/USD | 0.00801 | 75.25 | -0.37% | 1.26x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0504968 | 100.00 | +0.85% | 3.27x | 7482 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 68.12 | 96.24 | +1.36% | 1.24x | 10647 | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 47268.6 | 95.08 | +0.98% | 1.03x | 162298 | STRONG 93/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD ⭐ | 30.331 | 93.79 | +0.94% | 2.64x | 7438 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1528.89 | 87.79 | +0.69% | 1.38x | 46632 | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.73162 | 77.45 | +0.16% | 1.13x | 41651 | MODERATE 59/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XDG/USD, VVV/USD, XBT/USD, HYPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
