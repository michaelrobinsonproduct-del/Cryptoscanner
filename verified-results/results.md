# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T09:26:49.354214+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51927301786
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5df9378a2dea55dc4901237dea33a4c62677ea32 (atomic ledger/results publication)
**Ledger generation:** 5461 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09144 | 56.307 | 57.824 | +3.08% | +0.36% | 0.67x | 6.6 | 2026-12-26T09:26:46.085520+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | W/USD | 0.006528 | 46.541 | 42.837 | +2.72% | +0.20% | 1.27x | 13.8 | 2026-12-26T09:26:46.085520+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106644 | 46.492 | 50.693 | +1.78% | +0.06% | 0.55x | 1.9 | 2026-12-26T09:26:46.085520+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71793 | 42.713 | 44.418 | +1.80% | -0.09% | 0.87x | 23.6 | 2026-12-26T09:26:46.085520+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.672 | 21.288 | 31.656 | +0.88% | -0.49% | 0.21x | 10.5 | 2026-12-26T09:26:46.085520+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 57.824 | 0.09144 | +0.36% | 0.67x |
| 2 | CAP/USD | 50.693 | 0.106644 | +0.06% | 0.55x |
| 3 | DGAI/USD | 44.418 | 0.71793 | -0.09% | 0.87x |
| 4 | W/USD | 42.837 | 0.006528 | +0.20% | 1.27x |
| 5 | DCR/USD | 31.656 | 7.672 | -0.49% | 0.21x |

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

- Persisted scans: 5461; predictions: 52962; observations: 3297793.
- Matured sampled outcomes across 1/6/24/48h: 159201; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51927301786 · **Generation:** 5461 · **Legacy run:** 51927301786
**Main quote time:** 2026-12-26T09:26:49.354214+00:00 · **Legacy report time:** 2026-12-26T09:27:17.488362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09144 | 56.31 | +0.36% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 2 | W/USD ⭐ | 0.006528 | 46.54 | +0.20% | 1.27x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 3 | CAP/USD | 0.106644 | 46.49 | +0.06% | 0.55x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.71793 | 42.71 | -0.09% | 0.87x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | DCR/USD | 7.672 | 21.29 | -0.49% | 0.21x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | W/USD ⭐ | 0.006528 | 42.66 | +0.20% | 1.27x | 947 | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
