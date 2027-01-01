# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T16:31:59.155356+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53165554053
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ab289c2b16802d76b513f56b980e257c705df04 (atomic ledger/results publication)
**Ledger generation:** 6166 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1303 | 107.480 | 77.472 | +6.63% | +3.00% | 3.42x | 15.4 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003925 | 106.309 | 85.217 | +6.89% | +2.76% | 1.73x | 10.2 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.08131 | 101.732 | 87.287 | +5.41% | -0.11% | 6.12x | 11.1 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.6858 | 100.638 | 97.012 | +7.55% | +0.32% | 1.20x | 6.0 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1188 | 92.469 | 71.942 | +6.83% | +1.11% | 31.85x | 8.4 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 72.39 | 91.487 | 78.416 | +3.44% | -0.39% | 6.52x | 1.4 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04334 | 90.492 | 80.211 | +6.83% | +0.98% | 1.54x | 2.3 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 8 | TIA/USD | 0.2585 | 88.606 | 71.663 | +6.60% | +0.39% | 2.88x | 11.6 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 60.81 | 83.317 | 66.835 | +1.81% | +0.30% | 6.89x | 1.6 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XRP/USD | 0.74957 | 81.001 | 65.166 | +1.46% | +0.17% | 8.98x | 0.1 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ZEC/USD | 1034.13 | 79.367 | 69.237 | +2.28% | +0.37% | 1.83x | 3.4 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | DGAI/USD | 0.77644 | 78.529 | 84.921 | +6.45% | -1.02% | 0.87x | 10.4 | 2027-01-01T16:31:53.692102+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 78/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.012 | 2.6858 | +0.32% | 1.20x |
| 2 | STRK/USD | 87.287 | 0.08131 | -0.11% | 6.12x |
| 3 | PUMP/USD | 85.217 | 0.003925 | +2.76% | 1.73x |
| 4 | DGAI/USD | 84.921 | 0.77644 | -1.02% | 0.87x |
| 5 | NIGHT/USD | 80.211 | 0.04334 | +0.98% | 1.54x |
| 6 | HYPE/USD | 78.416 | 72.39 | -0.39% | 6.52x |
| 7 | ENA/USD | 77.472 | 0.1303 | +3.00% | 3.42x |
| 8 | PONS/USD | 71.942 | 0.1188 | +1.11% | 31.85x |
| 9 | TIA/USD | 71.663 | 0.2585 | +0.39% | 2.88x |
| 10 | ZEC/USD | 69.237 | 1034.13 | +0.37% | 1.83x |
| 11 | SOL/USD | 66.835 | 60.81 | +0.30% | 6.89x |
| 12 | XRP/USD | 65.166 | 0.74957 | +0.17% | 8.98x |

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

- Persisted scans: 6166; predictions: 59883; observations: 3724036.
- Matured sampled outcomes across 1/6/24/48h: 186238; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53165554053 · **Generation:** 6166 · **Legacy run:** 53165554053
**Main quote time:** 2027-01-01T16:31:59.155356+00:00 · **Legacy report time:** 2027-01-01T16:32:35.318788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1303 | 107.48 | +3.00% | 3.42x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003925 | 106.31 | +2.76% | 1.73x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.08131 | 101.73 | -0.11% | 6.12x | STRONG 75/100 | HIGH 67/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.6858 | 100.64 | +0.32% | 1.20x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | PONS/USD | 0.1188 | 92.47 | +1.11% | 31.85x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | HYPE/USD | 72.39 | 91.49 | -0.39% | 6.52x | STRONG 76/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04334 | 90.49 | +0.98% | 1.54x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 8 | TIA/USD | 0.2585 | 88.61 | +0.39% | 2.88x | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 9 | SOL/USD | 60.81 | 83.32 | +0.30% | 6.89x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 10 | XRP/USD | 0.74957 | 81.00 | +0.17% | 8.98x | STRONG 86/100 | HIGH 55/100 | Watch |
| 11 | ZEC/USD ⭐ | 1034.13 | 79.37 | +0.37% | 1.83x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 12 | DGAI/USD | 0.77644 | 78.53 | -1.02% | 0.87x | WEAK 39/100 | VERY_HIGH 78/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.94 | 96.02 | +2.46% | 2.41x | 9026 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1302 | 92.09 | +3.00% | 3.42x | 4390 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.00391 | 90.08 | +2.76% | 1.73x | 5635 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.679 | 89.82 | +0.32% | 1.20x | 21225 | STRONG 90/100 | HIGH 62/100 | Watch |
| 5 | USELESS/USD | 0.1093 | 87.94 | +3.54% | 1.88x | 4231 | STRONG 79/100 | VERY_HIGH 77/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.04334 | 84.67 | +0.98% | 1.54x | 5607 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 1034.33 | 79.52 | +0.37% | 1.83x | 34084 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | ONDO/USD | 0.13976 | 74.80 | +0.09% | 1.08x | 6876 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ENA/USD, PUMP/USD, NEAR/USD, NIGHT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
