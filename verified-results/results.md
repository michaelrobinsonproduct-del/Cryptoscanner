# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:22:43.364684+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51044186204
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c270a3bc3bcecbc8ef644c1423408ef71302352b (atomic ledger/results publication)
**Ledger generation:** 5010 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10155 | 95.274 | 87.053 | +5.35% | +0.16% | 1.74x | 10.8 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15618 | 86.539 | 91.445 | +5.76% | -0.50% | 0.76x | 7.7 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2641 | 78.123 | 79.537 | +10.46% | +1.14% | 0.29x | 7.6 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 615.5 | 73.393 | 59.918 | +1.03% | -0.30% | 14.69x | 4.5 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.98 | 64.836 | 62.185 | +1.24% | -0.05% | 1.29x | 3.0 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278963 | 61.067 | 51.057 | +0.55% | +0.04% | 1.98x | 0.0 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.73438 | 59.024 | 59.224 | +4.24% | +0.07% | 0.94x | 28.5 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XBT/USD | 45469.1 | 57.710 | 62.321 | +1.05% | -0.06% | 0.57x | 0.0 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | BNB/USD | 444.43 | 55.758 | 40.994 | +0.78% | -0.05% | 13.45x | 3.6 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 42.19 | 54.067 | 56.838 | +1.27% | -0.40% | 0.92x | 4.7 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0479525 | 52.148 | 45.604 | +0.54% | -0.11% | 1.71x | 0.4 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CC/USD | 0.08282 | 51.203 | 57.631 | +3.19% | -0.73% | 0.72x | 4.8 | 2026-12-22T11:22:34.184389+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 91.445 | 0.15618 | -0.50% | 0.76x |
| 2 | ALGO/USD | 87.053 | 0.10155 | +0.16% | 1.74x |
| 3 | WLD/USD | 79.537 | 0.2641 | +1.14% | 0.29x |
| 4 | XBT/USD | 62.321 | 45469.1 | -0.06% | 0.57x |
| 5 | HYPE/USD | 62.185 | 65.98 | -0.05% | 1.29x |
| 6 | ZEC/USD | 59.918 | 615.5 | -0.30% | 14.69x |
| 7 | DGAI/USD | 59.224 | 0.73438 | +0.07% | 0.94x |
| 8 | CC/USD | 57.631 | 0.08282 | -0.73% | 0.72x |
| 9 | LTC/USD | 56.838 | 42.19 | -0.40% | 0.92x |
| 10 | TRX/USD | 51.057 | 0.278963 | +0.04% | 1.98x |
| 11 | XDG/USD | 45.604 | 0.0479525 | -0.11% | 1.71x |
| 12 | BNB/USD | 40.994 | 444.43 | -0.05% | 13.45x |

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

- Persisted scans: 5010; predictions: 48775; observations: 3026987.
- Matured sampled outcomes across 1/6/24/48h: 142852; gap abstentions: 48834. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51044186204 · **Generation:** 5010 · **Legacy run:** 51044186204
**Main quote time:** 2026-12-22T11:22:43.364684+00:00 · **Legacy report time:** 2026-12-22T11:23:18.987130+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10155 | 95.27 | +0.16% | 1.74x | STRONG 88/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD | 0.15618 | 86.54 | -0.50% | 0.76x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | WLD/USD | 0.2641 | 78.12 | +1.14% | 0.29x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 615.5 | 73.39 | -0.30% | 14.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 65.98 | 64.84 | -0.05% | 1.29x | WEAK 42/100 | HIGH 61/100 | Watch |
| 6 | TRX/USD | 0.278963 | 61.07 | +0.04% | 1.98x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD | 0.73438 | 59.02 | +0.07% | 0.94x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | XBT/USD | 45469.1 | 57.71 | -0.06% | 0.57x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | BNB/USD | 444.43 | 55.76 | -0.05% | 13.45x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 42.19 | 54.07 | -0.40% | 0.92x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | XDG/USD | 0.0479525 | 52.15 | -0.11% | 1.71x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | CC/USD | 0.08282 | 51.20 | -0.73% | 0.72x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10155 | 88.44 | +0.16% | 1.74x | 13225 | STRONG 84/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
