# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T19:47:24.436229+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47693291873
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 444166210c8dd098ced3110322ed45eb339f8988 (atomic ledger/results publication)
**Ledger generation:** 3288 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 61.65 | 113.784 | 99.189 | +9.02% | -0.08% | 2.81x | 1.6 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 5.395 | 107.712 | 97.223 | +10.58% | +0.02% | 2.04x | 5.6 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 46382.2 | 100.519 | 98.965 | +7.80% | +0.41% | 0.95x | 2.1 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0493466 | 100.082 | 99.919 | +10.91% | +0.35% | 0.84x | 0.2 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 156.168 | 98.121 | 97.257 | +8.35% | +0.52% | 0.83x | 5.5 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.37 | 98.088 | 95.981 | +6.20% | -0.40% | 1.41x | 4.8 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1444.14 | 97.927 | 99.965 | +8.75% | +0.26% | 0.67x | 0.1 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | QNT/USD | 119.39 | 92.687 | 91.022 | +6.83% | +1.06% | 0.64x | 10.0 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9824 | 92.423 | 92.609 | +5.88% | +0.03% | 0.96x | 7.0 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128981 | 91.664 | 90.911 | +5.67% | +0.42% | 0.86x | 7.6 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 34.02 | 90.330 | 92.180 | +5.52% | +0.27% | 0.68x | 2.9 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04513 | 89.767 | 77.953 | +4.61% | +0.18% | 2.09x | 2.2 | 2026-12-06T19:47:16.811223+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.965 | 1444.14 | +0.26% | 0.67x |
| 2 | XDG/USD | 99.919 | 0.0493466 | +0.35% | 0.84x |
| 3 | SOL/USD | 99.189 | 61.65 | -0.08% | 2.81x |
| 4 | XBT/USD | 98.965 | 46382.2 | +0.41% | 0.95x |
| 5 | TAO/USD | 97.257 | 156.168 | +0.52% | 0.83x |
| 6 | INJ/USD | 97.223 | 5.395 | +0.02% | 2.04x |
| 7 | HYPE/USD | 95.981 | 62.37 | -0.40% | 1.41x |
| 8 | NEAR/USD | 92.609 | 2.9824 | +0.03% | 0.96x |
| 9 | LTC/USD | 92.180 | 34.02 | +0.27% | 0.68x |
| 10 | QNT/USD | 91.022 | 119.39 | +1.06% | 0.64x |
| 11 | ADA/USD | 90.911 | 0.128981 | +0.42% | 0.86x |
| 12 | NIGHT/USD | 77.953 | 0.04513 | +0.18% | 2.09x |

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

- Persisted scans: 3288; predictions: 30417; observations: 1994171.
- Matured sampled outcomes across 1/6/24/48h: 85571; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 581 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47693291873 · **Generation:** 3288 · **Legacy run:** 47693291873
**Main quote time:** 2026-12-06T19:47:24.436229+00:00 · **Legacy report time:** 2026-12-06T19:48:02.689865+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 61.65 | 113.78 | -0.08% | 2.81x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD | 5.395 | 107.71 | +0.02% | 2.04x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 46382.2 | 100.52 | +0.41% | 0.95x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0493466 | 100.08 | +0.35% | 0.84x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD | 156.168 | 98.12 | +0.52% | 0.83x | STRONG 79/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 62.37 | 98.09 | -0.40% | 1.41x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1444.14 | 97.93 | +0.26% | 0.67x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 8 | QNT/USD | 119.39 | 92.69 | +1.06% | 0.64x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.9824 | 92.42 | +0.03% | 0.96x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.128981 | 91.66 | +0.42% | 0.86x | STRONG 76/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 34.02 | 90.33 | +0.27% | 0.68x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.04513 | 89.77 | +0.18% | 2.09x | STRONG 90/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
