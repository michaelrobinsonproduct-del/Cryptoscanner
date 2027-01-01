# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T17:32:22.620076+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53172851477
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e96df1e6cb7149c8e1704b42fb2bad3e5ebbc33 (atomic ledger/results publication)
**Ledger generation:** 6170 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 73.79 | 106.959 | 92.433 | +5.44% | -0.10% | 2.74x | 1.4 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.7198 | 100.873 | 96.138 | +8.91% | +0.88% | 1.03x | 7.7 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ADA/USD | 0.129967 | 96.937 | 83.393 | +4.31% | -0.29% | 7.00x | 3.5 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003757 | 92.758 | 74.552 | +6.34% | +0.64% | 2.74x | 8.0 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04299 | 89.906 | 76.297 | +5.96% | -0.28% | 8.35x | 2.3 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ZEC/USD | 1042.61 | 89.258 | 75.889 | +3.11% | -0.33% | 5.35x | 1.8 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.14 | 84.318 | 70.706 | +2.36% | -0.28% | 3.66x | 1.6 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75365 | 83.257 | 69.033 | +2.01% | -0.16% | 5.04x | 0.1 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003878 | 83.227 | 79.611 | +5.61% | -2.28% | 2.98x | 10.3 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1623.06 | 80.460 | 66.174 | +1.60% | -0.14% | 8.04x | 0.1 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1308 | 79.752 | 77.634 | +7.04% | +0.31% | 1.06x | 15.3 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5432 | 75.944 | 65.325 | +4.16% | -0.15% | 2.14x | 1.8 | 2027-01-01T17:32:16.657250+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.138 | 2.7198 | +0.88% | 1.03x |
| 2 | HYPE/USD | 92.433 | 73.79 | -0.10% | 2.74x |
| 3 | ADA/USD | 83.393 | 0.129967 | -0.29% | 7.00x |
| 4 | PUMP/USD | 79.611 | 0.003878 | -2.28% | 2.98x |
| 5 | ENA/USD | 77.634 | 0.1308 | +0.31% | 1.06x |
| 6 | NIGHT/USD | 76.297 | 0.04299 | -0.28% | 8.35x |
| 7 | ZEC/USD | 75.889 | 1042.61 | -0.33% | 5.35x |
| 8 | PENGU/USD | 74.552 | 0.003757 | +0.64% | 2.74x |
| 9 | SOL/USD | 70.706 | 61.14 | -0.28% | 3.66x |
| 10 | XRP/USD | 69.033 | 0.75365 | -0.16% | 5.04x |
| 11 | ETH/USD | 66.174 | 1623.06 | -0.14% | 8.04x |
| 12 | DOT/USD | 65.325 | 0.5432 | -0.15% | 2.14x |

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

- Persisted scans: 6170; predictions: 59931; observations: 3726460.
- Matured sampled outcomes across 1/6/24/48h: 186490; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1403 (sampled only; not a success-rate estimate).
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

**Writer:** 53172851477 · **Generation:** 6170 · **Legacy run:** 53172851477
**Main quote time:** 2027-01-01T17:32:22.620076+00:00 · **Legacy report time:** 2027-01-01T17:33:12.237199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 73.79 | 106.96 | -0.10% | 2.74x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.7198 | 100.87 | +0.88% | 1.03x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | ADA/USD | 0.129967 | 96.94 | -0.29% | 7.00x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003757 | 92.76 | +0.64% | 2.74x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | NIGHT/USD | 0.04299 | 89.91 | -0.28% | 8.35x | STRONG 75/100 | HIGH 66/100 | Watch |
| 6 | ZEC/USD | 1042.61 | 89.26 | -0.33% | 5.35x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 61.14 | 84.32 | -0.28% | 3.66x | STRONG 72/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.75365 | 83.26 | -0.16% | 5.04x | STRONG 72/100 | HIGH 61/100 | Watch |
| 9 | PUMP/USD | 0.003878 | 83.23 | -2.28% | 2.98x | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing |
| 10 | ETH/USD | 1623.06 | 80.46 | -0.14% | 8.04x | STRONG 70/100 | HIGH 61/100 | Watch |
| 11 | ENA/USD ⭐ | 0.1308 | 79.75 | +0.31% | 1.06x | STRONG 80/100 | HIGH 68/100 | Watch |
| 12 | DOT/USD | 0.5432 | 75.94 | -0.15% | 2.14x | MODERATE 68/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.7116 | 91.71 | +0.88% | 1.03x | 20633 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003757 | 85.76 | +0.64% | 2.74x | 3268 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1308 | 77.32 | +0.31% | 1.06x | 4482 | STRONG 79/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NEAR/USD, PENGU/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
