# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:49:12.567100+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49654988411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 48697a84512d2fe4b3c5dd02660988af4f7b8358 (atomic ledger/results publication)
**Ledger generation:** 4298 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.479 | 119.840 | 92.206 | +9.10% | +2.53% | 3.61x | 6.0 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09972 | 100.651 | 95.490 | +9.58% | +1.00% | 1.02x | 9.0 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04495 | 93.641 | 73.972 | +6.19% | +2.45% | 1.74x | 26.7 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.0639 | 85.636 | 70.614 | +2.53% | +0.00% | 6.63x | 4.1 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.3 | 84.018 | 81.558 | +3.91% | +0.00% | 1.25x | 1.6 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.07303 | 77.333 | 68.789 | +4.40% | -0.31% | 2.01x | 4.1 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CRV/USD | 0.12274 | 72.702 | 68.163 | +5.27% | -0.70% | 1.80x | 10.6 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.6151 | 72.593 | 78.607 | +11.06% | -0.34% | 0.57x | 6.2 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8799 | 70.789 | 55.660 | +2.30% | +0.03% | 13.33x | 4.1 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1403.71 | 68.971 | 65.159 | +1.46% | -0.02% | 1.39x | 0.1 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DRV/USD | 0.3082 | 68.534 | 72.519 | +8.10% | +0.01% | 0.60x | 8.8 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.3528 | 63.889 | 70.530 | +2.49% | +0.09% | 0.29x | 3.8 | 2026-12-15T21:49:04.521465+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.490 | 0.09972 | +1.00% | 1.02x |
| 2 | VVV/USD | 92.206 | 23.479 | +2.53% | 3.61x |
| 3 | HYPE/USD | 81.558 | 63.3 | +0.00% | 1.25x |
| 4 | PEARL/USD | 78.607 | 1.6151 | -0.34% | 0.57x |
| 5 | STRK/USD | 73.972 | 0.04495 | +2.45% | 1.74x |
| 6 | DRV/USD | 72.519 | 0.3082 | +0.01% | 0.60x |
| 7 | LINK/USD | 70.614 | 7.0639 | +0.00% | 6.63x |
| 8 | NEAR/USD | 70.530 | 2.3528 | +0.09% | 0.29x |
| 9 | CC/USD | 68.789 | 0.07303 | -0.31% | 2.01x |
| 10 | CRV/USD | 68.163 | 0.12274 | -0.70% | 1.80x |
| 11 | ETH/USD | 65.159 | 1403.71 | -0.02% | 1.39x |
| 12 | UNI/USD | 55.660 | 3.8799 | +0.03% | 13.33x |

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

- Persisted scans: 4298; predictions: 41488; observations: 2599036.
- Matured sampled outcomes across 1/6/24/48h: 122645; gap abstentions: 38456. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49654988411 · **Generation:** 4298 · **Legacy run:** 49654988411
**Main quote time:** 2026-12-15T21:49:12.567100+00:00 · **Legacy report time:** 2026-12-15T21:49:41.253018+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.479 | 119.84 | +2.53% | 3.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09972 | 100.65 | +1.00% | 1.02x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04495 | 93.64 | +2.45% | 1.74x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 4 | LINK/USD | 7.0639 | 85.64 | +0.00% | 6.63x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 63.3 | 84.02 | +0.00% | 1.25x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.07303 | 77.33 | -0.31% | 2.01x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | CRV/USD | 0.12274 | 72.70 | -0.70% | 1.80x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 8 | PEARL/USD | 1.6151 | 72.59 | -0.34% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | UNI/USD | 3.8799 | 70.79 | +0.03% | 13.33x | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD | 1403.71 | 68.97 | -0.02% | 1.39x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | DRV/USD | 0.3082 | 68.53 | +0.01% | 0.60x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 12 | NEAR/USD | 2.3528 | 63.89 | +0.09% | 0.29x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.491 | 100.00 | +2.53% | 3.61x | 9749 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04509 | 88.74 | +2.45% | 1.74x | 9664 | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09988 | 88.06 | +1.00% | 1.02x | 13706 | STRONG 84/100 | HIGH 68/100 | Watch |
| 4 | PONS/USD | 0.14 | 72.78 | +0.36% | 1.23x | 4414 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** VVV/USD, ALGO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
