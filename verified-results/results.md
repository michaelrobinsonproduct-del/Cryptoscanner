# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:33:30.676676+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52564107762
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 87b5c6c75ff90106d4e2edbd20052d687196637a (atomic ledger/results publication)
**Ledger generation:** 5825 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 869.5 | 126.831 | 96.502 | +6.42% | +3.07% | 3.03x | 6.9 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09663 | 108.351 | 88.899 | +9.19% | +0.92% | 2.49x | 4.1 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.05937 | 93.253 | 78.401 | +8.94% | +1.66% | 1.65x | 21.9 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2617 | 91.341 | 69.735 | +2.52% | +1.32% | 7.39x | 5.7 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PENGU/USD | 0.003391 | 73.812 | 78.214 | +6.94% | -1.31% | 1.21x | 11.8 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | LTC/USD | 39.98 | 72.446 | 55.310 | +0.40% | +0.43% | 3.24x | 5.0 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CAP/USD | 0.104926 | 67.839 | 64.814 | +5.15% | +0.27% | 1.17x | 8.7 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XMR/USD | 397.67 | 60.064 | 50.520 | +1.13% | +0.24% | 1.83x | 9.1 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | FIL/USD | 0.4359 | 59.359 | 56.648 | +4.08% | +1.01% | 0.76x | 6.9 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10924 | 57.561 | 61.657 | +2.47% | +0.57% | 0.31x | 6.4 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PROS/USD | 0.5715 | 43.007 | 33.045 | +1.44% | -0.19% | 2.09x | 15.8 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286361 | 42.998 | 41.589 | +0.73% | +0.01% | 1.14x | 1.4 | 2026-12-29T16:33:22.416780+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.502 | 869.5 | +3.07% | 3.03x |
| 2 | CC/USD | 88.899 | 0.09663 | +0.92% | 2.49x |
| 3 | STRK/USD | 78.401 | 0.05937 | +1.66% | 1.65x |
| 4 | PENGU/USD | 78.214 | 0.003391 | -1.31% | 1.21x |
| 5 | NEAR/USD | 69.735 | 2.2617 | +1.32% | 7.39x |
| 6 | CAP/USD | 64.814 | 0.104926 | +0.27% | 1.17x |
| 7 | ALGO/USD | 61.657 | 0.10924 | +0.57% | 0.31x |
| 8 | FIL/USD | 56.648 | 0.4359 | +1.01% | 0.76x |
| 9 | LTC/USD | 55.310 | 39.98 | +0.43% | 3.24x |
| 10 | XMR/USD | 50.520 | 397.67 | +0.24% | 1.83x |
| 11 | TRX/USD | 41.589 | 0.286361 | +0.01% | 1.14x |
| 12 | PROS/USD | 33.045 | 0.5715 | -0.19% | 2.09x |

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

- Persisted scans: 5825; predictions: 55971; observations: 3517735.
- Matured sampled outcomes across 1/6/24/48h: 170399; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52564107762 · **Generation:** 5825 · **Legacy run:** 52564107762
**Main quote time:** 2026-12-29T16:33:30.676676+00:00 · **Legacy report time:** 2026-12-29T16:34:07.512812+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 869.5 | 126.83 | +3.07% | 3.03x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09663 | 108.35 | +0.92% | 2.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.05937 | 93.25 | +1.66% | 1.65x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.2617 | 91.34 | +1.32% | 7.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PENGU/USD | 0.003391 | 73.81 | -1.31% | 1.21x | WEAK 42/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | LTC/USD ⭐ | 39.98 | 72.45 | +0.43% | 3.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | CAP/USD ⭐ | 0.104926 | 67.84 | +0.27% | 1.17x | STRONG 79/100 | HIGH 67/100 | Watch |
| 8 | XMR/USD | 397.67 | 60.06 | +0.24% | 1.83x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | FIL/USD | 0.4359 | 59.36 | +1.01% | 0.76x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 10 | ALGO/USD | 0.10924 | 57.56 | +0.57% | 0.31x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | PROS/USD | 0.5715 | 43.01 | -0.19% | 2.09x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 12 | TRX/USD | 0.286361 | 43.00 | +0.01% | 1.14x | MODERATE 46/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 870.75 | 100.00 | +3.07% | 3.03x | 34565 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09668 | 92.95 | +0.92% | 2.49x | 13399 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.104854 | 88.15 | +0.27% | 1.17x | 4799 | STRONG 89/100 | HIGH 67/100 | Watch |
| 4 | STRK/USD ⭐ | 0.05937 | 86.22 | +1.66% | 1.65x | 8872 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.2658 | 84.02 | +1.32% | 7.39x | 12454 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD ⭐ | 40.01 | 62.01 | +0.43% | 3.24x | 14304 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | AKE/USD | 0.00038081 | 61.59 | +0.45% | 13.30x | 5805 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ZEC/USD, CC/USD, STRK/USD, NEAR/USD, LTC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
