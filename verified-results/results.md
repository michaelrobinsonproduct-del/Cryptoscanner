# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T18:35:18.272533+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53180165705
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ee0aeaf336ba47b1cf2470eeff6224e737ef69a9 (atomic ledger/results publication)
**Ledger generation:** 6175 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.66 | 111.781 | 97.025 | +11.29% | +0.78% | 2.08x | 6.0 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6873 | 97.557 | 96.834 | +7.61% | +0.14% | 1.00x | 6.3 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1299 | 97.211 | 81.440 | +6.30% | +0.15% | 11.59x | 7.7 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.77341 | 82.801 | 81.291 | +6.03% | +0.03% | 1.14x | 11.8 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 73.16 | 81.656 | 86.126 | +4.54% | +0.41% | 0.35x | 1.4 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.10827 | 81.565 | 78.557 | +11.49% | +0.25% | 1.18x | 12.0 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003826 | 79.636 | 70.939 | +4.19% | +0.47% | 1.63x | 7.9 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ZEC/USD | 1038.8 | 77.131 | 73.393 | +2.74% | +0.34% | 1.20x | 1.5 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DRIFT/USD | 0.006489 | 73.625 | 74.745 | +8.49% | +0.14% | 0.82x | 3.1 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128253 | 70.866 | 73.506 | +2.93% | +0.17% | 0.65x | 4.1 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 120.39 | 69.343 | 70.675 | +5.36% | +0.58% | 0.57x | 10.0 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1614.13 | 68.424 | 62.261 | +1.04% | +0.15% | 1.54x | 0.1 | 2027-01-01T18:35:11.906035+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.025 | 38.66 | +0.78% | 2.08x |
| 2 | NEAR/USD | 96.834 | 2.6873 | +0.14% | 1.00x |
| 3 | HYPE/USD | 86.126 | 73.16 | +0.41% | 0.35x |
| 4 | ENA/USD | 81.440 | 0.1299 | +0.15% | 11.59x |
| 5 | DGAI/USD | 81.291 | 0.77341 | +0.03% | 1.14x |
| 6 | USELESS/USD | 78.557 | 0.10827 | +0.25% | 1.18x |
| 7 | DRIFT/USD | 74.745 | 0.006489 | +0.14% | 0.82x |
| 8 | ADA/USD | 73.506 | 0.128253 | +0.17% | 0.65x |
| 9 | ZEC/USD | 73.393 | 1038.8 | +0.34% | 1.20x |
| 10 | PUMP/USD | 70.939 | 0.003826 | +0.47% | 1.63x |
| 11 | QNT/USD | 70.675 | 120.39 | +0.58% | 0.57x |
| 12 | ETH/USD | 62.261 | 1614.13 | +0.15% | 1.54x |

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

- Persisted scans: 6175; predictions: 59991; observations: 3729490.
- Matured sampled outcomes across 1/6/24/48h: 186681; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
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

**Writer:** 53180165705 · **Generation:** 6175 · **Legacy run:** 53180165705
**Main quote time:** 2027-01-01T18:35:18.272533+00:00 · **Legacy report time:** 2027-01-01T18:35:59.822882+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.66 | 111.78 | +0.78% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6873 | 97.56 | +0.14% | 1.00x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1299 | 97.21 | +0.15% | 11.59x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.77341 | 82.80 | +0.03% | 1.14x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD | 73.16 | 81.66 | +0.41% | 0.35x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | USELESS/USD ⭐ | 0.10827 | 81.56 | +0.25% | 1.18x | STRONG 81/100 | HIGH 68/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.003826 | 79.64 | +0.47% | 1.63x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | ZEC/USD ⭐ | 1038.8 | 77.13 | +0.34% | 1.20x | STRONG 84/100 | HIGH 62/100 | Watch |
| 9 | DRIFT/USD | 0.006489 | 73.62 | +0.14% | 0.82x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 10 | ADA/USD | 0.128253 | 70.87 | +0.17% | 0.65x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 120.39 | 69.34 | +0.58% | 0.57x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1614.13 | 68.42 | +0.15% | 1.54x | MODERATE 69/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.736 | 91.68 | +0.78% | 2.08x | 11066 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6921 | 88.54 | +0.14% | 1.00x | 20173 | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1303 | 85.19 | +0.15% | 11.59x | 4663 | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.00383 | 83.27 | +0.47% | 1.63x | 5916 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 1039.29 | 79.57 | +0.34% | 1.20x | 33131 | STRONG 85/100 | HIGH 62/100 | Watch |
| 6 | USELESS/USD ⭐ | 0.10873 | 77.22 | +0.25% | 1.18x | 4126 | STRONG 79/100 | HIGH 68/100 | Watch |
| 7 | TURBO/USD | 0.0005903 | 75.26 | +0.73% | 1.32x | 3177 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, ENA/USD, USELESS/USD, PUMP/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
