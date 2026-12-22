# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T22:33:53.535691+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51186757097
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa2e8ba3b3529e146931b4f466cf1b5c077f8665 (atomic ledger/results publication)
**Ledger generation:** 5076 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48290.7 | 114.563 | 99.917 | +7.32% | -0.07% | 2.54x | 0.2 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15806 | 113.112 | 95.573 | +7.03% | +2.28% | 1.61x | 8.9 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0510104 | 104.530 | 95.920 | +6.95% | -0.42% | 2.07x | 8.2 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 60.92 | 101.000 | 89.801 | +5.09% | -0.76% | 3.14x | 1.6 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5115 | 99.133 | 81.481 | +6.51% | +0.53% | 2.67x | 2.0 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.78055 | 88.186 | 78.145 | +3.57% | -0.99% | 3.35x | 3.7 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.13 | 86.254 | 84.591 | +4.54% | -0.61% | 1.47x | 4.4 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10669 | 85.900 | 96.245 | +10.69% | -1.57% | 0.75x | 7.5 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.74646 | 85.379 | 79.880 | +5.96% | +0.77% | 1.16x | 11.8 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5808 | 84.175 | 79.456 | +3.86% | +0.00% | 1.47x | 5.2 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1548.36 | 82.543 | 82.324 | +4.21% | -0.40% | 1.22x | 4.3 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XLM/USD | 0.115501 | 82.489 | 68.791 | +3.69% | -0.26% | 4.63x | 3.0 | 2026-12-22T22:33:47.487323+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.917 | 48290.7 | -0.07% | 2.54x |
| 2 | ALGO/USD | 96.245 | 0.10669 | -1.57% | 0.75x |
| 3 | XDG/USD | 95.920 | 0.0510104 | -0.42% | 2.07x |
| 4 | ONDO/USD | 95.573 | 0.15806 | +2.28% | 1.61x |
| 5 | SOL/USD | 89.801 | 60.92 | -0.76% | 3.14x |
| 6 | HYPE/USD | 84.591 | 68.13 | -0.61% | 1.47x |
| 7 | ETH/USD | 82.324 | 1548.36 | -0.40% | 1.22x |
| 8 | PEARL/USD | 81.481 | 1.5115 | +0.53% | 2.67x |
| 9 | DGAI/USD | 79.880 | 0.74646 | +0.77% | 1.16x |
| 10 | SUI/USD | 79.456 | 0.5808 | +0.00% | 1.47x |
| 11 | XRP/USD | 78.145 | 0.78055 | -0.99% | 3.35x |
| 12 | XLM/USD | 68.791 | 0.115501 | -0.26% | 4.63x |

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

- Persisted scans: 5076; predictions: 49537; observations: 3065991.
- Matured sampled outcomes across 1/6/24/48h: 144661; gap abstentions: 49330. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51186757097 · **Generation:** 5076 · **Legacy run:** 51186757097
**Main quote time:** 2026-12-22T22:33:53.535691+00:00 · **Legacy report time:** 2026-12-22T22:34:45.254141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48290.7 | 114.56 | -0.07% | 2.54x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15806 | 113.11 | +2.28% | 1.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0510104 | 104.53 | -0.42% | 2.07x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 60.92 | 101.00 | -0.76% | 3.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD | 1.5115 | 99.13 | +0.53% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.78055 | 88.19 | -0.99% | 3.35x | STRONG 74/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 68.13 | 86.25 | -0.61% | 1.47x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD | 0.10669 | 85.90 | -1.57% | 0.75x | MODERATE 48/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | DGAI/USD | 0.74646 | 85.38 | +0.77% | 1.16x | STRONG 73/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5808 | 84.18 | +0.00% | 1.47x | STRONG 77/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1548.36 | 82.54 | -0.40% | 1.22x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 12 | XLM/USD | 0.115501 | 82.49 | -0.26% | 4.63x | STRONG 71/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.237 | 95.12 | +1.19% | 8.61x | 8601 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.1579 | 94.30 | +2.28% | 1.61x | 22562 | STRONG 97/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
