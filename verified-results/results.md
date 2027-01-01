# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T06:46:01.249736+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53101851902
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a37112160ef23b89688c66e86e238b459758d134 (atomic ledger/results publication)
**Ledger generation:** 6126 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ACU/USD | 0.12 | 102.493 | 72.471 | +8.70% | +3.00% | 101.35x | 8.3 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.609 | 97.077 | 83.055 | +4.47% | +1.39% | 1.71x | 6.5 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04299 | 85.096 | 90.150 | +5.96% | +0.19% | 0.40x | 2.3 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LINK/USD | 7.43806 | 74.470 | 57.769 | +0.50% | +0.34% | 30.50x | 1.5 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 1019.84 | 74.217 | 58.976 | +0.86% | +0.05% | 2.54x | 4.1 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.74251 | 73.666 | 58.207 | +0.51% | +0.09% | 4.57x | 0.7 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00919 | 72.989 | 70.231 | +6.12% | +0.55% | 1.00x | 21.8 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5506 | 70.552 | 56.006 | +0.27% | -0.09% | 7.05x | 1.8 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | STRK/USD | 0.07969 | 67.652 | 70.621 | +3.31% | +0.68% | 0.36x | 15.0 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2538 | 62.907 | 60.150 | +4.66% | +1.07% | 0.74x | 7.9 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | SOL/USD | 60.08 | 62.420 | 58.269 | +0.59% | +0.12% | 1.36x | 1.7 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 12 | VVV/USD | 35.39 | 60.456 | 64.651 | +1.88% | -0.12% | 0.64x | 5.9 | 2027-01-01T06:45:53.573291+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.150 | 0.04299 | +0.19% | 0.40x |
| 2 | NEAR/USD | 83.055 | 2.609 | +1.39% | 1.71x |
| 3 | ACU/USD | 72.471 | 0.12 | +3.00% | 101.35x |
| 4 | STRK/USD | 70.621 | 0.07969 | +0.68% | 0.36x |
| 5 | MON/USD | 70.231 | 0.00919 | +0.55% | 1.00x |
| 6 | VVV/USD | 64.651 | 35.39 | -0.12% | 0.64x |
| 7 | TIA/USD | 60.150 | 0.2538 | +1.07% | 0.74x |
| 8 | ZEC/USD | 58.976 | 1019.84 | +0.05% | 2.54x |
| 9 | SOL/USD | 58.269 | 60.08 | +0.12% | 1.36x |
| 10 | XRP/USD | 58.207 | 0.74251 | +0.09% | 4.57x |
| 11 | LINK/USD | 57.769 | 7.43806 | +0.34% | 30.50x |
| 12 | SUI/USD | 56.006 | 0.5506 | -0.09% | 7.05x |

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

- Persisted scans: 6126; predictions: 59403; observations: 3699799.
- Matured sampled outcomes across 1/6/24/48h: 184199; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1385 (sampled only; not a success-rate estimate).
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

**Writer:** 53101851902 · **Generation:** 6126 · **Legacy run:** 53101851902
**Main quote time:** 2027-01-01T06:46:01.249736+00:00 · **Legacy report time:** 2027-01-01T06:46:34.368660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.12 | 102.49 | +3.00% | 101.35x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.609 | 97.08 | +1.39% | 1.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04299 | 85.10 | +0.19% | 0.40x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | LINK/USD | 7.43806 | 74.47 | +0.34% | 30.50x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD | 1019.84 | 74.22 | +0.05% | 2.54x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.74251 | 73.67 | +0.09% | 4.57x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | MON/USD ⭐ | 0.00919 | 72.99 | +0.55% | 1.00x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 8 | SUI/USD | 0.5506 | 70.55 | -0.09% | 7.05x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | STRK/USD | 0.07969 | 67.65 | +0.68% | 0.36x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 10 | TIA/USD | 0.2538 | 62.91 | +1.07% | 0.74x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 11 | SOL/USD | 60.08 | 62.42 | +0.12% | 1.36x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 12 | VVV/USD | 35.39 | 60.46 | -0.12% | 0.64x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6134 | 99.34 | +1.39% | 1.71x | 20601 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ACU/USD ⭐ | 0.1188 | 86.98 | +3.00% | 101.35x | 5119 | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 3 | MON/USD ⭐ | 0.00919 | 76.62 | +0.55% | 1.00x | 5221 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 4 | XRP/USD ⭐ | 0.74263 | 65.74 | +0.09% | 4.57x | 25031 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ACU/USD, NEAR/USD, XRP/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
