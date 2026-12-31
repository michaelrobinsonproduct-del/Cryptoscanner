# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T00:41:28.287521+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52871509209
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea68594d98b3d9d10831f424be1efc0f30457224 (atomic ledger/results publication)
**Ledger generation:** 5998 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 35.117 | 86.732 | 68.038 | +2.64% | +0.74% | 10.68x | 10.8 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50792.5 | 84.571 | 66.833 | +1.69% | +0.55% | 3.98x | 0.0 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.0758 | 81.632 | 62.812 | +3.00% | +1.27% | 2.25x | 26.4 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 61.1 | 79.325 | 62.881 | +1.24% | +0.66% | 2.31x | 1.6 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.76337 | 77.930 | 60.861 | +0.90% | +0.41% | 3.04x | 0.9 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 66.77 | 75.376 | 59.851 | +0.91% | +0.11% | 2.86x | 3.0 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1622.29 | 74.509 | 65.971 | +1.74% | +0.98% | 1.36x | 2.4 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.11 | 73.408 | 62.269 | +1.59% | +0.88% | 1.68x | 7.7 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PEPE/USD | 4.055e-06 | 71.925 | 53.814 | +1.88% | +0.62% | 3.70x | 4.9 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | LINK/USD | 7.75241 | 69.336 | 62.257 | +1.58% | +0.79% | 1.32x | 7.6 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0474991 | 68.227 | 51.497 | +0.99% | +0.35% | 3.26x | 0.0 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LTC/USD | 40.45 | 66.127 | 50.879 | +0.72% | +0.05% | 2.93x | 2.5 | 2026-12-31T00:41:22.043632+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DASH/USD | 68.038 | 35.117 | +0.74% | 10.68x |
| 2 | XBT/USD | 66.833 | 50792.5 | +0.55% | 3.98x |
| 3 | ETH/USD | 65.971 | 1622.29 | +0.98% | 1.36x |
| 4 | SOL/USD | 62.881 | 61.1 | +0.66% | 2.31x |
| 5 | STRK/USD | 62.812 | 0.0758 | +1.27% | 2.25x |
| 6 | XLM/USD | 62.269 | 0.11 | +0.88% | 1.68x |
| 7 | LINK/USD | 62.257 | 7.75241 | +0.79% | 1.32x |
| 8 | XRP/USD | 60.861 | 0.76337 | +0.41% | 3.04x |
| 9 | HYPE/USD | 59.851 | 66.77 | +0.11% | 2.86x |
| 10 | PEPE/USD | 53.814 | 4.055e-06 | +0.62% | 3.70x |
| 11 | XDG/USD | 51.497 | 0.0474991 | +0.35% | 3.26x |
| 12 | LTC/USD | 50.879 | 40.45 | +0.05% | 2.93x |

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

- Persisted scans: 5998; predictions: 57996; observations: 3622319.
- Matured sampled outcomes across 1/6/24/48h: 177517; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52871509209 · **Generation:** 5998 · **Legacy run:** 52871509209
**Main quote time:** 2026-12-31T00:41:28.287521+00:00 · **Legacy report time:** 2026-12-31T00:42:16.346485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 35.117 | 86.73 | +0.74% | 10.68x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50792.5 | 84.57 | +0.55% | 3.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.0758 | 81.63 | +1.27% | 2.25x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.1 | 79.33 | +0.66% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.76337 | 77.93 | +0.41% | 3.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 66.77 | 75.38 | +0.11% | 2.86x | STRONG 93/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1622.29 | 74.51 | +0.98% | 1.36x | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD ⭐ | 0.11 | 73.41 | +0.88% | 1.68x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | PEPE/USD ⭐ | 4.055e-06 | 71.92 | +0.62% | 3.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD ⭐ | 7.75241 | 69.34 | +0.79% | 1.32x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0474991 | 68.23 | +0.35% | 3.26x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 12 | LTC/USD | 40.45 | 66.13 | +0.05% | 2.93x | STRONG 78/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07606 | 86.07 | +1.27% | 2.25x | 19915 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50842.6 | 83.11 | +0.55% | 3.98x | 149201 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1624.96 | 79.15 | +0.98% | 1.36x | 45050 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | DASH/USD ⭐ | 35.12 | 78.96 | +0.74% | 10.68x | 7936 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.17 | 72.27 | +0.66% | 2.31x | 34361 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.76536 | 71.83 | +0.41% | 3.04x | 24046 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | AAVE/USD | 98.69 | 69.07 | +0.95% | 5.91x | 6331 | STRONG 90/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD ⭐ | 4.06e-06 | 68.99 | +0.62% | 3.70x | 3719 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | XDG/USD ⭐ | 0.0476154 | 67.51 | +0.35% | 3.26x | 5859 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 67.03 | 66.38 | +0.11% | 2.86x | 14474 | STRONG 88/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD ⭐ | 7.76755 | 65.25 | +0.79% | 1.32x | 5972 | STRONG 88/100 | HIGH 55/100 | Watch |
| 12 | XLM/USD ⭐ | 0.11006 | 62.08 | +0.88% | 1.68x | 20260 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DASH/USD, XBT/USD, STRK/USD, SOL/USD, XRP/USD, HYPE/USD, ETH/USD, XLM/USD, PEPE/USD, LINK/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
