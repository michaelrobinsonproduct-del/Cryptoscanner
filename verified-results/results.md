# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T14:38:11.378820+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46904186467
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ad0ac360147d4ecb4fcce5c59453c6712d2937f5 (atomic ledger/results publication)
**Ledger generation:** 2740 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00921 | 95.996 | 83.251 | +6.84% | +2.22% | 1.17x | 10.8 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 2 | QNT/USD | 148.55 | 77.164 | 61.523 | +3.59% | +0.13% | 3.01x | 4.7 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6708 | 69.709 | 52.095 | +0.52% | +0.52% | 13.10x | 4.5 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BILL/USD | 0.004484 | 69.201 | 63.548 | +5.16% | +0.72% | 1.21x | 6.7 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0590066 | 67.856 | 53.507 | +0.56% | -0.13% | 3.88x | 0.8 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.026965 | 58.533 | 63.685 | +5.15% | +0.06% | 0.45x | 7.4 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SPACE/USD | 0.0065 | 58.111 | 55.128 | +6.24% | +0.06% | 1.27x | 40.0 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | VVV/USD | 25.005 | 58.050 | 40.016 | +0.33% | +1.03% | 2.29x | 8.8 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | FIL/USD | 0.5362 | 51.783 | 55.397 | +3.87% | +0.66% | 0.31x | 7.5 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | POL/USD | 0.07513 | 50.645 | 33.578 | +0.59% | +0.41% | 3.51x | 4.0 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.004489 | 50.463 | 40.780 | +1.49% | +0.60% | 1.67x | 2.2 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 12 | CC/USD | 0.07758 | 49.679 | 55.135 | +3.43% | -0.09% | 0.50x | 9.0 | 2026-12-02T14:38:03.106830+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.251 | 0.00921 | +2.22% | 1.17x |
| 2 | SENT/USD | 63.685 | 0.026965 | +0.06% | 0.45x |
| 3 | BILL/USD | 63.548 | 0.004484 | +0.72% | 1.21x |
| 4 | QNT/USD | 61.523 | 148.55 | +0.13% | 3.01x |
| 5 | FIL/USD | 55.397 | 0.5362 | +0.66% | 0.31x |
| 6 | CC/USD | 55.135 | 0.07758 | -0.09% | 0.50x |
| 7 | SPACE/USD | 55.128 | 0.0065 | +0.06% | 1.27x |
| 8 | XDG/USD | 53.507 | 0.0590066 | -0.13% | 3.88x |
| 9 | SUI/USD | 52.095 | 0.6708 | +0.52% | 13.10x |
| 10 | PENGU/USD | 40.780 | 0.004489 | +0.60% | 1.67x |
| 11 | VVV/USD | 40.016 | 25.005 | +1.03% | 2.29x |
| 12 | POL/USD | 33.578 | 0.07513 | +0.41% | 3.51x |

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

- Persisted scans: 2740; predictions: 24946; observations: 1661476.
- Matured sampled outcomes across 1/6/24/48h: 68446; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 321 (sampled only; not a success-rate estimate).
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

**Writer:** 46904186467 · **Generation:** 2740 · **Legacy run:** 46904186467
**Main quote time:** 2026-12-02T14:38:11.378820+00:00 · **Legacy report time:** 2026-12-02T14:39:06.191454+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00921 | 96.00 | +2.22% | 1.17x | STRONG 88/100 | HIGH 68/100 | Watch |
| 2 | QNT/USD ⭐ | 148.55 | 77.16 | +0.13% | 3.01x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6708 | 69.71 | +0.52% | 13.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | BILL/USD ⭐ | 0.004484 | 69.20 | +0.72% | 1.21x | STRONG 80/100 | VERY_HIGH 74/100 | Watch |
| 5 | XDG/USD | 0.0590066 | 67.86 | -0.13% | 3.88x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD | 0.026965 | 58.53 | +0.06% | 0.45x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 7 | SPACE/USD ⭐ | 0.0065 | 58.11 | +0.06% | 1.27x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 8 | VVV/USD | 25.005 | 58.05 | +1.03% | 2.29x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | FIL/USD | 0.5362 | 51.78 | +0.66% | 0.31x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 10 | POL/USD | 0.07513 | 50.64 | +0.41% | 3.51x | STRONG 80/100 | HIGH 67/100 | Watch |
| 11 | PENGU/USD | 0.004489 | 50.46 | +0.60% | 1.67x | STRONG 70/100 | HIGH 67/100 | Watch |
| 12 | CC/USD | 0.07758 | 49.68 | -0.09% | 0.50x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00918 | 85.49 | +2.22% | 1.17x | 13363 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD ⭐ | 148.55 | 84.29 | +0.13% | 3.01x | 6182 | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | SPACE/USD ⭐ | 0.006526 | 72.10 | +0.06% | 1.27x | 4384 | MODERATE 56/100 | EXTREME 89/100 | Do nothing |
| 4 | BILL/USD ⭐ | 0.004484 | 68.01 | +0.72% | 1.21x | 1988 | STRONG 79/100 | VERY_HIGH 74/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6714 | 60.32 | +0.52% | 13.10x | 4793 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, QNT/USD, SUI/USD, BILL/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
