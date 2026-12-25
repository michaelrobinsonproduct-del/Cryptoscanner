# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T07:26:18.825473+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51746362843
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 346655257f155abe697a905c3d82537a5261eef7 (atomic ledger/results publication)
**Ledger generation:** 5355 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03905 | 114.631 | 92.894 | +7.55% | +1.35% | 9.30x | 2.6 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 815.31 | 75.437 | 59.466 | +0.88% | +0.19% | 9.90x | 3.4 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.5541 | 71.767 | 75.774 | +11.56% | -1.55% | 1.37x | 5.4 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | XBT/USD | 49671.5 | 59.594 | 61.943 | +0.99% | -0.23% | 0.88x | 0.0 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0503847 | 54.828 | 57.408 | +0.42% | -0.05% | 0.77x | 1.0 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.81665 | 53.616 | 60.303 | +0.77% | +0.14% | 0.26x | 0.1 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1572.76 | 53.276 | 60.508 | +0.79% | -0.13% | 0.34x | 0.1 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1332 | 53.144 | 64.088 | +1.83% | -0.22% | 0.02x | 7.5 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04808 | 50.506 | 35.402 | +0.31% | +0.02% | 3.92x | 4.2 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SOL/USD | 61.59 | 49.941 | 58.764 | +0.65% | -0.34% | 0.29x | 1.6 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2539 | 49.560 | 55.873 | +0.41% | +0.29% | 0.22x | 4.0 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.08366 | 41.010 | 45.045 | +1.41% | -0.12% | 0.66x | 1.2 | 2026-12-25T07:26:11.308915+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.894 | 0.03905 | +1.35% | 9.30x |
| 2 | ANTS/USD | 75.774 | 0.5541 | -1.55% | 1.37x |
| 3 | ENA/USD | 64.088 | 0.1332 | -0.22% | 0.02x |
| 4 | XBT/USD | 61.943 | 49671.5 | -0.23% | 0.88x |
| 5 | ETH/USD | 60.508 | 1572.76 | -0.13% | 0.34x |
| 6 | XRP/USD | 60.303 | 0.81665 | +0.14% | 0.26x |
| 7 | ZEC/USD | 59.466 | 815.31 | +0.19% | 9.90x |
| 8 | SOL/USD | 58.764 | 61.59 | -0.34% | 0.29x |
| 9 | XDG/USD | 57.408 | 0.0503847 | -0.05% | 0.77x |
| 10 | NEAR/USD | 55.873 | 2.2539 | +0.29% | 0.22x |
| 11 | CC/USD | 45.045 | 0.08366 | -0.12% | 0.66x |
| 12 | HBAR/USD | 35.402 | 0.04808 | +0.02% | 3.92x |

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

- Persisted scans: 5355; predictions: 51958; observations: 3233875.
- Matured sampled outcomes across 1/6/24/48h: 154519; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51746362843 · **Generation:** 5355 · **Legacy run:** 51746362843
**Main quote time:** 2026-12-25T07:26:18.825473+00:00 · **Legacy report time:** 2026-12-25T07:26:49.078521+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03905 | 114.63 | +1.35% | 9.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 815.31 | 75.44 | +0.19% | 9.90x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ANTS/USD | 0.5541 | 71.77 | -1.55% | 1.37x | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | XBT/USD | 49671.5 | 59.59 | -0.23% | 0.88x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0503847 | 54.83 | -0.05% | 0.77x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | XRP/USD | 0.81665 | 53.62 | +0.14% | 0.26x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1572.76 | 53.28 | -0.13% | 0.34x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ENA/USD | 0.1332 | 53.14 | -0.22% | 0.02x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | HBAR/USD | 0.04808 | 50.51 | +0.02% | 3.92x | STRONG 70/100 | HIGH 60/100 | Watch |
| 10 | SOL/USD | 61.59 | 49.94 | -0.34% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.2539 | 49.56 | +0.29% | 0.22x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.08366 | 41.01 | -0.12% | 0.66x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03894 | 93.51 | +1.35% | 9.30x | 20730 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 814.52 | 65.10 | +0.19% | 9.90x | 52935 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
