# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T13:57:42.182436+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46661399112
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6cad18dd5d5deb117c2eb0c7fa57a48a52c44654 (atomic ledger/results publication)
**Ledger generation:** 2595 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.474 | 81.388 | 82.839 | +4.51% | +0.22% | 0.75x | 7.4 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SKY/USD | 0.05408 | 78.752 | 79.067 | +8.53% | -0.48% | 1.21x | 7.4 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XRP/USD | 0.95042 | 73.158 | 61.024 | +0.91% | +0.09% | 2.17x | 0.6 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1701.25 | 72.800 | 70.864 | +2.27% | +0.08% | 1.15x | 0.1 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.236 | 72.074 | 74.966 | +3.14% | +0.08% | 0.67x | 4.0 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.109 | 71.595 | 80.458 | +5.01% | -0.28% | 0.25x | 9.2 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8279 | 70.679 | 70.583 | +11.02% | +0.30% | 0.86x | 29.0 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.07657 | 70.069 | 68.736 | +9.32% | +0.75% | 0.76x | 17.0 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XBT/USD | 60575.1 | 67.379 | 67.185 | +1.74% | +0.03% | 1.01x | 0.0 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.150527 | 64.085 | 65.050 | +2.28% | -0.25% | 1.03x | 4.7 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | WLFI/USD | 0.01374 | 62.604 | 66.380 | +5.05% | +0.58% | 0.33x | 7.3 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.57 | 60.661 | 70.040 | +2.35% | -0.12% | 0.12x | 2.9 | 2026-12-01T13:57:33.342496+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.839 | 25.474 | +0.22% | 0.75x |
| 2 | ENA/USD | 80.458 | 0.109 | -0.28% | 0.25x |
| 3 | SKY/USD | 79.067 | 0.05408 | -0.48% | 1.21x |
| 4 | NEAR/USD | 74.966 | 3.236 | +0.08% | 0.67x |
| 5 | ETH/USD | 70.864 | 1701.25 | +0.08% | 1.15x |
| 6 | TRUMP/USD | 70.583 | 0.8279 | +0.30% | 0.86x |
| 7 | HYPE/USD | 70.040 | 69.57 | -0.12% | 0.12x |
| 8 | SYRUP/USD | 68.736 | 0.07657 | +0.75% | 0.76x |
| 9 | XBT/USD | 67.185 | 60575.1 | +0.03% | 1.01x |
| 10 | WLFI/USD | 66.380 | 0.01374 | +0.58% | 0.33x |
| 11 | ADA/USD | 65.050 | 0.150527 | -0.25% | 1.03x |
| 12 | XRP/USD | 61.024 | 0.95042 | +0.09% | 2.17x |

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

- Persisted scans: 2595; predictions: 23336; observations: 1572894.
- Matured sampled outcomes across 1/6/24/48h: 61850; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46661399112 · **Generation:** 2595 · **Legacy run:** 46661399112
**Main quote time:** 2026-12-01T13:57:42.182436+00:00 · **Legacy report time:** 2026-12-01T13:58:45.004653+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.474 | 81.39 | +0.22% | 0.75x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | SKY/USD | 0.05408 | 78.75 | -0.48% | 1.21x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | XRP/USD | 0.95042 | 73.16 | +0.09% | 2.17x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1701.25 | 72.80 | +0.08% | 1.15x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 3.236 | 72.07 | +0.08% | 0.67x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD | 0.109 | 71.60 | -0.28% | 0.25x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | TRUMP/USD | 0.8279 | 70.68 | +0.30% | 0.86x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 8 | SYRUP/USD | 0.07657 | 70.07 | +0.75% | 0.76x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 9 | XBT/USD | 60575.1 | 67.38 | +0.03% | 1.01x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.150527 | 64.08 | -0.25% | 1.03x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | WLFI/USD | 0.01374 | 62.60 | +0.58% | 0.33x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 12 | HYPE/USD | 69.57 | 60.66 | -0.12% | 0.12x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1701.17 | 79.93 | +0.08% | 1.15x | 49830 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
