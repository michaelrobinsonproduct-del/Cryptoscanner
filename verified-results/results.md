# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T20:47:29.379314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53196481371
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 250fa170c18eb449c497d41aaf271c9b6a7f1274 (atomic ledger/results publication)
**Ledger generation:** 6184 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6516 | 104.903 | 95.987 | +6.18% | -0.06% | 1.92x | 4.5 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 38.155 | 94.496 | 96.851 | +9.84% | -0.69% | 1.11x | 6.3 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1293 | 94.316 | 80.468 | +5.81% | -0.23% | 7.04x | 7.7 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.10434 | 85.809 | 74.473 | +7.45% | +0.38% | 1.95x | 20.2 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 72.55 | 77.870 | 80.017 | +3.67% | -0.18% | 0.87x | 1.4 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76733 | 76.670 | 73.817 | +5.20% | +0.47% | 1.05x | 14.6 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 1022.37 | 76.497 | 61.663 | +1.11% | -0.03% | 2.52x | 2.3 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 60.39 | 76.391 | 61.907 | +1.10% | -0.10% | 2.50x | 1.7 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.126586 | 66.992 | 63.561 | +1.60% | -0.08% | 1.38x | 5.2 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1604.51 | 65.534 | 58.045 | +0.44% | +0.04% | 1.73x | 0.1 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74718 | 61.416 | 62.701 | +1.14% | +0.09% | 0.83x | 0.5 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5568 | 57.283 | 58.601 | +1.40% | -0.05% | 0.90x | 1.8 | 2027-01-01T20:47:20.380631+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.851 | 38.155 | -0.69% | 1.11x |
| 2 | NEAR/USD | 95.987 | 2.6516 | -0.06% | 1.92x |
| 3 | ENA/USD | 80.468 | 0.1293 | -0.23% | 7.04x |
| 4 | HYPE/USD | 80.017 | 72.55 | -0.18% | 0.87x |
| 5 | USELESS/USD | 74.473 | 0.10434 | +0.38% | 1.95x |
| 6 | DGAI/USD | 73.817 | 0.76733 | +0.47% | 1.05x |
| 7 | ADA/USD | 63.561 | 0.126586 | -0.08% | 1.38x |
| 8 | XRP/USD | 62.701 | 0.74718 | +0.09% | 0.83x |
| 9 | SOL/USD | 61.907 | 60.39 | -0.10% | 2.50x |
| 10 | ZEC/USD | 61.663 | 1022.37 | -0.03% | 2.52x |
| 11 | SUI/USD | 58.601 | 0.5568 | -0.05% | 0.90x |
| 12 | ETH/USD | 58.045 | 1604.51 | +0.04% | 1.73x |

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

- Persisted scans: 6184; predictions: 60099; observations: 3734943.
- Matured sampled outcomes across 1/6/24/48h: 187111; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1407 (sampled only; not a success-rate estimate).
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

**Writer:** 53196481371 · **Generation:** 6184 · **Legacy run:** 53196481371
**Main quote time:** 2027-01-01T20:47:29.379314+00:00 · **Legacy report time:** 2027-01-01T20:48:03.483520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6516 | 104.90 | -0.06% | 1.92x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 38.155 | 94.50 | -0.69% | 1.11x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | ENA/USD | 0.1293 | 94.32 | -0.23% | 7.04x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.10434 | 85.81 | +0.38% | 1.95x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | HYPE/USD | 72.55 | 77.87 | -0.18% | 0.87x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.76733 | 76.67 | +0.47% | 1.05x | STRONG 78/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 1022.37 | 76.50 | -0.03% | 2.52x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 60.39 | 76.39 | -0.10% | 2.50x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.126586 | 66.99 | -0.08% | 1.38x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1604.51 | 65.53 | +0.04% | 1.73x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.74718 | 61.42 | +0.09% | 0.83x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5568 | 57.28 | -0.05% | 0.90x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10434 | 80.67 | +0.38% | 1.95x | 4238 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.76718 | 80.45 | +0.47% | 1.05x | 36793 | STRONG 80/100 | HIGH 68/100 | Watch |
| 3 | LIGHTER/USD | 2.52 | 74.77 | +0.16% | 1.26x | 2678 | MODERATE 57/100 | HIGH 66/100 | Watch |
| 4 | ONDO/USD | 0.13919 | 68.57 | +0.13% | 1.13x | 4918 | MODERATE 59/100 | HIGH 67/100 | Watch |

**Same-run overlap:** USELESS/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
