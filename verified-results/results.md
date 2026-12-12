# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T11:46:50.506995+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48969782058
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 122fa3a76cf75df1ea97a5ae0cb13a30f8760283 (atomic ledger/results publication)
**Ledger generation:** 3896 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 747.51 | 90.540 | 82.775 | +4.26% | +0.31% | 1.62x | 4.1 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 58.02 | 70.296 | 63.058 | +1.27% | +0.22% | 1.61x | 1.7 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AVAX/USD | 5.806 | 68.149 | 54.437 | +2.22% | -0.26% | 5.43x | 3.4 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78101 | 67.895 | 61.194 | +0.89% | +0.10% | 1.62x | 0.1 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5825 | 67.378 | 52.464 | +0.92% | -0.02% | 10.71x | 3.4 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 60.21 | 64.073 | 58.020 | +0.67% | -0.02% | 1.61x | 3.3 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1463.58 | 59.978 | 62.107 | +1.02% | +0.04% | 0.77x | 0.1 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 47680.6 | 59.760 | 66.144 | +1.59% | -0.10% | 0.41x | 0.0 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.78954 | 58.766 | 55.691 | +2.80% | +0.04% | 1.29x | 16.4 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRX/USD | 0.271006 | 50.680 | 48.614 | +1.25% | +0.04% | 1.19x | 1.6 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 3.7974 | 45.337 | 40.513 | +0.69% | -0.20% | 1.58x | 4.2 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.047576 | 42.242 | 43.124 | +0.63% | -0.07% | 0.95x | 0.5 | 2026-12-12T11:46:42.412498+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 82.775 | 747.51 | +0.31% | 1.62x |
| 2 | XBT/USD | 66.144 | 47680.6 | -0.10% | 0.41x |
| 3 | SOL/USD | 63.058 | 58.02 | +0.22% | 1.61x |
| 4 | ETH/USD | 62.107 | 1463.58 | +0.04% | 0.77x |
| 5 | XRP/USD | 61.194 | 0.78101 | +0.10% | 1.62x |
| 6 | HYPE/USD | 58.020 | 60.21 | -0.02% | 1.61x |
| 7 | DGAI/USD | 55.691 | 0.78954 | +0.04% | 1.29x |
| 8 | AVAX/USD | 54.437 | 5.806 | -0.26% | 5.43x |
| 9 | SUI/USD | 52.464 | 0.5825 | -0.02% | 10.71x |
| 10 | TRX/USD | 48.614 | 0.271006 | +0.04% | 1.19x |
| 11 | XDG/USD | 43.124 | 0.047576 | -0.07% | 0.95x |
| 12 | UNI/USD | 40.513 | 3.7974 | -0.20% | 1.58x |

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

- Persisted scans: 3896; predictions: 36989; observations: 2357781.
- Matured sampled outcomes across 1/6/24/48h: 107071; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 809 (sampled only; not a success-rate estimate).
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

**Writer:** 48969782058 · **Generation:** 3896 · **Legacy run:** 48969782058
**Main quote time:** 2026-12-12T11:46:50.506995+00:00 · **Legacy report time:** 2026-12-12T11:47:43.733876+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 747.51 | 90.54 | +0.31% | 1.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.02 | 70.30 | +0.22% | 1.61x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | AVAX/USD | 5.806 | 68.15 | -0.26% | 5.43x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78101 | 67.89 | +0.10% | 1.62x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD | 0.5825 | 67.38 | -0.02% | 10.71x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 60.21 | 64.07 | -0.02% | 1.61x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1463.58 | 59.98 | +0.04% | 0.77x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 47680.6 | 59.76 | -0.10% | 0.41x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | DGAI/USD | 0.78954 | 58.77 | +0.04% | 1.29x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 10 | TRX/USD | 0.271006 | 50.68 | +0.04% | 1.19x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 3.7974 | 45.34 | -0.20% | 1.58x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.047576 | 42.24 | -0.07% | 0.95x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 747.63 | 96.73 | +0.31% | 1.62x | 21608 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.03 | 67.17 | +0.22% | 1.61x | 33556 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.781 | 65.23 | +0.10% | 1.62x | 23956 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, SOL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
