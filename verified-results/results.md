# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T16:17:53.122735+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50509192149
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1bd24d7183315857fe7e0bc88abd90938bf9ee15 (atomic ledger/results publication)
**Ledger generation:** 4696 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03861 | 109.537 | 90.951 | +7.61% | +0.76% | 2.48x | 2.6 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 180.6134 | 109.088 | 97.497 | +9.98% | -0.68% | 2.61x | 5.0 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.153e-06 | 98.367 | 86.192 | +4.90% | +0.51% | 1.96x | 4.8 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.7959 | 92.131 | 78.184 | +3.36% | -0.21% | 3.30x | 0.6 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0502139 | 91.881 | 80.882 | +4.85% | -0.08% | 2.14x | 0.5 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04904 | 91.695 | 75.776 | +6.72% | +0.18% | 4.02x | 2.0 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Watch | WATCH |
| 7 | LTC/USD | 43.15 | 90.059 | 76.794 | +3.28% | -0.35% | 2.89x | 2.3 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1560.81 | 83.124 | 76.325 | +3.05% | -0.14% | 1.75x | 0.1 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 60.21 | 82.135 | 84.747 | +4.37% | -0.15% | 0.81x | 1.7 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 47145.3 | 80.981 | 77.126 | +3.16% | -0.13% | 1.45x | 0.0 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2591 | 80.256 | 82.428 | +10.44% | -0.46% | 1.01x | 7.7 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XMR/USD | 374.67 | 79.158 | 84.722 | +4.67% | -0.17% | 0.53x | 5.9 | 2026-12-19T16:17:45.055730+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.497 | 180.6134 | -0.68% | 2.61x |
| 2 | NIGHT/USD | 90.951 | 0.03861 | +0.76% | 2.48x |
| 3 | PEPE/USD | 86.192 | 4.153e-06 | +0.51% | 1.96x |
| 4 | SOL/USD | 84.747 | 60.21 | -0.15% | 0.81x |
| 5 | XMR/USD | 84.722 | 374.67 | -0.17% | 0.53x |
| 6 | WLD/USD | 82.428 | 0.2591 | -0.46% | 1.01x |
| 7 | XDG/USD | 80.882 | 0.0502139 | -0.08% | 2.14x |
| 8 | XRP/USD | 78.184 | 0.7959 | -0.21% | 3.30x |
| 9 | XBT/USD | 77.126 | 47145.3 | -0.13% | 1.45x |
| 10 | LTC/USD | 76.794 | 43.15 | -0.35% | 2.89x |
| 11 | ETH/USD | 76.325 | 1560.81 | -0.14% | 1.75x |
| 12 | SKY/USD | 75.776 | 0.04904 | +0.18% | 4.02x |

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

- Persisted scans: 4696; predictions: 46216; observations: 2837709.
- Matured sampled outcomes across 1/6/24/48h: 136414; gap abstentions: 44534. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50509192149 · **Generation:** 4696 · **Legacy run:** 50509192149
**Main quote time:** 2026-12-19T16:17:53.122735+00:00 · **Legacy report time:** 2026-12-19T16:18:30.390886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03861 | 109.54 | +0.76% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 180.6134 | 109.09 | -0.68% | 2.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 4.153e-06 | 98.37 | +0.51% | 1.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.7959 | 92.13 | -0.21% | 3.30x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0502139 | 91.88 | -0.08% | 2.14x | STRONG 76/100 | HIGH 61/100 | Watch |
| 6 | SKY/USD ⭐ | 0.04904 | 91.70 | +0.18% | 4.02x | STRONG 100/100 | HIGH 60/100 | Watch |
| 7 | LTC/USD | 43.15 | 90.06 | -0.35% | 2.89x | STRONG 75/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1560.81 | 83.12 | -0.14% | 1.75x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 60.21 | 82.14 | -0.15% | 0.81x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 47145.3 | 80.98 | -0.13% | 1.45x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | WLD/USD | 0.2591 | 80.26 | -0.46% | 1.01x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 12 | XMR/USD | 374.67 | 79.16 | -0.17% | 0.53x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.154e-06 | 95.33 | +0.51% | 1.96x | 11330 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03865 | 93.22 | +0.76% | 2.48x | 20216 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.04902 | 90.55 | +0.18% | 4.02x | 3195 | STRONG 100/100 | HIGH 60/100 | Watch |
| 4 | INJ/USD | 5.069 | 82.01 | +0.16% | 1.80x | 4100 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, PEPE/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
