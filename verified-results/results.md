# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T00:42:43.539643+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53063011377
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 328d272009912e22212e6ad89a46611c268d62d6 (atomic ledger/results publication)
**Ledger generation:** 6101 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5514 | 50.480 | 57.026 | +0.42% | -0.29% | 0.49x | 1.8 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | SEI/USD | 0.02973 | 45.748 | 30.915 | +0.61% | -0.03% | 8.52x | 10.1 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07741 | 41.863 | 45.160 | +0.35% | -0.41% | 0.87x | 24.6 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | SHIB/USD | 2.968e-06 | 34.680 | 33.867 | +0.34% | +0.13% | 1.01x | 6.7 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2437 | 24.733 | 32.739 | +0.49% | +0.00% | 0.20x | 4.1 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | WLD/USD | 0.2267 | 24.171 | 32.008 | +0.49% | -0.13% | 0.28x | 17.7 | 2027-01-01T00:42:35.390129+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 57.026 | 0.5514 | -0.29% | 0.49x |
| 2 | STRK/USD | 45.160 | 0.07741 | -0.41% | 0.87x |
| 3 | SHIB/USD | 33.867 | 2.968e-06 | +0.13% | 1.01x |
| 4 | TIA/USD | 32.739 | 0.2437 | +0.00% | 0.20x |
| 5 | WLD/USD | 32.008 | 0.2267 | -0.13% | 0.28x |
| 6 | SEI/USD | 30.915 | 0.02973 | -0.03% | 8.52x |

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

- Persisted scans: 6101; predictions: 59151; observations: 3684654.
- Matured sampled outcomes across 1/6/24/48h: 183006; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1342 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53063011377 · **Generation:** 6101 · **Legacy run:** 53063011377
**Main quote time:** 2027-01-01T00:42:43.539643+00:00 · **Legacy report time:** 2027-01-01T00:43:21.818719+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5514 | 50.48 | -0.29% | 0.49x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | SEI/USD | 0.02973 | 45.75 | -0.03% | 8.52x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 3 | STRK/USD | 0.07741 | 41.86 | -0.41% | 0.87x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | SHIB/USD | 2.968e-06 | 34.68 | +0.13% | 1.01x | WEAK 42/100 | HIGH 67/100 | Watch |
| 5 | TIA/USD | 0.2437 | 24.73 | +0.00% | 0.20x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | WLD/USD | 0.2267 | 24.17 | -0.13% | 0.28x | WEAK 12/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
