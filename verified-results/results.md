# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T10:41:15.736492+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50277251003
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fdde48b55dfb28f43015a8bfb3f772b183949e87 (atomic ledger/results publication)
**Ledger generation:** 4581 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.0751 | 68.234 | 56.368 | +4.57% | +2.01% | 1.18x | 16.7 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10354 | 68.147 | 60.807 | +1.45% | +0.47% | 1.50x | 8.7 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DRV/USD | 0.34985 | 62.562 | 72.865 | +10.12% | -0.80% | 0.37x | 12.0 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.280609 | 61.529 | 46.720 | +0.86% | -0.04% | 2.71x | 0.5 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.56112 | 60.621 | 62.600 | +1.50% | +0.43% | 0.59x | 3.7 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.0755 | 59.254 | 61.229 | +3.16% | +0.15% | 0.73x | 1.3 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.23 | 59.197 | 60.689 | +1.15% | -0.49% | 1.09x | 4.7 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | MON/USD | 0.00826 | 55.272 | 65.078 | +3.64% | -2.25% | 1.15x | 24.3 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0457686 | 47.267 | 54.908 | +0.31% | +0.24% | 0.12x | 0.2 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2232 | 42.975 | 45.527 | +0.86% | +0.27% | 0.61x | 9.0 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9848 | 42.858 | 39.638 | +0.28% | +0.11% | 1.27x | 2.8 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | MODERATE 46/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64627 | 34.728 | 40.407 | +0.26% | -0.00% | 0.43x | 0.6 | 2026-12-18T10:41:07.224877+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRV/USD | 72.865 | 0.34985 | -0.80% | 0.37x |
| 2 | MON/USD | 65.078 | 0.00826 | -2.25% | 1.15x |
| 3 | LINK/USD | 62.600 | 7.56112 | +0.43% | 0.59x |
| 4 | CC/USD | 61.229 | 0.0755 | +0.15% | 0.73x |
| 5 | ALGO/USD | 60.807 | 0.10354 | +0.47% | 1.50x |
| 6 | HYPE/USD | 60.689 | 63.23 | -0.49% | 1.09x |
| 7 | RIVER/USD | 56.368 | 1.0751 | +2.01% | 1.18x |
| 8 | XDG/USD | 54.908 | 0.0457686 | +0.24% | 0.12x |
| 9 | TRX/USD | 46.720 | 0.280609 | -0.04% | 2.71x |
| 10 | WLD/USD | 45.527 | 0.2232 | +0.27% | 0.61x |
| 11 | AUD/USD | 40.407 | 0.64627 | -0.00% | 0.43x |
| 12 | UNI/USD | 39.638 | 3.9848 | +0.11% | 1.27x |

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

- Persisted scans: 4581; predictions: 44841; observations: 2768523.
- Matured sampled outcomes across 1/6/24/48h: 134155; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50277251003 · **Generation:** 4581 · **Legacy run:** 50277251003
**Main quote time:** 2026-12-18T10:41:15.736492+00:00 · **Legacy report time:** 2026-12-18T10:41:44.553053+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.0751 | 68.23 | +2.01% | 1.18x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10354 | 68.15 | +0.47% | 1.50x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | DRV/USD | 0.34985 | 62.56 | -0.80% | 0.37x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 4 | TRX/USD | 0.280609 | 61.53 | -0.04% | 2.71x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.56112 | 60.62 | +0.43% | 0.59x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD | 0.0755 | 59.25 | +0.15% | 0.73x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 63.23 | 59.20 | -0.49% | 1.09x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | MON/USD | 0.00826 | 55.27 | -2.25% | 1.15x | WEAK 28/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | XDG/USD | 0.0457686 | 47.27 | +0.24% | 0.12x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | WLD/USD | 0.2232 | 42.97 | +0.27% | 0.61x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | UNI/USD | 3.9848 | 42.86 | +0.11% | 1.27x | MODERATE 46/100 | HIGH 55/100 | Watch |
| 12 | AUD/USD | 0.64627 | 34.73 | -0.00% | 0.43x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.0762 | 78.39 | +2.01% | 1.18x | 3417 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10378 | 62.13 | +0.47% | 1.50x | 12142 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
