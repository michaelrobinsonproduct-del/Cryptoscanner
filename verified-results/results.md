# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T23:02:28.264751+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53212444220
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9621c4e3c5032121305143132641e1e860ea9ce (atomic ledger/results publication)
**Ledger generation:** 6193 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.789 | 93.191 | 90.906 | +5.90% | +0.42% | 1.02x | 10.8 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 2 | QNT/USD | 119.92 | 81.675 | 82.942 | +4.94% | +0.32% | 0.71x | 13.3 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5602 | 80.254 | 69.117 | +2.52% | +0.27% | 1.98x | 7.0 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | DGAI/USD | 0.75356 | 64.137 | 62.532 | +3.31% | +0.41% | 0.96x | 10.6 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 71.05 | 62.930 | 64.295 | +1.53% | +0.28% | 0.72x | 2.8 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1242 | 52.781 | 49.513 | +1.64% | +0.16% | 1.25x | 16.2 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04118 | 48.324 | 42.715 | +1.50% | +0.29% | 1.42x | 7.3 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 8 | MON/USD | 0.00872 | 39.769 | 34.038 | +0.69% | +0.00% | 1.57x | 11.5 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4043 | 25.017 | 30.316 | +0.31% | -0.28% | 0.61x | 13.5 | 2027-01-01T23:02:22.762511+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.906 | 36.789 | +0.42% | 1.02x |
| 2 | QNT/USD | 82.942 | 119.92 | +0.32% | 0.71x |
| 3 | NEAR/USD | 69.117 | 2.5602 | +0.27% | 1.98x |
| 4 | HYPE/USD | 64.295 | 71.05 | +0.28% | 0.72x |
| 5 | DGAI/USD | 62.532 | 0.75356 | +0.41% | 0.96x |
| 6 | ENA/USD | 49.513 | 0.1242 | +0.16% | 1.25x |
| 7 | NIGHT/USD | 42.715 | 0.04118 | +0.29% | 1.42x |
| 8 | MON/USD | 34.038 | 0.00872 | +0.00% | 1.57x |
| 9 | PEARL/USD | 30.316 | 1.4043 | -0.28% | 0.61x |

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

- Persisted scans: 6193; predictions: 60204; observations: 3740397.
- Matured sampled outcomes across 1/6/24/48h: 187514; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53212444220 · **Generation:** 6193 · **Legacy run:** 53212444220
**Main quote time:** 2027-01-01T23:02:28.264751+00:00 · **Legacy report time:** 2027-01-01T23:03:17.859251+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.789 | 93.19 | +0.42% | 1.02x | STRONG 87/100 | HIGH 68/100 | Watch |
| 2 | QNT/USD | 119.92 | 81.67 | +0.32% | 0.71x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5602 | 80.25 | +0.27% | 1.98x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD | 0.75356 | 64.14 | +0.41% | 0.96x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD | 71.05 | 62.93 | +0.28% | 0.72x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1242 | 52.78 | +0.16% | 1.25x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04118 | 48.32 | +0.29% | 1.42x | STRONG 79/100 | HIGH 60/100 | Watch |
| 8 | MON/USD | 0.00872 | 39.77 | +0.00% | 1.57x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 9 | PEARL/USD | 1.4043 | 25.02 | -0.28% | 0.61x | WEAK 13/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.879 | 86.33 | +0.42% | 1.02x | 12753 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5606 | 73.86 | +0.27% | 1.98x | 21716 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.04118 | 56.23 | +0.29% | 1.42x | 5592 | STRONG 83/100 | HIGH 60/100 | Watch |
| 4 | ENA/USD ⭐ | 0.124 | 50.80 | +0.16% | 1.25x | 6385 | MODERATE 55/100 | HIGH 68/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, ENA/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
