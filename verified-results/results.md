# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T11:25:59.958033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49103102621
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be42ce39f74788511aad03e4e53e40ee0b93694c (atomic ledger/results publication)
**Ledger generation:** 3999 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.86772 | 81.657 | 76.830 | +5.05% | +1.30% | 0.83x | 7.0 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.81 | 72.999 | 71.248 | +2.56% | +0.13% | 1.11x | 3.3 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1478.11 | 64.356 | 64.860 | +1.41% | +0.30% | 0.80x | 0.1 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5007 | 62.987 | 60.784 | +1.11% | -0.41% | 1.42x | 4.0 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.67 | 58.803 | 61.245 | +1.02% | +0.23% | 0.64x | 1.7 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 40.35 | 58.052 | 61.482 | +1.28% | -0.27% | 0.79x | 5.0 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5569 | 57.544 | 55.457 | +3.49% | +0.22% | 1.10x | 1.8 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9471 | 56.384 | 67.289 | +4.24% | -0.41% | 0.12x | 4.3 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.78257 | 55.937 | 58.768 | +0.69% | +0.12% | 0.65x | 2.2 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 47768.8 | 54.204 | 57.432 | +0.35% | +0.16% | 0.60x | 0.0 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.23805 | 50.123 | 53.829 | +1.56% | -0.13% | 0.69x | 2.3 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.124913 | 49.201 | 52.583 | +1.63% | -0.08% | 0.70x | 2.8 | 2026-12-13T11:25:53.588717+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 76.830 | 0.86772 | +1.30% | 0.83x |
| 2 | HYPE/USD | 71.248 | 60.81 | +0.13% | 1.11x |
| 3 | UNI/USD | 67.289 | 3.9471 | -0.41% | 0.12x |
| 4 | ETH/USD | 64.860 | 1478.11 | +0.30% | 0.80x |
| 5 | LTC/USD | 61.482 | 40.35 | -0.27% | 0.79x |
| 6 | SOL/USD | 61.245 | 57.67 | +0.23% | 0.64x |
| 7 | NEAR/USD | 60.784 | 2.5007 | -0.41% | 1.42x |
| 8 | XRP/USD | 58.768 | 0.78257 | +0.12% | 0.65x |
| 9 | XBT/USD | 57.432 | 47768.8 | +0.16% | 0.60x |
| 10 | DOT/USD | 55.457 | 0.5569 | +0.22% | 1.10x |
| 11 | LINK/USD | 53.829 | 7.23805 | -0.13% | 0.69x |
| 12 | XLM/USD | 52.583 | 0.124913 | -0.08% | 0.70x |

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

- Persisted scans: 3999; predictions: 38216; observations: 2419754.
- Matured sampled outcomes across 1/6/24/48h: 112015; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 940 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49103102621 · **Generation:** 3999 · **Legacy run:** 49103102621
**Main quote time:** 2026-12-13T11:25:59.958033+00:00 · **Legacy report time:** 2026-12-13T11:26:54.051700+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.86772 | 81.66 | +1.30% | 0.83x | STRONG 71/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.81 | 73.00 | +0.13% | 1.11x | STRONG 71/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1478.11 | 64.36 | +0.30% | 0.80x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.5007 | 62.99 | -0.41% | 1.42x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.67 | 58.80 | +0.23% | 0.64x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 40.35 | 58.05 | -0.27% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | DOT/USD ⭐ | 0.5569 | 57.54 | +0.22% | 1.10x | STRONG 74/100 | HIGH 67/100 | Watch |
| 8 | UNI/USD | 3.9471 | 56.38 | -0.41% | 0.12x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.78257 | 55.94 | +0.12% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 47768.8 | 54.20 | +0.16% | 0.60x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.23805 | 50.12 | -0.13% | 0.69x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.124913 | 49.20 | -0.08% | 0.70x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TNSR/USD | 0.01701 | 82.51 | +2.63% | 1.90x | 7456 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.79 | 79.87 | +0.13% | 1.11x | 7389 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5569 | 73.92 | +0.22% | 1.10x | 8444 | STRONG 82/100 | HIGH 67/100 | Watch |

**Same-run overlap:** HYPE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
