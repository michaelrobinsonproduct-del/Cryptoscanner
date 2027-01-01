# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T00:26:41.887725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53061246771
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da7e51602e509dc5be7c3730b7101b244859a295 (atomic ledger/results publication)
**Ledger generation:** 6100 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5533 | 75.718 | 59.451 | +0.76% | +0.25% | 3.05x | 1.8 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5037 | 68.928 | 53.803 | +0.26% | +0.08% | 2.47x | 6.0 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07807 | 66.421 | 55.100 | +1.21% | +0.28% | 1.99x | 16.7 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74104 | 55.394 | 57.083 | +0.31% | +0.14% | 0.76x | 0.1 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 34.832 | 51.200 | 52.298 | +0.27% | +0.01% | 0.89x | 9.2 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XMR/USD | 397.13 | 50.514 | 49.211 | +0.38% | +0.08% | 1.09x | 1.8 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 59.97 | 48.422 | 56.979 | +0.40% | +0.08% | 0.10x | 1.7 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.8053 | 41.487 | 46.894 | +0.30% | +0.13% | 0.39x | 4.6 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.13633 | 41.293 | 41.628 | +1.48% | +1.51% | 0.21x | 13.2 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2267 | 34.346 | 36.496 | +0.49% | +0.31% | 0.63x | 8.8 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.531 | 34.294 | 40.744 | +0.47% | +0.14% | 0.28x | 5.4 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2437 | 21.929 | 30.704 | +0.49% | +0.08% | 0.08x | 8.2 | 2027-01-01T00:26:35.239395+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 59.451 | 0.5533 | +0.25% | 3.05x |
| 2 | XRP/USD | 57.083 | 0.74104 | +0.14% | 0.76x |
| 3 | SOL/USD | 56.979 | 59.97 | +0.08% | 0.10x |
| 4 | STRK/USD | 55.100 | 0.07807 | +0.28% | 1.99x |
| 5 | NEAR/USD | 53.803 | 2.5037 | +0.08% | 2.47x |
| 6 | VVV/USD | 52.298 | 34.832 | +0.01% | 0.89x |
| 7 | XMR/USD | 49.211 | 397.13 | +0.08% | 1.09x |
| 8 | UNI/USD | 46.894 | 4.8053 | +0.13% | 0.39x |
| 9 | ONDO/USD | 41.628 | 0.13633 | +1.51% | 0.21x |
| 10 | AVAX/USD | 40.744 | 5.531 | +0.14% | 0.28x |
| 11 | WLD/USD | 36.496 | 0.2267 | +0.31% | 0.63x |
| 12 | TIA/USD | 30.704 | 0.2437 | +0.08% | 0.08x |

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

- Persisted scans: 6100; predictions: 59145; observations: 3684049.
- Matured sampled outcomes across 1/6/24/48h: 182966; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1340 (sampled only; not a success-rate estimate).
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

**Writer:** 53061246771 · **Generation:** 6100 · **Legacy run:** 53061246771
**Main quote time:** 2027-01-01T00:26:41.887725+00:00 · **Legacy report time:** 2027-01-01T00:27:26.366883+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5533 | 75.72 | +0.25% | 3.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5037 | 68.93 | +0.08% | 2.47x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.07807 | 66.42 | +0.28% | 1.99x | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 4 | XRP/USD | 0.74104 | 55.39 | +0.14% | 0.76x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 34.832 | 51.20 | +0.01% | 0.89x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 6 | XMR/USD ⭐ | 397.13 | 50.51 | +0.08% | 1.09x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 59.97 | 48.42 | +0.08% | 0.10x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.8053 | 41.49 | +0.13% | 0.39x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 9 | ONDO/USD | 0.13633 | 41.29 | +1.51% | 0.21x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | WLD/USD | 0.2267 | 34.35 | +0.31% | 0.63x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.531 | 34.29 | +0.14% | 0.28x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 12 | TIA/USD | 0.2437 | 21.93 | +0.08% | 0.08x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5528 | 61.61 | +0.25% | 3.05x | 7882 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07802 | 55.50 | +0.28% | 1.99x | 16821 | STRONG 78/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.507 | 50.00 | +0.08% | 2.47x | 22479 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 397.13 | 46.09 | +0.08% | 1.09x | 6445 | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | PEPE/USD | 3.722e-06 | 43.19 | +0.08% | 1.43x | 5138 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, NEAR/USD, STRK/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
