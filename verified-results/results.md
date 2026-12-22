# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:12:32.989342+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51042229173
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7dd479be9d695074e6479a277ec5eb83236e9394 (atomic ledger/results publication)
**Ledger generation:** 5009 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10176 | 90.939 | 89.082 | +5.57% | +0.42% | 0.97x | 9.8 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.1567 | 84.004 | 91.996 | +6.11% | -0.55% | 0.48x | 11.5 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ZEC/USD | 617.61 | 78.313 | 62.268 | +1.37% | +0.21% | 8.49x | 4.7 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 66.13 | 77.093 | 64.556 | +1.47% | -0.11% | 2.31x | 1.5 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 42.38 | 75.612 | 59.904 | +1.73% | +0.14% | 2.72x | 4.7 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2652 | 74.900 | 77.653 | +10.92% | +0.88% | 0.28x | 11.3 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278943 | 65.057 | 50.722 | +0.54% | +0.06% | 2.40x | 0.7 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DCR/USD | 7.467 | 61.490 | 44.341 | +2.29% | +0.43% | 7.02x | 5.4 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XBT/USD | 45530.8 | 61.287 | 63.281 | +1.18% | -0.03% | 0.81x | 0.0 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0479626 | 61.103 | 45.657 | +0.56% | +0.09% | 2.64x | 0.6 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 444.77 | 57.285 | 41.970 | +0.86% | +0.06% | 11.63x | 2.7 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5614 | 56.608 | 56.863 | +0.39% | +0.25% | 0.85x | 1.8 | 2026-12-22T11:12:25.375376+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 91.996 | 0.1567 | -0.55% | 0.48x |
| 2 | ALGO/USD | 89.082 | 0.10176 | +0.42% | 0.97x |
| 3 | WLD/USD | 77.653 | 0.2652 | +0.88% | 0.28x |
| 4 | HYPE/USD | 64.556 | 66.13 | -0.11% | 2.31x |
| 5 | XBT/USD | 63.281 | 45530.8 | -0.03% | 0.81x |
| 6 | ZEC/USD | 62.268 | 617.61 | +0.21% | 8.49x |
| 7 | LTC/USD | 59.904 | 42.38 | +0.14% | 2.72x |
| 8 | SUI/USD | 56.863 | 0.5614 | +0.25% | 0.85x |
| 9 | TRX/USD | 50.722 | 0.278943 | +0.06% | 2.40x |
| 10 | XDG/USD | 45.657 | 0.0479626 | +0.09% | 2.64x |
| 11 | DCR/USD | 44.341 | 7.467 | +0.43% | 7.02x |
| 12 | BNB/USD | 41.970 | 444.77 | +0.06% | 11.63x |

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

- Persisted scans: 5009; predictions: 48763; observations: 3026408.
- Matured sampled outcomes across 1/6/24/48h: 142822; gap abstentions: 48823. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51042229173 · **Generation:** 5009 · **Legacy run:** 51042229173
**Main quote time:** 2026-12-22T11:12:32.989342+00:00 · **Legacy report time:** 2026-12-22T11:13:09.578105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10176 | 90.94 | +0.42% | 0.97x | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | ONDO/USD | 0.1567 | 84.00 | -0.55% | 0.48x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 3 | ZEC/USD ⭐ | 617.61 | 78.31 | +0.21% | 8.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 66.13 | 77.09 | -0.11% | 2.31x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD ⭐ | 42.38 | 75.61 | +0.14% | 2.72x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | WLD/USD | 0.2652 | 74.90 | +0.88% | 0.28x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 7 | TRX/USD ⭐ | 0.278943 | 65.06 | +0.06% | 2.40x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | DCR/USD ⭐ | 7.467 | 61.49 | +0.43% | 7.02x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 9 | XBT/USD | 45530.8 | 61.29 | -0.03% | 0.81x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0479626 | 61.10 | +0.09% | 2.64x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 444.77 | 57.28 | +0.06% | 11.63x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5614 | 56.61 | +0.25% | 0.85x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 617.61 | 71.93 | +0.21% | 8.49x | 25601 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 42.31 | 65.65 | +0.14% | 2.72x | 12160 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.467 | 63.63 | +0.43% | 7.02x | 3064 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 4 | TRX/USD ⭐ | 0.278946 | 59.58 | +0.06% | 2.40x | 5789 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, LTC/USD, TRX/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
