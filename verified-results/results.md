# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T10:16:35.775335+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53123674961
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb4b0c0e617b92dc4f9bae1ce634aeacd8a2b182 (atomic ledger/results publication)
**Ledger generation:** 6140 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6233 | 98.978 | 88.602 | +5.05% | -0.01% | 2.04x | 3.4 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04339 | 87.871 | 89.211 | +6.95% | -0.02% | 0.88x | 6.9 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ADA/USD | 0.126672 | 81.427 | 63.810 | +1.66% | +0.56% | 2.48x | 5.7 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 60.65 | 79.637 | 64.958 | +1.54% | +0.05% | 2.44x | 1.6 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.556 | 77.721 | 62.000 | +1.26% | +0.14% | 2.97x | 3.6 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.7624 | 74.703 | 71.789 | +4.52% | +0.69% | 0.94x | 9.4 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XLM/USD | 0.10701 | 66.942 | 58.704 | +0.74% | +0.12% | 1.76x | 3.0 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74776 | 66.806 | 63.251 | +1.22% | +0.15% | 1.28x | 0.5 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1612.53 | 64.667 | 61.559 | +0.94% | +0.24% | 1.19x | 0.1 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DRIFT/USD | 0.006665 | 63.173 | 65.876 | +11.44% | -1.21% | 1.33x | 21.0 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | WEAK 42/100 | EXTREME 89/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0465121 | 60.369 | 53.246 | +0.97% | +0.19% | 1.62x | 0.3 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZEC/USD | 1026.6 | 59.144 | 64.889 | +1.53% | +0.13% | 0.36x | 1.7 | 2027-01-01T10:16:29.528799+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.211 | 0.04339 | -0.02% | 0.88x |
| 2 | NEAR/USD | 88.602 | 2.6233 | -0.01% | 2.04x |
| 3 | DGAI/USD | 71.789 | 0.7624 | +0.69% | 0.94x |
| 4 | DRIFT/USD | 65.876 | 0.006665 | -1.21% | 1.33x |
| 5 | SOL/USD | 64.958 | 60.65 | +0.05% | 2.44x |
| 6 | ZEC/USD | 64.889 | 1026.6 | +0.13% | 0.36x |
| 7 | ADA/USD | 63.810 | 0.126672 | +0.56% | 2.48x |
| 8 | XRP/USD | 63.251 | 0.74776 | +0.15% | 1.28x |
| 9 | SUI/USD | 62.000 | 0.556 | +0.14% | 2.97x |
| 10 | ETH/USD | 61.559 | 1612.53 | +0.24% | 1.19x |
| 11 | XLM/USD | 58.704 | 0.10701 | +0.12% | 1.76x |
| 12 | XDG/USD | 53.246 | 0.0465121 | +0.19% | 1.62x |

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

- Persisted scans: 6140; predictions: 59571; observations: 3708282.
- Matured sampled outcomes across 1/6/24/48h: 184920; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53123674961 · **Generation:** 6140 · **Legacy run:** 53123674961
**Main quote time:** 2027-01-01T10:16:35.775335+00:00 · **Legacy report time:** 2027-01-01T10:17:16.692997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6233 | 98.98 | -0.01% | 2.04x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.04339 | 87.87 | -0.02% | 0.88x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | ADA/USD | 0.126672 | 81.43 | +0.56% | 2.48x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 60.65 | 79.64 | +0.05% | 2.44x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD | 0.556 | 77.72 | +0.14% | 2.97x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.7624 | 74.70 | +0.69% | 0.94x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD | 0.10701 | 66.94 | +0.12% | 1.76x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.74776 | 66.81 | +0.15% | 1.28x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1612.53 | 64.67 | +0.24% | 1.19x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | DRIFT/USD | 0.006665 | 63.17 | -1.21% | 1.33x | WEAK 42/100 | EXTREME 89/100 | Do nothing |
| 11 | XDG/USD | 0.0465121 | 60.37 | +0.19% | 1.62x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 12 | ZEC/USD | 1026.6 | 59.14 | +0.13% | 0.36x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.139 | 74.59 | +0.51% | 2.16x | 8920 | STRONG 87/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
