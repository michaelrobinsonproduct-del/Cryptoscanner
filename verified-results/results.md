# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:26:57.044822+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47672848225
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3ae7380c709b06deae374d4bbdc00db7df94863e (atomic ledger/results publication)
**Ledger generation:** 3268 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0753 | 117.156 | 97.175 | +8.83% | +1.00% | 6.18x | 5.6 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.0081 | 117.152 | 96.840 | +6.79% | +1.06% | 2.52x | 6.3 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 158.3614 | 116.451 | 97.191 | +9.88% | +0.85% | 3.23x | 5.6 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5994 | 110.823 | 98.331 | +6.84% | +0.47% | 2.01x | 3.3 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.78146 | 110.699 | 96.444 | +6.02% | +0.40% | 2.23x | 1.4 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1456.07 | 107.745 | 99.176 | +9.65% | +0.94% | 1.38x | 1.6 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 46774.2 | 103.773 | 99.979 | +8.71% | +0.74% | 1.01x | 0.0 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 62.67 | 103.448 | 99.202 | +10.82% | +0.74% | 1.05x | 1.6 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0496244 | 100.861 | 99.637 | +11.54% | +0.96% | 0.64x | 0.7 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | QNT/USD | 118.88 | 97.764 | 93.121 | +6.37% | -0.39% | 1.66x | 9.3 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04587 | 94.325 | 92.351 | +6.33% | -0.13% | 1.26x | 2.2 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | HYPE/USD | 62.11 | 92.687 | 92.872 | +5.76% | +0.39% | 0.79x | 4.8 | 2026-12-06T16:26:49.154510+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.979 | 46774.2 | +0.74% | 1.01x |
| 2 | XDG/USD | 99.637 | 0.0496244 | +0.96% | 0.64x |
| 3 | SOL/USD | 99.202 | 62.67 | +0.74% | 1.05x |
| 4 | ETH/USD | 99.176 | 1456.07 | +0.94% | 1.38x |
| 5 | SUI/USD | 98.331 | 0.5994 | +0.47% | 2.01x |
| 6 | TAO/USD | 97.191 | 158.3614 | +0.85% | 3.23x |
| 7 | UNI/USD | 97.175 | 4.0753 | +1.00% | 6.18x |
| 8 | NEAR/USD | 96.840 | 3.0081 | +1.06% | 2.52x |
| 9 | XRP/USD | 96.444 | 0.78146 | +0.40% | 2.23x |
| 10 | QNT/USD | 93.121 | 118.88 | -0.39% | 1.66x |
| 11 | HYPE/USD | 92.872 | 62.11 | +0.39% | 0.79x |
| 12 | NIGHT/USD | 92.351 | 0.04587 | -0.13% | 1.26x |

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

- Persisted scans: 3268; predictions: 30177; observations: 1982022.
- Matured sampled outcomes across 1/6/24/48h: 84749; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 557 (sampled only; not a success-rate estimate).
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

**Writer:** 47672848225 · **Generation:** 3268 · **Legacy run:** 47672848225
**Main quote time:** 2026-12-06T16:26:57.044822+00:00 · **Legacy report time:** 2026-12-06T16:27:31.149178+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0753 | 117.16 | +1.00% | 6.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.0081 | 117.15 | +1.06% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 158.3614 | 116.45 | +0.85% | 3.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5994 | 110.82 | +0.47% | 2.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.78146 | 110.70 | +0.40% | 2.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1456.07 | 107.74 | +0.94% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 46774.2 | 103.77 | +0.74% | 1.01x | STRONG 95/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD ⭐ | 62.67 | 103.45 | +0.74% | 1.05x | STRONG 95/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0496244 | 100.86 | +0.96% | 0.64x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 10 | QNT/USD | 118.88 | 97.76 | -0.39% | 1.66x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 11 | NIGHT/USD | 0.04587 | 94.32 | -0.13% | 1.26x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | HYPE/USD | 62.11 | 92.69 | +0.39% | 0.79x | STRONG 76/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1457.35 | 100.00 | +0.94% | 1.38x | 71018 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD | 7.68189 | 100.00 | +0.73% | 2.73x | 15902 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46820.9 | 100.00 | +0.74% | 1.01x | 232040 | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78229 | 100.00 | +0.40% | 2.23x | 55084 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5994 | 98.80 | +0.47% | 2.01x | 16293 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 4.0746 | 98.71 | +1.00% | 6.18x | 13801 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 62.75 | 96.06 | +0.74% | 1.05x | 63931 | STRONG 93/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD ⭐ | 158.5077 | 95.56 | +0.85% | 3.23x | 14705 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | NEAR/USD ⭐ | 3.0051 | 94.26 | +1.06% | 2.52x | 29283 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 10 | STRK/USD | 0.06677 | 89.04 | +0.73% | 1.46x | 34752 | STRONG 80/100 | HIGH 67/100 | Watch |

**Same-run overlap:** UNI/USD, NEAR/USD, TAO/USD, SUI/USD, XRP/USD, ETH/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
