# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T22:54:00.569347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46988813502
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1531445f1efcdc5d9902ce138f5109c2c75ccf24 (atomic ledger/results publication)
**Ledger generation:** 2785 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00919 | 102.857 | 84.582 | +6.61% | +0.66% | 5.19x | 10.9 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1233 | 87.654 | 72.251 | +6.57% | +0.08% | 9.47x | 8.1 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.224 | 70.384 | 70.791 | +2.41% | -0.76% | 1.34x | 2.2 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 391.65 | 49.760 | 55.014 | +0.90% | -0.06% | 0.51x | 12.5 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | TAO/USD | 184.3196 | 48.715 | 55.589 | +1.48% | -0.50% | 0.56x | 6.8 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.291199 | 46.133 | 45.106 | +1.01% | -0.03% | 1.12x | 1.1 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.66415 | 41.310 | 36.281 | +0.27% | -0.01% | 1.51x | 1.5 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 2.8978 | 41.050 | 47.148 | +2.10% | -0.06% | 0.42x | 16.5 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07589 | 36.278 | 41.303 | +1.17% | +0.17% | 0.41x | 5.3 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XAUT/USD | 3649.3 | 34.096 | 44.047 | +1.67% | +0.00% | 0.00x | 1.4 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SPX/USD | 0.278 | 31.040 | 29.686 | +0.54% | -0.18% | 1.23x | 10.8 | 2026-12-02T22:53:53.218239+00:00 | Not calibrated | WEAK 21/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.582 | 0.00919 | +0.66% | 5.19x |
| 2 | PONS/USD | 72.251 | 0.1233 | +0.08% | 9.47x |
| 3 | NEAR/USD | 70.791 | 3.224 | -0.76% | 1.34x |
| 4 | TAO/USD | 55.589 | 184.3196 | -0.50% | 0.56x |
| 5 | XMR/USD | 55.014 | 391.65 | -0.06% | 0.51x |
| 6 | PIEVERSE/USD | 47.148 | 2.8978 | -0.06% | 0.42x |
| 7 | TRX/USD | 45.106 | 0.291199 | -0.03% | 1.12x |
| 8 | XAUT/USD | 44.047 | 3649.3 | +0.00% | 0.00x |
| 9 | CC/USD | 41.303 | 0.07589 | +0.17% | 0.41x |
| 10 | AUD/USD | 36.281 | 0.66415 | -0.01% | 1.51x |
| 11 | SPX/USD | 29.686 | 0.278 | -0.18% | 1.23x |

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

- Persisted scans: 2785; predictions: 25485; observations: 1688939.
- Matured sampled outcomes across 1/6/24/48h: 70648; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46988813502 · **Generation:** 2785 · **Legacy run:** 46988813502
**Main quote time:** 2026-12-02T22:54:00.569347+00:00 · **Legacy report time:** 2026-12-02T22:54:51.092322+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00919 | 102.86 | +0.66% | 5.19x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1233 | 87.65 | +0.08% | 9.47x | STRONG 99/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD | 3.224 | 70.38 | -0.76% | 1.34x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 391.65 | 49.76 | -0.06% | 0.51x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | TAO/USD | 184.3196 | 48.71 | -0.50% | 0.56x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRX/USD | 0.291199 | 46.13 | -0.03% | 1.12x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | AUD/USD | 0.66415 | 41.31 | -0.01% | 1.51x | WEAK 41/100 | HIGH 66/100 | Watch |
| 8 | PIEVERSE/USD | 2.8978 | 41.05 | -0.06% | 0.42x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | CC/USD | 0.07589 | 36.28 | +0.17% | 0.41x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 10 | XAUT/USD | 3649.3 | 34.10 | +0.00% | 0.00x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 11 | SPX/USD | 0.278 | 31.04 | -0.18% | 1.23x | WEAK 21/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00919 | 89.00 | +0.66% | 5.19x | 14538 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.123 | 76.90 | +0.08% | 9.47x | 2384 | STRONG 93/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
