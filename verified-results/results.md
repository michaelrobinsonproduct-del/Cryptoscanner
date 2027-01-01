# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T03:31:51.864451+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53081881759
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 317e4af830d9b417d394b6c8c7d273806274f1dd (atomic ledger/results publication)
**Ledger generation:** 6113 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006574 | 97.418 | 71.300 | +9.91% | +2.22% | 3.64x | 9.1 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.07782 | 69.553 | 56.657 | +0.88% | -0.42% | 3.10x | 9.0 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 398.97 | 65.485 | 51.203 | +0.85% | +0.08% | 2.39x | 3.0 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74112 | 56.943 | 56.754 | +0.32% | -0.00% | 1.02x | 0.9 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VVV/USD | 35.09 | 56.891 | 56.677 | +1.01% | +0.60% | 0.72x | 10.8 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 59.92 | 55.893 | 56.392 | +0.32% | -0.17% | 1.03x | 1.7 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DOT/USD | 0.524 | 54.658 | 40.230 | +0.48% | -0.11% | 2.64x | 1.9 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 70.16 | 52.804 | 56.087 | +0.26% | -0.23% | 0.79x | 1.4 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TAO/USD | 153.826 | 52.516 | 56.131 | +0.87% | +0.40% | 0.44x | 9.9 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ONDO/USD | 0.13734 | 46.067 | 48.265 | +2.23% | -0.61% | 1.09x | 10.2 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | TIA/USD | 0.2469 | 35.769 | 41.984 | +1.81% | +0.00% | 0.38x | 4.1 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | INJ/USD | 4.994 | 35.734 | 36.914 | +0.34% | -0.02% | 0.89x | 6.0 | 2027-01-01T03:31:45.678285+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 71.300 | 0.006574 | +2.22% | 3.64x |
| 2 | XRP/USD | 56.754 | 0.74112 | -0.00% | 1.02x |
| 3 | VVV/USD | 56.677 | 35.09 | +0.60% | 0.72x |
| 4 | STRK/USD | 56.657 | 0.07782 | -0.42% | 3.10x |
| 5 | SOL/USD | 56.392 | 59.92 | -0.17% | 1.03x |
| 6 | TAO/USD | 56.131 | 153.826 | +0.40% | 0.44x |
| 7 | HYPE/USD | 56.087 | 70.16 | -0.23% | 0.79x |
| 8 | XMR/USD | 51.203 | 398.97 | +0.08% | 2.39x |
| 9 | ONDO/USD | 48.265 | 0.13734 | -0.61% | 1.09x |
| 10 | TIA/USD | 41.984 | 0.2469 | +0.00% | 0.38x |
| 11 | DOT/USD | 40.230 | 0.524 | -0.11% | 2.64x |
| 12 | INJ/USD | 36.914 | 4.994 | -0.02% | 0.89x |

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

- Persisted scans: 6113; predictions: 59261; observations: 3691921.
- Matured sampled outcomes across 1/6/24/48h: 183535; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1363 (sampled only; not a success-rate estimate).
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

**Writer:** 53081881759 · **Generation:** 6113 · **Legacy run:** 53081881759
**Main quote time:** 2027-01-01T03:31:51.864451+00:00 · **Legacy report time:** 2027-01-01T03:32:44.373503+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006574 | 97.42 | +2.22% | 3.64x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | STRK/USD | 0.07782 | 69.55 | -0.42% | 3.10x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD ⭐ | 398.97 | 65.48 | +0.08% | 2.39x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD | 0.74112 | 56.94 | -0.00% | 1.02x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | VVV/USD | 35.09 | 56.89 | +0.60% | 0.72x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 59.92 | 55.89 | -0.17% | 1.03x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | DOT/USD | 0.524 | 54.66 | -0.11% | 2.64x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 70.16 | 52.80 | -0.23% | 0.79x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | TAO/USD | 153.826 | 52.52 | +0.40% | 0.44x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | ONDO/USD | 0.13734 | 46.07 | -0.61% | 1.09x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | TIA/USD | 0.2469 | 35.77 | +0.00% | 0.38x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 12 | INJ/USD | 4.994 | 35.73 | -0.02% | 0.89x | WEAK 23/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006591 | 85.19 | +2.22% | 3.64x | 3614 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | XMR/USD ⭐ | 399 | 52.11 | +0.08% | 2.39x | 6120 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DRIFT/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
