# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T14:23:21.844802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48321457629
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eb57307dbd716a93f67fe875ac896e77d9ba9a4f (atomic ledger/results publication)
**Ledger generation:** 3553 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.0787 | 103.029 | 83.202 | +11.87% | +5.79% | 0.48x | 17.8 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | STRONG 75/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 63.48 | 89.893 | 98.426 | +7.01% | -0.55% | 0.42x | 3.1 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 49440.6 | 85.271 | 86.765 | +4.54% | -0.39% | 1.05x | 0.0 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 61.88 | 82.726 | 79.188 | +3.69% | -0.29% | 1.50x | 3.2 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.42654 | 81.163 | 66.791 | +2.21% | -0.12% | 2.50x | 7.4 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1473.44 | 75.057 | 77.048 | +3.15% | -0.18% | 0.89x | 0.1 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 35.82 | 73.775 | 69.838 | +2.52% | -0.11% | 1.45x | 5.6 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.123829 | 69.656 | 58.710 | +2.11% | -0.25% | 2.22x | 0.7 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.80711 | 65.827 | 71.202 | +2.36% | -0.07% | 0.50x | 0.6 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.3228 | 64.334 | 70.746 | +7.10% | +0.00% | 0.36x | 18.6 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | GBP/USD | 1.30508 | 64.242 | 56.805 | +0.27% | -0.00% | 1.74x | 0.2 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.23447 | 63.101 | 65.861 | +4.25% | +0.40% | 0.52x | 1.7 | 2026-12-09T14:23:13.866059+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.426 | 63.48 | -0.55% | 0.42x |
| 2 | XBT/USD | 86.765 | 49440.6 | -0.39% | 1.05x |
| 3 | TRUST/USD | 83.202 | 0.0787 | +5.79% | 0.48x |
| 4 | SOL/USD | 79.188 | 61.88 | -0.29% | 1.50x |
| 5 | ETH/USD | 77.048 | 1473.44 | -0.18% | 0.89x |
| 6 | XRP/USD | 71.202 | 0.80711 | -0.07% | 0.50x |
| 7 | ANTS/USD | 70.746 | 0.3228 | +0.00% | 0.36x |
| 8 | LTC/USD | 69.838 | 35.82 | -0.11% | 1.45x |
| 9 | LINK/USD | 66.791 | 7.42654 | -0.12% | 2.50x |
| 10 | ONDO/USD | 65.861 | 0.23447 | +0.40% | 0.52x |
| 11 | XLM/USD | 58.710 | 0.123829 | -0.25% | 2.22x |
| 12 | GBP/USD | 56.805 | 1.30508 | -0.00% | 1.74x |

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

- Persisted scans: 3553; predictions: 33364; observations: 2153278.
- Matured sampled outcomes across 1/6/24/48h: 93763; gap abstentions: 36133. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48321457629 · **Generation:** 3553 · **Legacy run:** 48321457629
**Main quote time:** 2026-12-09T14:23:21.844802+00:00 · **Legacy report time:** 2026-12-09T14:23:59.443703+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.0787 | 103.03 | +5.79% | 0.48x | STRONG 75/100 | EXTREME 86/100 | Do nothing |
| 2 | HYPE/USD | 63.48 | 89.89 | -0.55% | 0.42x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 49440.6 | 85.27 | -0.39% | 1.05x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD | 61.88 | 82.73 | -0.29% | 1.50x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.42654 | 81.16 | -0.12% | 2.50x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1473.44 | 75.06 | -0.18% | 0.89x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 35.82 | 73.78 | -0.11% | 1.45x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.123829 | 69.66 | -0.25% | 2.22x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.80711 | 65.83 | -0.07% | 0.50x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | ANTS/USD | 0.3228 | 64.33 | +0.00% | 0.36x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 11 | GBP/USD | 1.30508 | 64.24 | -0.00% | 1.74x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | ONDO/USD | 0.23447 | 63.10 | +0.40% | 0.52x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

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
