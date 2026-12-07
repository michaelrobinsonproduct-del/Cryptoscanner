# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T17:44:18.711998+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47881416800
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9ffea131779fbb3e8bd50b6a5e1e4a7a42ca6c27 (atomic ledger/results publication)
**Ledger generation:** 3419 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02568 | 83.361 | 76.174 | +9.65% | +0.04% | 1.70x | 7.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.614e-06 | 75.981 | 74.354 | +2.99% | -0.08% | 1.20x | 2.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 313 | 75.389 | 81.359 | +4.95% | -0.49% | 0.65x | 16.6 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.7636 | 70.681 | 70.552 | +8.38% | +0.77% | 0.63x | 24.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XBT/USD | 47438.5 | 68.276 | 70.876 | +2.27% | -0.16% | 0.82x | 0.0 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | VVV/USD | 24.401 | 67.686 | 74.240 | +3.98% | +0.33% | 0.18x | 7.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | BCH/USD | 184.63 | 66.901 | 55.680 | +2.35% | -0.76% | 12.65x | 4.9 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78984 | 66.347 | 73.720 | +2.68% | -0.19% | 0.36x | 0.1 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1455.43 | 64.272 | 67.065 | +1.73% | -0.09% | 0.76x | 0.1 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4793 | 63.800 | 73.642 | +6.50% | -0.18% | 0.11x | 10.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.122816 | 60.815 | 68.309 | +2.64% | +0.10% | 0.20x | 2.6 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.265568 | 59.079 | 58.780 | +0.67% | +0.04% | 1.01x | 1.8 | 2026-12-07T17:44:11.827878+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 81.359 | 313 | -0.49% | 0.65x |
| 2 | XPL/USD | 76.174 | 0.02568 | +0.04% | 1.70x |
| 3 | PEPE/USD | 74.354 | 3.614e-06 | -0.08% | 1.20x |
| 4 | VVV/USD | 74.240 | 24.401 | +0.33% | 0.18x |
| 5 | XRP/USD | 73.720 | 0.78984 | -0.19% | 0.36x |
| 6 | PEARL/USD | 73.642 | 1.4793 | -0.18% | 0.11x |
| 7 | XBT/USD | 70.876 | 47438.5 | -0.16% | 0.82x |
| 8 | PIEVERSE/USD | 70.552 | 3.7636 | +0.77% | 0.63x |
| 9 | XLM/USD | 68.309 | 0.122816 | +0.10% | 0.20x |
| 10 | ETH/USD | 67.065 | 1455.43 | -0.09% | 0.76x |
| 11 | TRX/USD | 58.780 | 0.265568 | +0.04% | 1.01x |
| 12 | BCH/USD | 55.680 | 184.63 | -0.76% | 12.65x |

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

- Persisted scans: 3419; predictions: 31952; observations: 2073646.
- Matured sampled outcomes across 1/6/24/48h: 91147; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 626 (sampled only; not a success-rate estimate).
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

**Writer:** 47881416800 · **Generation:** 3419 · **Legacy run:** 47881416800
**Main quote time:** 2026-12-07T17:44:18.711998+00:00 · **Legacy report time:** 2026-12-07T17:44:54.071085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD | 0.02568 | 83.36 | +0.04% | 1.70x | STRONG 77/100 | HIGH 60/100 | Watch |
| 2 | PEPE/USD | 3.614e-06 | 75.98 | -0.08% | 1.20x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 313 | 75.39 | -0.49% | 0.65x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 4 | PIEVERSE/USD | 3.7636 | 70.68 | +0.77% | 0.63x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 5 | XBT/USD | 47438.5 | 68.28 | -0.16% | 0.82x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | VVV/USD | 24.401 | 67.69 | +0.33% | 0.18x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | BCH/USD | 184.63 | 66.90 | -0.76% | 12.65x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.78984 | 66.35 | -0.19% | 0.36x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1455.43 | 64.27 | -0.09% | 0.76x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | PEARL/USD | 1.4793 | 63.80 | -0.18% | 0.11x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 11 | XLM/USD | 0.122816 | 60.81 | +0.10% | 0.20x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.265568 | 59.08 | +0.04% | 1.01x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MORPHO/USD | 1.28287 | 77.99 | +0.74% | 2.17x | 3646 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
