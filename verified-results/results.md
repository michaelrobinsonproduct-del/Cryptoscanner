# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T14:27:57.828883+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46902229408
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 23d84fce1ec723f9d26c8aa3665913432140a5b0 (atomic ledger/results publication)
**Ledger generation:** 2739 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00919 | 91.631 | 83.145 | +6.61% | +2.12% | 0.79x | 10.9 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 2 | QNT/USD | 148.15 | 72.391 | 58.600 | +3.31% | -0.24% | 2.99x | 6.7 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SPACE/USD | 0.006514 | 71.212 | 71.034 | +6.47% | +0.70% | 0.67x | 10.8 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | XDG/USD | 0.0589009 | 64.558 | 52.298 | +0.38% | -0.55% | 2.97x | 0.8 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6695 | 64.330 | 51.191 | +0.33% | -0.37% | 5.36x | 3.0 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BILL/USD | 0.00447 | 64.107 | 58.999 | +4.83% | +0.88% | 1.07x | 11.2 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | TRX/USD | 0.292263 | 62.958 | 49.039 | +1.38% | -0.22% | 7.88x | 0.4 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 4.8782 | 55.394 | 44.012 | +1.38% | -0.72% | 7.00x | 5.1 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FIL/USD | 0.5333 | 49.737 | 51.438 | +3.31% | -0.56% | 1.11x | 7.5 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | CC/USD | 0.07724 | 44.174 | 53.245 | +2.97% | -0.71% | 0.45x | 6.5 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | SENT/USD | 0.026603 | 44.096 | 54.289 | +3.74% | -0.93% | 0.45x | 6.4 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | POL/USD | 0.07495 | 43.540 | 30.601 | +0.35% | -0.41% | 3.77x | 6.7 | 2026-12-02T14:27:49.634566+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.145 | 0.00919 | +2.12% | 0.79x |
| 2 | SPACE/USD | 71.034 | 0.006514 | +0.70% | 0.67x |
| 3 | BILL/USD | 58.999 | 0.00447 | +0.88% | 1.07x |
| 4 | QNT/USD | 58.600 | 148.15 | -0.24% | 2.99x |
| 5 | SENT/USD | 54.289 | 0.026603 | -0.93% | 0.45x |
| 6 | CC/USD | 53.245 | 0.07724 | -0.71% | 0.45x |
| 7 | XDG/USD | 52.298 | 0.0589009 | -0.55% | 2.97x |
| 8 | FIL/USD | 51.438 | 0.5333 | -0.56% | 1.11x |
| 9 | SUI/USD | 51.191 | 0.6695 | -0.37% | 5.36x |
| 10 | TRX/USD | 49.039 | 0.292263 | -0.22% | 7.88x |
| 11 | UNI/USD | 44.012 | 4.8782 | -0.72% | 7.00x |
| 12 | POL/USD | 30.601 | 0.07495 | -0.41% | 3.77x |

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

- Persisted scans: 2739; predictions: 24934; observations: 1660865.
- Matured sampled outcomes across 1/6/24/48h: 68398; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 320 (sampled only; not a success-rate estimate).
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

**Writer:** 46902229408 · **Generation:** 2739 · **Legacy run:** 46902229408
**Main quote time:** 2026-12-02T14:27:57.828883+00:00 · **Legacy report time:** 2026-12-02T14:28:46.909950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00919 | 91.63 | +2.12% | 0.79x | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | QNT/USD | 148.15 | 72.39 | -0.24% | 2.99x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | SPACE/USD | 0.006514 | 71.21 | +0.70% | 0.67x | MODERATE 61/100 | EXTREME 88/100 | Do nothing |
| 4 | XDG/USD | 0.0589009 | 64.56 | -0.55% | 2.97x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.6695 | 64.33 | -0.37% | 5.36x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | BILL/USD ⭐ | 0.00447 | 64.11 | +0.88% | 1.07x | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 7 | TRX/USD | 0.292263 | 62.96 | -0.22% | 7.88x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 4.8782 | 55.39 | -0.72% | 7.00x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | FIL/USD | 0.5333 | 49.74 | -0.56% | 1.11x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 10 | CC/USD | 0.07724 | 44.17 | -0.71% | 0.45x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | SENT/USD | 0.026603 | 44.10 | -0.93% | 0.45x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 12 | POL/USD | 0.07495 | 43.54 | -0.41% | 3.77x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RARE/USD | 0.01183 | 87.13 | +8.32% | 18.72x | 8111 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 2 | BILL/USD ⭐ | 0.004481 | 67.95 | +0.88% | 1.07x | 1989 | STRONG 79/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
