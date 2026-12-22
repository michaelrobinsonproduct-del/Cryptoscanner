# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T22:54:47.098808+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51190599606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bf50668d7ae12030a2662cf13fbc4316b302bb0 (atomic ledger/results publication)
**Ledger generation:** 5078 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0515664 | 115.947 | 97.566 | +8.12% | +0.68% | 3.89x | 4.9 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.16073 | 112.888 | 95.639 | +8.84% | +1.24% | 2.10x | 8.7 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.68 | 109.136 | 98.988 | +6.40% | +0.71% | 1.66x | 1.6 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 48716.2 | 107.809 | 99.980 | +8.26% | +0.43% | 1.57x | 0.0 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 69.5 | 107.597 | 98.561 | +6.64% | +1.54% | 1.13x | 2.9 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.29 | 106.307 | 89.689 | +5.21% | +0.82% | 2.25x | 3.5 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.78843 | 104.456 | 86.943 | +4.62% | +0.50% | 2.76x | 0.8 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.5868 | 92.078 | 88.698 | +4.94% | +0.67% | 1.00x | 1.7 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1563.22 | 91.852 | 90.530 | +5.21% | +0.40% | 0.93x | 1.9 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CC/USD | 0.08375 | 90.393 | 72.323 | +4.35% | +0.61% | 2.52x | 1.2 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 43.52 | 89.410 | 85.103 | +4.46% | +1.05% | 0.91x | 2.3 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 12 | VVV/USD | 30.029 | 88.971 | 76.650 | +3.16% | -0.54% | 7.22x | 1.0 | 2026-12-22T22:54:39.164024+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.980 | 48716.2 | +0.43% | 1.57x |
| 2 | SOL/USD | 98.988 | 61.68 | +0.71% | 1.66x |
| 3 | HYPE/USD | 98.561 | 69.5 | +1.54% | 1.13x |
| 4 | XDG/USD | 97.566 | 0.0515664 | +0.68% | 3.89x |
| 5 | ONDO/USD | 95.639 | 0.16073 | +1.24% | 2.10x |
| 6 | ETH/USD | 90.530 | 1563.22 | +0.40% | 0.93x |
| 7 | NEAR/USD | 89.689 | 2.29 | +0.82% | 2.25x |
| 8 | SUI/USD | 88.698 | 0.5868 | +0.67% | 1.00x |
| 9 | XRP/USD | 86.943 | 0.78843 | +0.50% | 2.76x |
| 10 | LTC/USD | 85.103 | 43.52 | +1.05% | 0.91x |
| 11 | VVV/USD | 76.650 | 30.029 | -0.54% | 7.22x |
| 12 | CC/USD | 72.323 | 0.08375 | +0.61% | 2.52x |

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

- Persisted scans: 5078; predictions: 49561; observations: 3067185.
- Matured sampled outcomes across 1/6/24/48h: 144733; gap abstentions: 49351. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51190599606 · **Generation:** 5078 · **Legacy run:** 51190599606
**Main quote time:** 2026-12-22T22:54:47.098808+00:00 · **Legacy report time:** 2026-12-22T22:55:38.452153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0515664 | 115.95 | +0.68% | 3.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16073 | 112.89 | +1.24% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 61.68 | 109.14 | +0.71% | 1.66x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48716.2 | 107.81 | +0.43% | 1.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 69.5 | 107.60 | +1.54% | 1.13x | STRONG 95/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.29 | 106.31 | +0.82% | 2.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.78843 | 104.46 | +0.50% | 2.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD | 0.5868 | 92.08 | +0.67% | 1.00x | STRONG 81/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1563.22 | 91.85 | +0.40% | 0.93x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | CC/USD | 0.08375 | 90.39 | +0.61% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | LTC/USD | 43.52 | 89.41 | +1.05% | 0.91x | STRONG 75/100 | HIGH 62/100 | Watch |
| 12 | VVV/USD | 30.029 | 88.97 | -0.54% | 7.22x | STRONG 74/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.66 | 100.00 | +1.72% | 1.60x | 13840 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 48764.1 | 100.00 | +0.85% | 1.22x | 186645 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD ⭐ | 0.78985 | 99.22 | +0.72% | 1.28x | 36360 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2932 | 95.80 | +1.43% | 1.28x | 19957 | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0516161 | 95.28 | +0.76% | 3.30x | 10040 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD | 466.52 | 94.47 | +0.47% | 8.24x | 3865 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ONDO/USD ⭐ | 0.16007 | 91.59 | +1.61% | 1.44x | 22660 | STRONG 96/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XDG/USD, ONDO/USD, XBT/USD, HYPE/USD, NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
