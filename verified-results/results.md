# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T20:52:47.091178+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46188400484
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0b12b2d6dc8ef72d34a961b7af2e55bafa675d92 (atomic ledger/results publication)
**Ledger generation:** 2205 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MNT/USD | 0.3928 | 80.169 | 70.877 | +6.68% | -0.03% | 1.94x | 10.2 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05219 | 70.971 | 79.386 | +3.88% | -0.51% | 0.42x | 1.9 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XMR/USD | 415.8 | 49.255 | 50.226 | +2.09% | -0.59% | 1.20x | 38.9 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | VVV/USD | 26.353 | 46.388 | 54.057 | +2.35% | -0.03% | 0.25x | 7.2 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00110678 | 44.079 | 31.111 | +1.87% | +0.75% | 1.92x | 32.2 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | BCH/USD | 209.99 | 38.283 | 42.447 | +1.44% | +0.39% | 0.39x | 3.3 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | CC/USD | 0.07468 | 30.936 | 37.157 | +0.71% | -0.17% | 0.47x | 5.4 | 2026-11-28T20:52:43.791419+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.386 | 0.05219 | -0.51% | 0.42x |
| 2 | MNT/USD | 70.877 | 0.3928 | -0.03% | 1.94x |
| 3 | VVV/USD | 54.057 | 26.353 | -0.03% | 0.25x |
| 4 | XMR/USD | 50.226 | 415.8 | -0.59% | 1.20x |
| 5 | BCH/USD | 42.447 | 209.99 | +0.39% | 0.39x |
| 6 | CC/USD | 37.157 | 0.07468 | -0.17% | 0.47x |
| 7 | AKE/USD | 31.111 | 0.00110678 | +0.75% | 1.92x |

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

- Persisted scans: 2205; predictions: 19466; observations: 1335308.
- Matured sampled outcomes across 1/6/24/48h: 47599; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46188400484 · **Generation:** 2205 · **Legacy run:** 46188400484
**Main quote time:** 2026-11-28T20:52:47.091178+00:00 · **Legacy report time:** 2026-11-28T20:53:34.697736+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MNT/USD | 0.3928 | 80.17 | -0.03% | 1.94x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 2 | NIGHT/USD | 0.05219 | 70.97 | -0.51% | 0.42x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 3 | XMR/USD | 415.8 | 49.26 | -0.59% | 1.20x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | VVV/USD | 26.353 | 46.39 | -0.03% | 0.25x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | AKE/USD ⭐ | 0.00110678 | 44.08 | +0.75% | 1.92x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 6 | BCH/USD | 209.99 | 38.28 | +0.39% | 0.39x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | CC/USD | 0.07468 | 30.94 | -0.17% | 0.47x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00110367 | 49.38 | +0.75% | 1.92x | 5863 | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
