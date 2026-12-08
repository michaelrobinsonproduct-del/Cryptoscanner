# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:50:47.569319+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48189568486
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9326feb6d6bc521c6f1fdb1512ce79ac266d8b1 (atomic ledger/results publication)
**Ledger generation:** 3470 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 346.56 | 100.406 | 96.537 | +9.73% | +0.10% | 1.34x | 6.9 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 771.45 | 72.847 | 81.226 | +4.30% | -0.21% | 0.27x | 7.8 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78985 | 71.047 | 57.650 | +0.39% | -0.32% | 3.37x | 0.1 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.49 | 67.940 | 74.876 | +2.96% | -0.60% | 0.61x | 1.7 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.689 | 65.862 | 51.476 | +2.19% | -0.12% | 3.35x | 5.3 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.703e-06 | 64.661 | 66.460 | +3.15% | -0.27% | 0.95x | 2.7 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5913 | 64.330 | 50.666 | +0.44% | -0.25% | 2.49x | 1.7 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 59.71 | 62.490 | 61.388 | +1.03% | -0.42% | 1.32x | 1.7 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9379 | 47.424 | 54.739 | +0.35% | -0.26% | 0.40x | 5.4 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.269069 | 37.516 | 43.880 | +1.20% | +0.04% | 0.35x | 1.9 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | POL/USD | 0.06077 | 30.044 | 31.222 | +0.35% | -0.23% | 1.00x | 6.6 | 2026-12-08T23:50:38.867025+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.537 | 346.56 | +0.10% | 1.34x |
| 2 | ZEC/USD | 81.226 | 771.45 | -0.21% | 0.27x |
| 3 | HYPE/USD | 74.876 | 59.49 | -0.60% | 0.61x |
| 4 | PEPE/USD | 66.460 | 3.703e-06 | -0.27% | 0.95x |
| 5 | SOL/USD | 61.388 | 59.71 | -0.42% | 1.32x |
| 6 | XRP/USD | 57.650 | 0.78985 | -0.32% | 3.37x |
| 7 | NEAR/USD | 54.739 | 2.9379 | -0.26% | 0.40x |
| 8 | AVAX/USD | 51.476 | 5.689 | -0.12% | 3.35x |
| 9 | SUI/USD | 50.666 | 0.5913 | -0.25% | 2.49x |
| 10 | TRX/USD | 43.880 | 0.269069 | +0.04% | 0.35x |
| 11 | POL/USD | 31.222 | 0.06077 | -0.23% | 1.00x |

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

- Persisted scans: 3470; predictions: 32554; observations: 2103847.
- Matured sampled outcomes across 1/6/24/48h: 92090; gap abstentions: 35118. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48189568486 · **Generation:** 3470 · **Legacy run:** 48189568486
**Main quote time:** 2026-12-08T23:50:47.569319+00:00 · **Legacy report time:** 2026-12-08T23:51:25.725034+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 346.56 | 100.41 | +0.10% | 1.34x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 771.45 | 72.85 | -0.21% | 0.27x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | XRP/USD | 0.78985 | 71.05 | -0.32% | 3.37x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 59.49 | 67.94 | -0.60% | 0.61x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | AVAX/USD | 5.689 | 65.86 | -0.12% | 3.35x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.703e-06 | 64.66 | -0.27% | 0.95x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.5913 | 64.33 | -0.25% | 2.49x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 59.71 | 62.49 | -0.42% | 1.32x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | NEAR/USD | 2.9379 | 47.42 | -0.26% | 0.40x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.269069 | 37.52 | +0.04% | 0.35x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 11 | POL/USD | 0.06077 | 30.04 | -0.23% | 1.00x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 346.7 | 86.64 | +0.10% | 1.34x | 11982 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
