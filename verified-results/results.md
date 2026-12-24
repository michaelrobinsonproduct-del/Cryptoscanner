# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T00:25:01.003333+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51471871767
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 708633d1c88e7c0d5160cd54677392e386107d48 (atomic ledger/results publication)
**Ledger generation:** 5212 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.4323 | 72.043 | 55.921 | +0.39% | +0.22% | 9.59x | 3.7 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1529.63 | 60.962 | 57.300 | +0.33% | +0.00% | 1.37x | 0.1 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1269 | 56.430 | 40.242 | +0.71% | +0.24% | 6.83x | 15.8 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.865 | 55.228 | 40.143 | +0.38% | +0.02% | 3.65x | 5.1 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.1166 | 44.802 | 27.171 | +0.44% | +0.53% | 3.39x | 24.1 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4432 | 43.931 | 38.837 | +0.77% | +0.86% | 1.08x | 5.5 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02355 | 34.806 | 18.204 | +0.43% | +0.68% | 2.32x | 33.9 | 2026-12-24T00:24:55.703751+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 57.300 | 1529.63 | +0.00% | 1.37x |
| 2 | TAO/USD | 55.921 | 169.4323 | +0.22% | 9.59x |
| 3 | ENA/USD | 40.242 | 0.1269 | +0.24% | 6.83x |
| 4 | AVAX/USD | 40.143 | 5.865 | +0.02% | 3.65x |
| 5 | PEARL/USD | 38.837 | 1.4432 | +0.86% | 1.08x |
| 6 | USELESS/USD | 27.171 | 0.1166 | +0.53% | 3.39x |
| 7 | FIGHT/USD | 18.204 | 0.02355 | +0.68% | 2.32x |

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

- Persisted scans: 5212; predictions: 50361; observations: 3147670.
- Matured sampled outcomes across 1/6/24/48h: 148647; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51471871767 · **Generation:** 5212 · **Legacy run:** 51471871767
**Main quote time:** 2026-12-24T00:25:01.003333+00:00 · **Legacy report time:** 2026-12-24T00:25:52.123141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.4323 | 72.04 | +0.22% | 9.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1529.63 | 60.96 | +0.00% | 1.37x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1269 | 56.43 | +0.24% | 6.83x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 4 | AVAX/USD ⭐ | 5.865 | 55.23 | +0.02% | 3.65x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | USELESS/USD | 0.1166 | 44.80 | +0.53% | 3.39x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.4432 | 43.93 | +0.86% | 1.08x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 7 | FIGHT/USD | 0.02355 | 34.81 | +0.68% | 2.32x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 68.32 | 61.74 | +0.44% | 3.21x | 13189 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD | 59.28 | 52.34 | +0.25% | 1.13x | 31352 | MODERATE 61/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD ⭐ | 169.5293 | 52.13 | +0.57% | 11.19x | 10117 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 7.7324 | 51.91 | +0.27% | 4.47x | 3674 | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1269 | 48.83 | +0.79% | 9.26x | 4922 | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 6 | AVAX/USD ⭐ | 5.865 | 46.63 | +0.29% | 2.26x | 3883 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 7 | PEARL/USD ⭐ | 1.4443 | 40.54 | +0.51% | 1.15x | 9873 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TAO/USD, ENA/USD, AVAX/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
