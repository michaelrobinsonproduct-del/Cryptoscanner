# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:33:49.144640+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47035642114
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 8a6e57910e3091e1b2131c0ff6b96cb060b63519 (atomic ledger/results publication)
**Ledger generation:** 2818 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.269 | 94.047 | 80.043 | +4.06% | +0.50% | 2.15x | 6.7 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 183.9157 | 72.141 | 55.399 | +1.26% | +0.35% | 10.32x | 5.4 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.10428 | 67.126 | 68.215 | +7.65% | +0.96% | 0.41x | 29.7 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ETH/USD | 1655.28 | 66.406 | 59.186 | +0.60% | -0.06% | 1.75x | 0.1 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BILL/USD | 0.005906 | 59.370 | 60.156 | +3.81% | -1.57% | 1.71x | 8.5 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 50/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | INJ/USD | 6.209 | 58.920 | 54.094 | +3.07% | +0.44% | 1.26x | 8.1 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.63 | 57.922 | 58.251 | +0.69% | +0.14% | 0.90x | 3.1 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 71.02 | 57.409 | 59.659 | +0.77% | +0.04% | 0.75x | 1.4 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 393.25 | 56.673 | 57.225 | +1.20% | +0.01% | 0.94x | 11.2 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 59031.8 | 56.029 | 56.964 | +0.28% | -0.16% | 0.98x | 0.0 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 773.84 | 55.954 | 57.457 | +0.51% | -0.12% | 0.91x | 2.2 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | LINK/USD | 8.88531 | 54.144 | 45.454 | +0.46% | +0.07% | 1.83x | 1.0 | 2026-12-03T04:33:43.379192+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 80.043 | 3.269 | +0.50% | 2.15x |
| 2 | USELESS/USD | 68.215 | 0.10428 | +0.96% | 0.41x |
| 3 | BILL/USD | 60.156 | 0.005906 | -1.57% | 1.71x |
| 4 | SOL/USD | 59.659 | 71.02 | +0.04% | 0.75x |
| 5 | ETH/USD | 59.186 | 1655.28 | -0.06% | 1.75x |
| 6 | HYPE/USD | 58.251 | 64.63 | +0.14% | 0.90x |
| 7 | ZEC/USD | 57.457 | 773.84 | -0.12% | 0.91x |
| 8 | XMR/USD | 57.225 | 393.25 | +0.01% | 0.94x |
| 9 | XBT/USD | 56.964 | 59031.8 | -0.16% | 0.98x |
| 10 | TAO/USD | 55.399 | 183.9157 | +0.35% | 10.32x |
| 11 | INJ/USD | 54.094 | 6.209 | +0.44% | 1.26x |
| 12 | LINK/USD | 45.454 | 8.88531 | +0.07% | 1.83x |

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

- Persisted scans: 2818; predictions: 25857; observations: 1709069.
- Matured sampled outcomes across 1/6/24/48h: 72013; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 377 (sampled only; not a success-rate estimate).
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

**Writer:** 47035642114 · **Generation:** 2818 · **Legacy run:** 47035642114
**Main quote time:** 2026-12-03T04:33:49.144640+00:00 · **Legacy report time:** 2026-12-03T04:34:48.429196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.269 | 94.05 | +0.50% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 183.9157 | 72.14 | +0.35% | 10.32x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD | 0.10428 | 67.13 | +0.96% | 0.41x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 4 | ETH/USD | 1655.28 | 66.41 | -0.06% | 1.75x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | BILL/USD | 0.005906 | 59.37 | -1.57% | 1.71x | MODERATE 50/100 | HIGH 65/100 | Do nothing |
| 6 | INJ/USD ⭐ | 6.209 | 58.92 | +0.44% | 1.26x | STRONG 74/100 | HIGH 60/100 | Watch |
| 7 | HYPE/USD | 64.63 | 57.92 | +0.14% | 0.90x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 71.02 | 57.41 | +0.04% | 0.75x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 393.25 | 56.67 | +0.01% | 0.94x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 59031.8 | 56.03 | -0.16% | 0.98x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | ZEC/USD | 773.84 | 55.95 | -0.12% | 0.91x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | LINK/USD | 8.88531 | 54.14 | +0.07% | 1.83x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2609 | 93.92 | +0.50% | 2.15x | 18599 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD | 0.2451 | 56.74 | +0.25% | 1.97x | 2998 | STRONG 73/100 | HIGH 60/100 | Watch |
| 3 | INJ/USD ⭐ | 6.163 | 56.02 | +0.44% | 1.26x | 4220 | STRONG 73/100 | HIGH 60/100 | Watch |
| 4 | NIGHT/USD | 0.04847 | 53.15 | +0.16% | 1.54x | 13709 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 5 | TRUMP/USD | 0.7869 | 52.62 | +0.29% | 1.45x | 6945 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
