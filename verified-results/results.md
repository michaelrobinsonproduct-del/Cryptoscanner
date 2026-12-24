# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T00:31:52.157802+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51473016077
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b6ae635cef81c9a87944172d41a111f9b7753d8c (atomic ledger/results publication)
**Ledger generation:** 5213 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.2622 | 70.511 | 54.177 | +0.29% | +0.27% | 10.18x | 5.8 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.127 | 60.562 | 40.797 | +0.79% | +0.95% | 9.67x | 15.7 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1530.19 | 54.801 | 56.740 | +0.37% | +0.37% | 0.62x | 1.7 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.86 | 51.745 | 40.394 | +0.29% | +0.34% | 1.96x | 3.4 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4446 | 44.002 | 39.174 | +0.87% | +0.78% | 1.10x | 6.2 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02354 | 33.571 | 15.801 | +0.38% | +0.55% | 2.95x | 38.2 | 2026-12-24T00:31:46.519546+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 56.740 | 1530.19 | +0.37% | 0.62x |
| 2 | TAO/USD | 54.177 | 169.2622 | +0.27% | 10.18x |
| 3 | ENA/USD | 40.797 | 0.127 | +0.95% | 9.67x |
| 4 | AVAX/USD | 40.394 | 5.86 | +0.34% | 1.96x |
| 5 | PEARL/USD | 39.174 | 1.4446 | +0.78% | 1.10x |
| 6 | FIGHT/USD | 15.801 | 0.02354 | +0.55% | 2.95x |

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

- Persisted scans: 5213; predictions: 50367; observations: 3148272.
- Matured sampled outcomes across 1/6/24/48h: 148659; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51473016077 · **Generation:** 5213 · **Legacy run:** 51473016077
**Main quote time:** 2026-12-24T00:31:52.157802+00:00 · **Legacy report time:** 2026-12-24T00:32:32.861407+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.2622 | 70.51 | +0.27% | 10.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.127 | 60.56 | +0.95% | 9.67x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD | 1530.19 | 54.80 | +0.37% | 0.62x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.86 | 51.74 | +0.34% | 1.96x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 5 | PEARL/USD ⭐ | 1.4446 | 44.00 | +0.78% | 1.10x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | FIGHT/USD | 0.02354 | 33.57 | +0.55% | 2.95x | MODERATE 57/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 68.2 | 56.29 | +0.31% | 3.32x | 13178 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 169.0566 | 55.09 | +0.27% | 10.18x | 10095 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.127 | 50.25 | +0.95% | 9.67x | 4906 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | AVAX/USD ⭐ | 5.854 | 43.34 | +0.34% | 1.96x | 3895 | STRONG 77/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD | 7.71945 | 40.96 | +0.39% | 1.69x | 3677 | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.4446 | 38.84 | +0.78% | 1.10x | 9878 | MODERATE 64/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TAO/USD, ENA/USD, AVAX/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
