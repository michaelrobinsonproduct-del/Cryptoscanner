# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T20:28:38.042737+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47195616230
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2ef9ba574216275eeb179fbde44794c4895c71a6 (atomic ledger/results publication)
**Ledger generation:** 2905 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05061 | 109.203 | 95.215 | +6.15% | +0.60% | 2.10x | 2.0 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2859 | 102.541 | 84.131 | +4.60% | +0.68% | 3.03x | 6.1 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | INJ/USD | 6.155 | 84.103 | 65.342 | +2.17% | +0.75% | 3.16x | 9.8 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PAXG/USD | 3731.58 | 80.659 | 73.924 | +2.82% | -0.10% | 1.72x | 1.6 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.804 | 77.191 | 62.440 | +3.66% | -0.05% | 4.13x | 8.7 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5307 | 76.261 | 72.259 | +4.59% | +1.54% | 0.63x | 17.0 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SHX/USD | 0.00336 | 66.923 | 64.008 | +5.00% | +0.57% | 1.01x | 6.0 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XAUT/USD | 3728.7 | 56.559 | 63.071 | +2.66% | -0.16% | 0.43x | 0.3 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.0459 | 46.137 | 35.376 | +0.99% | -0.85% | 14.89x | 10.9 | 2026-12-03T20:28:34.352799+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.215 | 0.05061 | +0.60% | 2.10x |
| 2 | NEAR/USD | 84.131 | 3.2859 | +0.68% | 3.03x |
| 3 | PAXG/USD | 73.924 | 3731.58 | -0.10% | 1.72x |
| 4 | PEARL/USD | 72.259 | 1.5307 | +1.54% | 0.63x |
| 5 | INJ/USD | 65.342 | 6.155 | +0.75% | 3.16x |
| 6 | SHX/USD | 64.008 | 0.00336 | +0.57% | 1.01x |
| 7 | XAUT/USD | 63.071 | 3728.7 | -0.16% | 0.43x |
| 8 | TRUMP/USD | 62.440 | 0.804 | -0.05% | 4.13x |
| 9 | XPL/USD | 35.376 | 0.0459 | -0.85% | 14.89x |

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

- Persisted scans: 2905; predictions: 26545; observations: 1762106.
- Matured sampled outcomes across 1/6/24/48h: 73311; gap abstentions: 28263. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47195616230 · **Generation:** 2905 · **Legacy run:** 47195616230
**Main quote time:** 2026-12-03T20:28:38.042737+00:00 · **Legacy report time:** 2026-12-03T20:29:27.152528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05061 | 109.20 | +0.60% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.2859 | 102.54 | +0.68% | 3.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | INJ/USD ⭐ | 6.155 | 84.10 | +0.75% | 3.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PAXG/USD | 3731.58 | 80.66 | -0.10% | 1.72x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD | 0.804 | 77.19 | -0.05% | 4.13x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | PEARL/USD | 1.5307 | 76.26 | +1.54% | 0.63x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 7 | SHX/USD ⭐ | 0.00336 | 66.92 | +0.57% | 1.01x | STRONG 78/100 | HIGH 67/100 | Watch |
| 8 | XAUT/USD | 3728.7 | 56.56 | -0.16% | 0.43x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XPL/USD | 0.0459 | 46.14 | -0.85% | 14.89x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0505 | 100.00 | +0.60% | 2.10x | 22129 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.2825 | 97.26 | +0.68% | 3.03x | 65067 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRIA/USD | 0.00262 | 85.60 | +3.02% | 2.77x | 3069 | STRONG 83/100 | EXTREME 89/100 | Do nothing |
| 4 | SHX/USD ⭐ | 0.00336 | 76.02 | +0.57% | 1.01x | 2816 | STRONG 83/100 | HIGH 67/100 | Watch |
| 5 | INJ/USD ⭐ | 6.153 | 72.95 | +0.75% | 3.16x | 15102 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, NEAR/USD, INJ/USD, SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
