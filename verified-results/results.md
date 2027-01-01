# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T16:16:54.705897+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53163708442
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3d85e90f8f14b0256b1809e1128fc5b708f860c8 (atomic ledger/results publication)
**Ledger generation:** 6165 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0818 | 114.432 | 89.938 | +6.04% | +1.90% | 4.76x | 14.7 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.685 | 94.207 | 97.577 | +7.52% | +0.11% | 0.61x | 4.8 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04299 | 90.422 | 76.817 | +5.96% | -0.28% | 3.95x | 2.3 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.78513 | 84.137 | 79.176 | +7.64% | +1.44% | 0.78x | 22.3 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2575 | 82.837 | 73.837 | +6.19% | -0.16% | 1.98x | 3.9 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XRP/USD | 0.74861 | 80.515 | 64.257 | +1.33% | +0.25% | 6.01x | 0.1 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | USELESS/USD | 0.10651 | 79.883 | 77.772 | +9.68% | +1.42% | 0.50x | 16.0 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 72.62 | 79.695 | 80.718 | +3.77% | +0.54% | 0.63x | 1.4 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.00385 | 78.953 | 73.626 | +4.85% | +1.30% | 0.88x | 10.4 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129354 | 78.147 | 79.284 | +3.82% | +0.35% | 0.71x | 4.9 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 60.69 | 75.225 | 65.427 | +1.61% | +0.38% | 1.79x | 1.6 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ETH/USD | 1615.78 | 72.229 | 62.983 | +1.14% | +0.23% | 1.81x | 0.1 | 2027-01-01T16:16:48.785178+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.577 | 2.685 | +0.11% | 0.61x |
| 2 | STRK/USD | 89.938 | 0.0818 | +1.90% | 4.76x |
| 3 | HYPE/USD | 80.718 | 72.62 | +0.54% | 0.63x |
| 4 | ADA/USD | 79.284 | 0.129354 | +0.35% | 0.71x |
| 5 | DGAI/USD | 79.176 | 0.78513 | +1.44% | 0.78x |
| 6 | USELESS/USD | 77.772 | 0.10651 | +1.42% | 0.50x |
| 7 | NIGHT/USD | 76.817 | 0.04299 | -0.28% | 3.95x |
| 8 | TIA/USD | 73.837 | 0.2575 | -0.16% | 1.98x |
| 9 | PUMP/USD | 73.626 | 0.00385 | +1.30% | 0.88x |
| 10 | SOL/USD | 65.427 | 60.69 | +0.38% | 1.79x |
| 11 | XRP/USD | 64.257 | 0.74861 | +0.25% | 6.01x |
| 12 | ETH/USD | 62.983 | 1615.78 | +0.23% | 1.81x |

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

- Persisted scans: 6165; predictions: 59871; observations: 3723430.
- Matured sampled outcomes across 1/6/24/48h: 186178; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53163708442 · **Generation:** 6165 · **Legacy run:** 53163708442
**Main quote time:** 2027-01-01T16:16:54.705897+00:00 · **Legacy report time:** 2027-01-01T16:17:35.590620+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0818 | 114.43 | +1.90% | 4.76x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD | 2.685 | 94.21 | +0.11% | 0.61x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.04299 | 90.42 | -0.28% | 3.95x | STRONG 75/100 | HIGH 66/100 | Watch |
| 4 | DGAI/USD | 0.78513 | 84.14 | +1.44% | 0.78x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 5 | TIA/USD | 0.2575 | 82.84 | -0.16% | 1.98x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 6 | XRP/USD | 0.74861 | 80.52 | +0.25% | 6.01x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | USELESS/USD | 0.10651 | 79.88 | +1.42% | 0.50x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 72.62 | 79.69 | +0.54% | 0.63x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | PUMP/USD | 0.00385 | 78.95 | +1.30% | 0.88x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 10 | ADA/USD | 0.129354 | 78.15 | +0.35% | 0.71x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 60.69 | 75.23 | +0.38% | 1.79x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 12 | ETH/USD | 1615.78 | 72.23 | +0.23% | 1.81x | STRONG 81/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08191 | 98.70 | +1.90% | 4.76x | 9791 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 39.012 | 91.69 | +2.56% | 1.51x | 8304 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 3 | ENA/USD | 0.1267 | 80.69 | +1.12% | 2.37x | 4245 | STRONG 90/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
