# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T11:55:31.797470+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49105888839
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 77155077654b2e2577dc6655c61783d16c54495a (atomic ledger/results publication)
**Ledger generation:** 4001 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9449 | 81.626 | 66.322 | +4.18% | +0.06% | 17.09x | 5.6 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1474.33 | 77.827 | 63.044 | +1.15% | -0.04% | 2.65x | 0.1 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.86305 | 74.673 | 71.459 | +4.48% | +0.58% | 1.03x | 9.6 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78188 | 73.319 | 58.274 | +0.60% | +0.01% | 5.85x | 1.9 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.66 | 68.619 | 69.189 | +2.31% | +0.00% | 0.94x | 3.3 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZEC/USD | 718.59 | 63.879 | 57.840 | +0.64% | +0.11% | 1.55x | 3.3 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LTC/USD | 40.2 | 62.854 | 60.081 | +0.90% | -0.37% | 1.46x | 2.5 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 57.47 | 59.055 | 58.789 | +0.67% | -0.29% | 1.17x | 1.7 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRX/USD | 0.274818 | 55.102 | 39.781 | +0.76% | +0.06% | 5.02x | 2.9 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 10 | LINK/USD | 7.21603 | 53.655 | 52.164 | +1.25% | -0.00% | 1.15x | 0.9 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XLM/USD | 0.124241 | 46.893 | 49.348 | +1.08% | -0.42% | 0.96x | 1.9 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XMR/USD | 346.16 | 46.094 | 45.785 | +0.48% | -0.36% | 1.21x | 20.3 | 2026-12-13T11:55:25.335539+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 71.459 | 0.86305 | +0.58% | 1.03x |
| 2 | HYPE/USD | 69.189 | 60.66 | +0.00% | 0.94x |
| 3 | UNI/USD | 66.322 | 3.9449 | +0.06% | 17.09x |
| 4 | ETH/USD | 63.044 | 1474.33 | -0.04% | 2.65x |
| 5 | LTC/USD | 60.081 | 40.2 | -0.37% | 1.46x |
| 6 | SOL/USD | 58.789 | 57.47 | -0.29% | 1.17x |
| 7 | XRP/USD | 58.274 | 0.78188 | +0.01% | 5.85x |
| 8 | ZEC/USD | 57.840 | 718.59 | +0.11% | 1.55x |
| 9 | LINK/USD | 52.164 | 7.21603 | -0.00% | 1.15x |
| 10 | XLM/USD | 49.348 | 0.124241 | -0.42% | 0.96x |
| 11 | XMR/USD | 45.785 | 346.16 | -0.36% | 1.21x |
| 12 | TRX/USD | 39.781 | 0.274818 | +0.06% | 5.02x |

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

- Persisted scans: 4001; predictions: 38240; observations: 2420958.
- Matured sampled outcomes across 1/6/24/48h: 112111; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 943 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49105888839 · **Generation:** 4001 · **Legacy run:** 49105888839
**Main quote time:** 2026-12-13T11:55:31.797470+00:00 · **Legacy report time:** 2026-12-13T11:56:17.877624+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9449 | 81.63 | +0.06% | 17.09x | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1474.33 | 77.83 | -0.04% | 2.65x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.86305 | 74.67 | +0.58% | 1.03x | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.78188 | 73.32 | +0.01% | 5.85x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 60.66 | 68.62 | +0.00% | 0.94x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | ZEC/USD | 718.59 | 63.88 | +0.11% | 1.55x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD | 40.2 | 62.85 | -0.37% | 1.46x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 57.47 | 59.05 | -0.29% | 1.17x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | TRX/USD | 0.274818 | 55.10 | +0.06% | 5.02x | STRONG 73/100 | HIGH 60/100 | Watch |
| 10 | LINK/USD | 7.21603 | 53.66 | -0.00% | 1.15x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | XLM/USD | 0.124241 | 46.89 | -0.42% | 0.96x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | XMR/USD | 346.16 | 46.09 | -0.36% | 1.21x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9424 | 91.46 | +0.06% | 17.09x | 7564 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.86278 | 80.80 | +0.58% | 1.03x | 37371 | STRONG 80/100 | HIGH 68/100 | Watch |

**Same-run overlap:** UNI/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
