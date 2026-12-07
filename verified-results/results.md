# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T07:53:18.192036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47774994810
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a8fc3c1074ac4ea55e79ebb5aeff054b23a1c1f7 (atomic ledger/results publication)
**Ledger generation:** 3361 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.681e-06 | 94.306 | 86.594 | +4.90% | +0.11% | 1.72x | 5.4 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79114 | 87.199 | 74.903 | +2.85% | -0.54% | 3.08x | 0.1 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1488.94 | 79.020 | 83.462 | +4.07% | -0.38% | 0.75x | 0.1 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.08492 | 78.765 | 61.216 | +6.02% | +0.51% | 12.25x | 36.6 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 24.898 | 78.031 | 85.177 | +6.10% | -0.25% | 0.41x | 11.2 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | LTC/USD | 35.12 | 77.600 | 62.458 | +1.27% | +0.03% | 3.55x | 2.8 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XMR/USD | 309.74 | 77.194 | 81.855 | +3.86% | -0.27% | 0.67x | 0.3 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 47863.3 | 74.524 | 77.286 | +3.19% | -0.54% | 1.00x | 0.0 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TAO/USD | 158.1265 | 68.183 | 66.296 | +1.91% | -0.23% | 1.30x | 4.1 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0501054 | 63.925 | 70.288 | +2.26% | -0.26% | 0.50x | 1.1 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BNB/USD | 462.55 | 61.556 | 48.509 | +0.97% | -0.39% | 3.48x | 2.6 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5969 | 60.016 | 65.615 | +1.76% | -0.12% | 0.50x | 3.4 | 2026-12-07T07:53:11.985138+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 86.594 | 3.681e-06 | +0.11% | 1.72x |
| 2 | VVV/USD | 85.177 | 24.898 | -0.25% | 0.41x |
| 3 | ETH/USD | 83.462 | 1488.94 | -0.38% | 0.75x |
| 4 | XMR/USD | 81.855 | 309.74 | -0.27% | 0.67x |
| 5 | XBT/USD | 77.286 | 47863.3 | -0.54% | 1.00x |
| 6 | XRP/USD | 74.903 | 0.79114 | -0.54% | 3.08x |
| 7 | XDG/USD | 70.288 | 0.0501054 | -0.26% | 0.50x |
| 8 | TAO/USD | 66.296 | 158.1265 | -0.23% | 1.30x |
| 9 | SUI/USD | 65.615 | 0.5969 | -0.12% | 0.50x |
| 10 | LTC/USD | 62.458 | 35.12 | +0.03% | 3.55x |
| 11 | USELESS/USD | 61.216 | 0.08492 | +0.51% | 12.25x |
| 12 | BNB/USD | 48.509 | 462.55 | -0.39% | 3.48x |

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

- Persisted scans: 3361; predictions: 31256; observations: 2038552.
- Matured sampled outcomes across 1/6/24/48h: 88480; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47774994810 · **Generation:** 3361 · **Legacy run:** 47774994810
**Main quote time:** 2026-12-07T07:53:18.192036+00:00 · **Legacy report time:** 2026-12-07T07:53:57.733378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.681e-06 | 94.31 | +0.11% | 1.72x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD | 0.79114 | 87.20 | -0.54% | 3.08x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1488.94 | 79.02 | -0.38% | 0.75x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.08492 | 78.76 | +0.51% | 12.25x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 5 | VVV/USD | 24.898 | 78.03 | -0.25% | 0.41x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 6 | LTC/USD | 35.12 | 77.60 | +0.03% | 3.55x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | XMR/USD | 309.74 | 77.19 | -0.27% | 0.67x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 47863.3 | 74.52 | -0.54% | 1.00x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | TAO/USD | 158.1265 | 68.18 | -0.23% | 1.30x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0501054 | 63.92 | -0.26% | 0.50x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | BNB/USD | 462.55 | 61.56 | -0.39% | 3.48x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5969 | 60.02 | -0.12% | 0.50x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.679e-06 | 92.32 | +0.11% | 1.72x | 11047 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.0845 | 83.93 | +0.51% | 12.25x | 5388 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | ATOM/USD | 1.0854 | 74.57 | +0.10% | 2.05x | 3693 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PEPE/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
