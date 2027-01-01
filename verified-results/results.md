# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T10:01:27.883586+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53122103239
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 751d7f3b42d65894407b3cebd604a7e265b10834 (atomic ledger/results publication)
**Ledger generation:** 6139 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6297 | 108.416 | 89.831 | +5.30% | +0.72% | 4.23x | 4.6 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04336 | 84.371 | 92.410 | +6.88% | +0.32% | 0.03x | 2.3 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 71.04 | 76.635 | 64.196 | +1.51% | +0.25% | 2.12x | 2.8 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1610.08 | 76.220 | 60.486 | +0.79% | +0.15% | 3.00x | 0.1 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 35.523 | 75.541 | 67.914 | +2.26% | +0.25% | 1.64x | 3.4 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 60.61 | 72.950 | 63.663 | +1.47% | +0.36% | 1.75x | 3.3 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5553 | 72.567 | 62.004 | +1.13% | -0.02% | 2.07x | 1.8 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 154.7648 | 61.707 | 62.461 | +1.49% | +0.19% | 0.83x | 5.9 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0464375 | 61.286 | 51.865 | +0.80% | -0.05% | 1.97x | 1.0 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74693 | 59.378 | 62.130 | +1.10% | +0.02% | 0.71x | 1.2 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 1026.98 | 57.540 | 64.811 | +1.57% | +0.15% | 0.20x | 2.3 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.50456 | 55.418 | 62.233 | +1.40% | +0.14% | 0.25x | 5.2 | 2027-01-01T10:01:22.294172+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.410 | 0.04336 | +0.32% | 0.03x |
| 2 | NEAR/USD | 89.831 | 2.6297 | +0.72% | 4.23x |
| 3 | VVV/USD | 67.914 | 35.523 | +0.25% | 1.64x |
| 4 | ZEC/USD | 64.811 | 1026.98 | +0.15% | 0.20x |
| 5 | HYPE/USD | 64.196 | 71.04 | +0.25% | 2.12x |
| 6 | SOL/USD | 63.663 | 60.61 | +0.36% | 1.75x |
| 7 | TAO/USD | 62.461 | 154.7648 | +0.19% | 0.83x |
| 8 | LINK/USD | 62.233 | 7.50456 | +0.14% | 0.25x |
| 9 | XRP/USD | 62.130 | 0.74693 | +0.02% | 0.71x |
| 10 | SUI/USD | 62.004 | 0.5553 | -0.02% | 2.07x |
| 11 | ETH/USD | 60.486 | 1610.08 | +0.15% | 3.00x |
| 12 | XDG/USD | 51.865 | 0.0464375 | -0.05% | 1.97x |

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

- Persisted scans: 6139; predictions: 59559; observations: 3707676.
- Matured sampled outcomes across 1/6/24/48h: 184848; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1399 (sampled only; not a success-rate estimate).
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

**Writer:** 53122103239 · **Generation:** 6139 · **Legacy run:** 53122103239
**Main quote time:** 2027-01-01T10:01:27.883586+00:00 · **Legacy report time:** 2027-01-01T10:02:03.566585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6297 | 108.42 | +0.72% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04336 | 84.37 | +0.32% | 0.03x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD ⭐ | 71.04 | 76.63 | +0.25% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1610.08 | 76.22 | +0.15% | 3.00x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 35.523 | 75.54 | +0.25% | 1.64x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 60.61 | 72.95 | +0.36% | 1.75x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5553 | 72.57 | -0.02% | 2.07x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 154.7648 | 61.71 | +0.19% | 0.83x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0464375 | 61.29 | -0.05% | 1.97x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.74693 | 59.38 | +0.02% | 0.71x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 1026.98 | 57.54 | +0.15% | 0.20x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.50456 | 55.42 | +0.14% | 0.25x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6297 | 100.00 | +0.72% | 4.23x | 21372 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 35.523 | 76.05 | +0.25% | 1.64x | 9351 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 71.07 | 73.11 | +0.25% | 2.12x | 14132 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, HYPE/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
