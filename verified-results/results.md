# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T09:06:56.639466+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51550756537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 26f2db86bbc636fcbd8bb30a1d7c467197d6f676 (atomic ledger/results publication)
**Ledger generation:** 5257 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.971 | 88.695 | 84.277 | +4.85% | +0.98% | 0.95x | 9.1 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ARB/USD | 0.1123 | 80.354 | 65.354 | +4.56% | +0.00% | 5.77x | 8.9 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.050412 | 76.568 | 64.476 | +1.36% | +0.18% | 2.12x | 0.0 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05831 | 73.480 | 73.526 | +5.94% | +1.13% | 0.43x | 15.6 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002941 | 72.902 | 78.232 | +5.34% | -1.15% | 1.04x | 3.4 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XBT/USD | 48052 | 71.149 | 70.588 | +2.23% | +0.16% | 0.98x | 0.0 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 729.24 | 70.683 | 70.780 | +2.46% | +0.52% | 0.73x | 2.9 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03778 | 70.626 | 67.414 | +3.68% | +0.74% | 0.95x | 2.6 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1565.54 | 67.748 | 73.693 | +2.69% | +0.06% | 0.38x | 0.3 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79002 | 67.315 | 69.176 | +2.03% | +0.10% | 0.76x | 0.1 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.59 | 67.217 | 69.282 | +2.14% | +0.40% | 0.59x | 1.4 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 60.1 | 64.370 | 64.457 | +1.59% | -0.02% | 1.00x | 3.3 | 2026-12-24T09:06:48.551458+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.277 | 33.971 | +0.98% | 0.95x |
| 2 | PUMP/USD | 78.232 | 0.002941 | -1.15% | 1.04x |
| 3 | ETH/USD | 73.693 | 1565.54 | +0.06% | 0.38x |
| 4 | STRK/USD | 73.526 | 0.05831 | +1.13% | 0.43x |
| 5 | ZEC/USD | 70.780 | 729.24 | +0.52% | 0.73x |
| 6 | XBT/USD | 70.588 | 48052 | +0.16% | 0.98x |
| 7 | HYPE/USD | 69.282 | 69.59 | +0.40% | 0.59x |
| 8 | XRP/USD | 69.176 | 0.79002 | +0.10% | 0.76x |
| 9 | NIGHT/USD | 67.414 | 0.03778 | +0.74% | 0.95x |
| 10 | ARB/USD | 65.354 | 0.1123 | +0.00% | 5.77x |
| 11 | XDG/USD | 64.476 | 0.050412 | +0.18% | 2.12x |
| 12 | SOL/USD | 64.457 | 60.1 | -0.02% | 1.00x |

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

- Persisted scans: 5257; predictions: 50826; observations: 3174784.
- Matured sampled outcomes across 1/6/24/48h: 150119; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51550756537 · **Generation:** 5257 · **Legacy run:** 51550756537
**Main quote time:** 2026-12-24T09:06:56.639466+00:00 · **Legacy report time:** 2026-12-24T09:07:57.196177+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.971 | 88.69 | +0.98% | 0.95x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | ARB/USD | 0.1123 | 80.35 | +0.00% | 5.77x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.050412 | 76.57 | +0.18% | 2.12x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.05831 | 73.48 | +1.13% | 0.43x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 5 | PUMP/USD | 0.002941 | 72.90 | -1.15% | 1.04x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 6 | XBT/USD | 48052 | 71.15 | +0.16% | 0.98x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 729.24 | 70.68 | +0.52% | 0.73x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03778 | 70.63 | +0.74% | 0.95x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1565.54 | 67.75 | +0.06% | 0.38x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.79002 | 67.31 | +0.10% | 0.76x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD | 69.59 | 67.22 | +0.40% | 0.59x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 60.1 | 64.37 | -0.02% | 1.00x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.5307 | 84.08 | +0.46% | 1.82x | 3715 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.08227 | 76.89 | +0.07% | 1.10x | 5808 | MODERATE 63/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
