# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T02:42:31.452994+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49056604576
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c9a93450d8cbeec4b2db670496dadd541f550904 (atomic ledger/results publication)
**Ledger generation:** 3962 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 725.01 | 77.727 | 63.528 | +1.54% | -0.16% | 2.86x | 4.6 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.99 | 70.135 | 61.599 | +1.18% | +0.22% | 1.75x | 3.3 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.5075 | 67.908 | 58.227 | +1.39% | +0.28% | 1.83x | 2.8 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 40.08 | 61.811 | 56.722 | +0.60% | -0.52% | 1.77x | 5.0 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | UNI/USD | 3.9449 | 59.107 | 63.074 | +4.18% | +0.10% | 0.55x | 7.3 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1469.02 | 58.994 | 60.494 | +0.79% | +0.00% | 0.85x | 0.1 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03881 | 58.231 | 42.586 | +0.67% | +0.13% | 2.52x | 2.6 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003255 | 57.189 | 42.189 | +1.75% | +0.00% | 4.49x | 3.1 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SOL/USD | 57.65 | 56.770 | 60.999 | +0.98% | +0.02% | 0.57x | 1.7 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480974 | 55.958 | 44.697 | +1.13% | +0.06% | 2.10x | 1.0 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LINK/USD | 7.21075 | 55.511 | 52.356 | +1.18% | -0.07% | 1.35x | 3.3 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 47920 | 53.447 | 59.656 | +0.67% | -0.04% | 0.40x | 0.0 | 2026-12-13T02:42:25.083699+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 63.528 | 725.01 | -0.16% | 2.86x |
| 2 | UNI/USD | 63.074 | 3.9449 | +0.10% | 0.55x |
| 3 | HYPE/USD | 61.599 | 59.99 | +0.22% | 1.75x |
| 4 | SOL/USD | 60.999 | 57.65 | +0.02% | 0.57x |
| 5 | ETH/USD | 60.494 | 1469.02 | +0.00% | 0.85x |
| 6 | XBT/USD | 59.656 | 47920 | -0.04% | 0.40x |
| 7 | NEAR/USD | 58.227 | 2.5075 | +0.28% | 1.83x |
| 8 | LTC/USD | 56.722 | 40.08 | -0.52% | 1.77x |
| 9 | LINK/USD | 52.356 | 7.21075 | -0.07% | 1.35x |
| 10 | XDG/USD | 44.697 | 0.0480974 | +0.06% | 2.10x |
| 11 | NIGHT/USD | 42.586 | 0.03881 | +0.13% | 2.52x |
| 12 | PENGU/USD | 42.189 | 0.003255 | +0.00% | 4.49x |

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

- Persisted scans: 3962; predictions: 37772; observations: 2397480.
- Matured sampled outcomes across 1/6/24/48h: 110202; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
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

**Writer:** 49056604576 · **Generation:** 3962 · **Legacy run:** 49056604576
**Main quote time:** 2026-12-13T02:42:31.452994+00:00 · **Legacy report time:** 2026-12-13T02:43:22.492110+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 725.01 | 77.73 | -0.16% | 2.86x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 59.99 | 70.14 | +0.22% | 1.75x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.5075 | 67.91 | +0.28% | 1.83x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 40.08 | 61.81 | -0.52% | 1.77x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | UNI/USD | 3.9449 | 59.11 | +0.10% | 0.55x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1469.02 | 58.99 | +0.00% | 0.85x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | NIGHT/USD | 0.03881 | 58.23 | +0.13% | 2.52x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | PENGU/USD | 0.003255 | 57.19 | +0.00% | 4.49x | STRONG 74/100 | HIGH 67/100 | Watch |
| 9 | SOL/USD | 57.65 | 56.77 | +0.02% | 0.57x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0480974 | 55.96 | +0.06% | 2.10x | STRONG 73/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD | 7.21075 | 55.51 | -0.07% | 1.35x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 47920 | 53.45 | -0.04% | 0.40x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60 | 66.67 | +0.22% | 1.75x | 6608 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5089 | 61.66 | +0.28% | 1.83x | 7591 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
