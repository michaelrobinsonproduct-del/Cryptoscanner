# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T11:57:14.047868+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46640952492
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 13253a4dc35db037ecb93801c6eef451393cd8ae (atomic ledger/results publication)
**Ledger generation:** 2583 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002969 | 107.008 | 91.163 | +5.92% | +0.17% | 4.36x | 6.7 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.795 | 89.493 | 80.984 | +6.61% | -0.90% | 2.30x | 5.0 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STX/USD | 0.2798 | 83.112 | 71.183 | +6.43% | +0.83% | 1.78x | 10.7 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.16 | 82.233 | 76.841 | +3.22% | -0.62% | 1.85x | 1.4 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 25.485 | 78.785 | 82.568 | +4.55% | -1.66% | 1.45x | 8.6 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | USELESS/USD | 0.09247 | 77.496 | 76.067 | +10.77% | +1.88% | 0.20x | 12.9 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.109 | 74.261 | 79.927 | +5.01% | +0.28% | 0.30x | 9.2 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 3.2612 | 73.985 | 80.609 | +3.94% | -0.24% | 0.46x | 4.0 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 61214.9 | 72.803 | 74.707 | +2.82% | -0.15% | 0.89x | 0.0 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.125699 | 69.144 | 63.900 | +1.28% | -0.04% | 1.55x | 0.1 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1709.54 | 69.062 | 74.353 | +2.77% | -0.08% | 0.51x | 0.1 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SYRUP/USD | 0.07715 | 67.647 | 68.963 | +10.15% | +0.78% | 0.48x | 16.8 | 2026-12-01T11:57:07.336817+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 91.163 | 0.002969 | +0.17% | 4.36x |
| 2 | VVV/USD | 82.568 | 25.485 | -1.66% | 1.45x |
| 3 | TRUMP/USD | 80.984 | 0.795 | -0.90% | 2.30x |
| 4 | NEAR/USD | 80.609 | 3.2612 | -0.24% | 0.46x |
| 5 | ENA/USD | 79.927 | 0.109 | +0.28% | 0.30x |
| 6 | HYPE/USD | 76.841 | 70.16 | -0.62% | 1.85x |
| 7 | USELESS/USD | 76.067 | 0.09247 | +1.88% | 0.20x |
| 8 | XBT/USD | 74.707 | 61214.9 | -0.15% | 0.89x |
| 9 | ETH/USD | 74.353 | 1709.54 | -0.08% | 0.51x |
| 10 | STX/USD | 71.183 | 0.2798 | +0.83% | 1.78x |
| 11 | SYRUP/USD | 68.963 | 0.07715 | +0.78% | 0.48x |
| 12 | XLM/USD | 63.900 | 0.125699 | -0.04% | 1.55x |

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

- Persisted scans: 2583; predictions: 23192; observations: 1565574.
- Matured sampled outcomes across 1/6/24/48h: 61370; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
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

**Writer:** 46640952492 · **Generation:** 2583 · **Legacy run:** 46640952492
**Main quote time:** 2026-12-01T11:57:14.047868+00:00 · **Legacy report time:** 2026-12-01T11:58:09.398993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002969 | 107.01 | +0.17% | 4.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD | 0.795 | 89.49 | -0.90% | 2.30x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | STX/USD | 0.2798 | 83.11 | +0.83% | 1.78x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 4 | HYPE/USD | 70.16 | 82.23 | -0.62% | 1.85x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 25.485 | 78.79 | -1.66% | 1.45x | MODERATE 59/100 | HIGH 65/100 | Do nothing |
| 6 | USELESS/USD | 0.09247 | 77.50 | +1.88% | 0.20x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD | 0.109 | 74.26 | +0.28% | 0.30x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 3.2612 | 73.98 | -0.24% | 0.46x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 61214.9 | 72.80 | -0.15% | 0.89x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.125699 | 69.14 | -0.04% | 1.55x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1709.54 | 69.06 | -0.08% | 0.51x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | SYRUP/USD | 0.07715 | 67.65 | +0.78% | 0.48x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.05621 | 95.14 | +2.85% | 3.53x | 6989 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.00297 | 92.33 | +0.17% | 4.36x | 7117 | STRONG 96/100 | HIGH 61/100 | Watch |
| 3 | XTEN/USD | 0.1528 | 86.83 | +0.39% | 1.16x | 17217 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
