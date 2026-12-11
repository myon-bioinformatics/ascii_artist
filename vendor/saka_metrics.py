"""SakAnalytics — データから、まだ見ぬ構造を。 汎用統計の正規実装（標準ライブラリのみ）

題材を問わない計算だけを置く。チーム×シーズンの指標（試合の記録から作る表）は sakalib/team_season.py。

  📐 check_eps / lift   値がちょうど境界にあるかを見つけ、頼まれたときだけ ε だけ持ち上げる（下の説明）
  📊 describe            件数・和・平均・中央値・最小・最大・母標準偏差
  validate_numeric_matrix / matrix_summary / normalize_matrix  数値行列の検証・集計・正規化
  correlation_matrix     共通観測行の相関・標本共分散行列
  correlation_summary    Pearson・Spearman相関、対応欠測、任意のFisher区間
  paired_sample_summary  対応のある観測・差分・分位点・方向別件数・未観測を集計
  paired_band_summary    2軸の3区分・境界・9領域・欠測を集計
  conditional_observed_proportion  条件別の観測率・欠測・範囲
  pythagorean_balance    明示指数による非負量の比率（確率と同一視しない）
  observed_proportion    分子・観測済み分母・総数から率と未観測数を返す
  weighted_observed_proportion  明示した母集団の重み・観測から件数と重みの率・網羅率を返す
  observed_density       非負件数を観測量で割る（1を超える密度、未観測とゼロの区別）
  ⚖️ compare / boundary  2 組の比較と、境界の判定（CLI）
  📈 scale               非負の列を対数または線形に換算（log_scale / linear_scale / adjust_narrow / round_score）
  Signal processing now lives in SciSeqInfSuites (ssislib.signal).

  python sakanalytics.py describe 1 2 3
  python sakanalytics.py compare --before 1 2 --after 2 3
  python sakanalytics.py boundary 0 --lo 0 --eps 1e-6
  python sakanalytics.py scale 1 10 --anchor 10
  python sakanalytics.py scale --linear --factor 0.97 3 4

ε as a symbol: one place that detects a value sitting exactly on a boundary and, only when asked, lifts it by ε.

The value of ε and how to treat a lifted value afterwards are not decided. So:

* nothing here chooses a number: ``eps`` is always passed in by the caller, and ``None`` (the default everywhere) means
  "do not lift". With ``eps=None`` every output is what it was before; the boundary is still detected and counted.
* a lifted value is always reported next to the original (``lift`` returns ``(value, hit)``; the sites keep the cells or
  rows that were lifted), so the result can be re-read, or redone with another ε, once the handling is decided.

What is lifted: a value that is a *boundary of a parameter or of a table* and sits there exactly, so that a formula
further on degenerates. Today that is the undamped wave λ = 0 (team_season.wave_basis) and a zero cell of a real 2x2
table (moshimo_box.anchor, where it makes a rate exactly 0 or 1 and its logit infinite).

What is not lifted, on purpose:

* 0/0, an empty row or column: the quantity is undefined, not small. It stays null / "no unit".
* a true zero in the data, or a value that is correctly 0 (sin(0) = 0 for the first point of a wave: the angle is not a
  boundary of anything).
* the denominator of a noisy ratio (k_eff = logit / log(RF/RA)): lifting it pulls the value toward a fake number, so it
  stays null behind a named threshold (K_EFF_MIN_LOG_RATIO).

``lift`` tests ``x == bound`` exactly. A near-zero that is not exactly on the bound is the business of the named
tolerances (team_season.TOLERANCES), not of ε.
"""
from __future__ import annotations

import math


class EpsilonError(ValueError):
    pass


def check_eps(eps, name: str = "eps") -> float | None:
    """``None`` (do not lift) or a finite number strictly greater than 0. There is no default value."""
    if eps is None:
        return None
    if isinstance(eps, bool) or not isinstance(eps, (int, float)) or not math.isfinite(eps) or eps <= 0:
        raise EpsilonError(f"{name} must be None or a finite number greater than 0, got {eps!r}")
    return float(eps)


def lift(x: float, eps: float | None, *, lo: float | None = None, hi: float | None = None) -> tuple[float, bool]:
    """``(value, hit)``: ``hit`` is True when ``x`` is exactly on ``lo`` or ``hi``.

    With ``eps`` the value is moved inside by ε (``lo + eps`` or ``hi - eps``); with ``eps=None`` it is returned as it
    was, so a caller can detect the boundary without lifting. Other values pass through untouched.
    """
    eps = check_eps(eps)
    if lo is None and hi is None:
        raise EpsilonError("lift needs a bound: lo, hi or both")
    if None not in (lo, hi) and eps is not None and not 2 * eps < hi - lo:
        raise EpsilonError(f"eps={eps:g} does not fit inside [{lo}, {hi}]")
    if lo is not None and x == lo:
        return (lo if eps is None else lo + eps), True
    if hi is not None and x == hi:
        return (hi if eps is None else hi - eps), True
    return x, False

def parse_numbers(chunks):
    values = []
    # Rejoin shell-split arguments so `1, 2` works without quotes.
    for line in " ".join(chunks).splitlines():
        for field in line.split(","):
            if not field.strip():
                raise ValueError("empty value in input; remove missing fields")
            for token in field.split():
                try:
                    number = float(token)
                except ValueError:
                    raise ValueError("invalid number: " + repr(token)) from None
                if not math.isfinite(number):
                    raise ValueError("number must be finite: " + repr(token))
                values.append(number)
    if not values:
        raise ValueError("provide at least one number")
    return values


def read_csv_column(path, column):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return _csv_values(stream, column)


def _csv_values(stream, column):
    import csv
    rows = csv.DictReader(stream)
    if not rows.fieldnames or column not in rows.fieldnames:
        raise ValueError("CSV column not found: " + repr(column))
    if len(set(rows.fieldnames)) != len(rows.fieldnames):
        raise ValueError("duplicate CSV column names")
    values = []
    for line, row in enumerate(rows, 2):
        cell = row.get(column)
        if cell is None or not cell.strip():
            raise ValueError("missing value in CSV row " + str(line))
        try:
            number = float(cell.strip())
        except ValueError:
            raise ValueError("invalid number in CSV row " + str(line) + ": " + repr(cell)) from None
        if not math.isfinite(number):
            raise ValueError("non-finite number in CSV row " + str(line))
        values.append(number)
    return values


def describe(values):
    import statistics
    if not values or any(not math.isfinite(v) for v in values):
        raise ValueError("provide at least one finite number")
    return {"count": len(values), "sum": sum(values), "mean": statistics.mean(values),
            "median": statistics.median(values), "min": min(values), "max": max(values),
            "population_stddev": statistics.pstdev(values)}




def correlation_summary(x, y, *, method="pearson", confidence_level=None):
    """Describe aligned paired measurements using stdlib Pearson or Spearman.

    Pairwise exclude only explicit None; reject nonfinite, Boolean and unequal
    inputs. A constant axis or fewer than two pairs has undefined correlation.
    Optional Fisher z interval is approximate and assumes independent pairs
    from a bivariate normal population; callers must justify those assumptions.
    It is available for Pearson with n > 3 and abs(r) < 1 only.
    """
    import statistics

    if method not in ("pearson", "spearman"):
        raise ValueError("method must be pearson or spearman")
    if confidence_level is not None:
        _require_finite(confidence_level, "confidence_level")
        if method != "pearson" or not 0 < confidence_level < 1:
            raise ValueError("Fisher confidence_level requires Pearson and 0 < level < 1")
    a, b = [], []
    missing = {"x": 0, "y": 0, "both": 0}
    for left, right in zip(x, y, strict=True):
        for value in (left, right):
            if value is not None:
                _require_finite(value, "paired observation")
        if left is None or right is None:
            side = "both" if left is None and right is None else ("x" if left is None else "y")
            missing[side] += 1
        else:
            a.append(left)
            b.append(right)
    n = len(a)
    r, interval = None, None
    if n < 2:
        status = "insufficient_pairs"
    elif min(a) == max(a) or min(b) == max(b):
        status = "constant_axis"
    else:
        status = "ok"
        try:
            r = statistics.correlation(a, b, method="linear" if method == "pearson" else "ranked")
        except (OverflowError, statistics.StatisticsError) as exc:
            raise ValueError("correlation cannot be computed at this numeric scale") from exc
        if not math.isfinite(r) or not -1 <= r <= 1:
            raise ValueError("correlation outside finite [-1, 1]")
        if confidence_level is not None and n > 3 and abs(r) < 1:
            critical = -statistics.NormalDist().inv_cdf((1-confidence_level)/2)
            z, half_width = math.atanh(r), critical/math.sqrt(n-3)
            interval = [math.tanh(z-half_width), math.tanh(z+half_width)]
    return {"method": method, "status": status, "total_pairs": n + sum(missing.values()),
            "matched_pairs": n, "missing": missing, "r": r,
            "fisher_confidence_level": confidence_level, "fisher_interval": interval}


def validate_numeric_matrix(matrix, *, allow_missing=False, max_rows=None, max_columns=None):
    """Return detached row-major finite numeric rows, without coercing values.

    A nonempty rectangular list of lists is required. None is an explicit
    missing value only when enabled. Optional size bounds are caller policy;
    JSON integer precision, labels, color ranges and factor shapes are not
    statistical requirements and belong to their respective consumers.
    """
    if type(allow_missing) is not bool:
        raise ValueError("allow_missing must be boolean")
    for bound in (max_rows, max_columns):
        if bound is not None and (type(bound) is not int or bound < 1):
            raise ValueError("matrix dimension limits must be positive integers")
    if type(matrix) is not list or not matrix or type(matrix[0]) is not list or not matrix[0]:
        raise ValueError("matrix must be a nonempty rectangular list")
    width = len(matrix[0])
    if ((max_rows is not None and len(matrix) > max_rows)
            or (max_columns is not None and width > max_columns)):
        raise ValueError("matrix exceeds dimension limits")
    result = []
    for row in matrix:
        if type(row) is not list or len(row) != width:
            raise ValueError("matrix must be rectangular")
        for value in row:
            if value is None and allow_missing:
                continue
            try:
                if type(value) not in (int, float) or not math.isfinite(value):
                    raise ValueError("matrix requires finite numeric values")
            except OverflowError as exc:
                raise ValueError("matrix number out of finite range") from exc
        result.append(row[:])
    return result


def matrix_summary(matrix, *, allow_missing=False, max_rows=None, max_columns=None):
    """Describe cells, rows and columns with the same explicit missing policy.

    Frequencies use numeric equality (e.g. 1 equals 1.0); proportions use
    observed cells as denominator. An unobserved axis has no numeric summary.
    No color, bin, pass/fail or measurement provenance is inferred.
    """
    from collections import Counter

    rows = validate_numeric_matrix(matrix, allow_missing=allow_missing,
                                   max_rows=max_rows, max_columns=max_columns)

    def summarize(values):
        known = [v for v in values if v is not None]
        summary = describe(known) if known else None
        if summary is not None and any(not math.isfinite(v) for v in summary.values()):
            raise ValueError("nonfinite matrix summary")
        return {"total": len(values), "observed": len(known),
                "missing": len(values)-len(known), "summary": summary}

    cells = [v for row in rows for v in row]
    known = [v for v in cells if v is not None]
    counts = Counter(known)
    return {"shape": [len(rows), len(rows[0])],
            "cells": summarize(cells),
            "rows": [summarize(row) for row in rows],
            "columns": [summarize(col) for col in zip(*rows, strict=True)],
            "frequencies": [{"value": value, "count": count,
                             "proportion": count/len(known)}
                            for value, count in sorted(counts.items())]}


def normalize_matrix(matrix, *, method, axis="all", allow_missing=False,
                     max_rows=None, max_columns=None):
    """Explicit min-max or population z-score normalization, never implicit.

    axis is all, row or column. None remains missing; a constant or entirely
    missing group has undefined normalized values (None), with its own
    status. Location and scale describe the observed group; source is intact.
    No clipping or imputation. Results must be finite.
    """
    if method not in ("minmax", "zscore") or axis not in ("all", "row", "column"):
        raise ValueError("expected minmax/zscore and all/row/column")
    source = validate_numeric_matrix(matrix, allow_missing=allow_missing,
                                     max_rows=max_rows, max_columns=max_columns)
    h, w = len(source), len(source[0])
    if axis == "all":
        groups = [[(i, j) for i in range(h) for j in range(w)]]
    elif axis == "row":
        groups = [[(i, j) for j in range(w)] for i in range(h)]
    else:
        groups = [[(i, j) for i in range(h)] for j in range(w)]
    result = [[None]*w for _ in range(h)]
    metadata = []
    for group in groups:
        known = [source[i][j] for i, j in group if source[i][j] is not None]
        location = scale = None
        status = "unobserved"
        if known:
            summary = describe(known)
            location = summary["min"] if method == "minmax" else summary["mean"]
            scale = (summary["max"]-summary["min"] if method == "minmax"
                     else summary["population_stddev"])
            if not math.isfinite(location) or not math.isfinite(scale):
                raise ValueError("nonfinite normalization parameters")
            status = "constant" if min(known) == max(known) else "ok"
            if status == "ok":
                if scale <= 0:
                    raise ValueError("normalization scale underflow")
                for i, j in group:
                    value = source[i][j]
                    if value is not None:
                        result[i][j] = _require_finite((value-location)/scale, "normalized value")
        metadata.append({"observed": len(known), "missing": len(group)-len(known),
                         "location": location, "scale": scale, "status": status})
    return {"matrix": result, "method": method, "axis": axis, "groups": metadata}


def correlation_matrix(columns, *, method="pearson"):
    """Correlation and raw-value sample covariance on one complete-case cohort.

    columns maps unique nonblank names to aligned numeric iterables. Any row
    with an explicit None is omitted from *all* cells; report the omitted count.
    Validate even values in omitted rows. Matrices preserve input column order,
    are symmetric and use the same rows throughout (not pairwise deletion).
    Sample covariance uses n-1, including when method is Spearman; Spearman
    changes only the correlation matrix. Undefined cells are None, not zero.
    No significance test or independence assumption is inferred.
    """
    import statistics
    from collections.abc import Mapping

    if method not in ("pearson", "spearman"):
        raise ValueError("method must be pearson or spearman")
    if (not isinstance(columns, Mapping) or not columns
            or any(type(name) is not str or not name.strip() for name in columns)):
        raise ValueError("columns must map nonblank names to aligned numeric iterables")
    names = list(columns)
    complete = [[] for _ in names]
    total = missing = 0
    for row in zip(*(columns[name] for name in names), strict=True):
        total += 1
        for value in row:
            if value is not None:
                _require_finite(value, "matrix observation")
        if None in row:
            missing += 1
            continue
        for column, value in zip(complete, row, strict=True):
            column.append(value)
    n = total - missing
    size = len(names)
    correlations = [[None]*size for _ in names]
    covariances = [[None]*size for _ in names]
    if n >= 2:
        for i, x in enumerate(complete):
            for j in range(i, size):
                y = complete[j]
                r = correlation_summary(x, y, method=method)["r"]
                try:
                    cov = _require_finite(statistics.covariance(x, y), "sample covariance")
                except (OverflowError, statistics.StatisticsError) as exc:
                    raise ValueError("covariance cannot be computed at this numeric scale") from exc
                correlations[i][j] = correlations[j][i] = r
                covariances[i][j] = covariances[j][i] = cov
    return {"columns": names, "method": method, "missing_policy": "complete_case",
            "total_rows": total, "matched_rows": n, "missing_rows": missing,
            "correlation": correlations, "sample_covariance": covariances}


def paired_sample_summary(pairs):
    """Describe matched observations without imputing missing measurements.

    Each pair is (nonempty unique sample_id, baseline, candidate). Values
    are finite numbers in the same unit, or None for an unobserved side.
    The caller establishes comparable conditions and assigns sample IDs.
    Percentiles are empirical nearest-rank order statistics (no interpolation).
    Direction counts and difference_mass describe candidate minus baseline,
    not pass/fail. Negative mass is a nonnegative magnitude.
    """
    baseline, candidate, delta = [], [], []
    missing = {"baseline": [], "candidate": [], "both": []}
    seen = set()
    less = equal = greater = 0
    for pair in pairs:
        if not isinstance(pair, (tuple, list)) or len(pair) != 3:
            raise ValueError("expected (sample_id, baseline, candidate)")
        sample_id, before, after = pair
        if type(sample_id) is not str or not sample_id.strip() or sample_id in seen:
            raise ValueError("sample IDs must be nonempty and unique")
        seen.add(sample_id)
        for value in (before, after):
            if value is not None:
                _require_finite(value, "observation")
        if before is None or after is None:
            side = "both" if before is None and after is None else (
                "baseline" if before is None else "candidate")
            missing[side].append(sample_id)
            continue
        difference = _require_finite(after - before, "paired difference")
        baseline.append(before)
        candidate.append(after)
        delta.append(difference)
        less += after < before
        equal += after == before
        greater += after > before

    def summarize(values):
        if not values:
            return None
        result = describe(values)
        ordered = sorted(values)
        n = len(ordered)
        percentiles = {str(p): ordered[(p*n+99)//100-1]
                       for p in (25, 50, 75, 95, 99)}
        result["nearest_rank_percentiles"] = percentiles
        result["iqr"] = _require_finite(percentiles["75"] - percentiles["25"], "IQR")
        for name, value in result.items():
            if name != "nearest_rank_percentiles":
                _require_finite(value, name)
        return result

    total, matched = len(seen), len(delta)

    def magnitude(values):
        values = list(values)
        try:
            value = sum(values) if all(type(v) is int for v in values) else math.fsum(values)
            return _require_finite(value, "difference magnitude")
        except OverflowError as error:
            raise ValueError("difference magnitude must be finite") from error

    mass = ({"positive": magnitude(v for v in delta if v > 0),
             "negative": magnitude(-v for v in delta if v < 0)}
            if matched else None)
    return {"total_pairs": total, "matched_pairs": matched,
            "difference_mass": mass,
            "missing": missing,
            "coverage": observed_proportion(matched, total, total),
            "baseline": summarize(baseline), "candidate": summarize(candidate),
            "difference": summarize(delta),
            "directions": {name: observed_proportion(count, matched, total)
                           for name, count in (("less", less), ("equal", equal),
                                               ("greater", greater))}}


def paired_band_summary(pairs, *, x_cuts=None, y_cuts=None, min_pairs=3):
    """Classify comparable paired observations on two independent numeric axes.

    Each row is (unique ID, x, y), with None for unobserved values.
    Automatic cuts are inclusive sample terciles of complete pairs only;
    explicit two-cut sequences allow a fixed reference cohort over time.
    Both boundaries are included in the middle band, so tied values are
    never separated. The center line bisects the middle band for display.
    A missing pair or insufficient automatic reference is not a low band.
    The caller establishes comparable units, population and interpretation.
    """
    import statistics

    if type(min_pairs) is not int or min_pairs < 3:
        raise ValueError("min_pairs must be an integer >= 3")

    def axis(values, cuts):
        if cuts is None:
            if len(values) < min_pairs:
                return None
            cuts = statistics.quantiles(values, n=3, method="inclusive")
            basis = "inclusive_terciles"
        else:
            if not isinstance(cuts, (tuple, list)) or len(cuts) != 2:
                raise ValueError("cuts must contain two finite numbers")
            basis = "fixed"
        lo, hi = (_require_finite(value, "band cut") for value in cuts)
        if lo > hi:
            raise ValueError("band cuts must be nondecreasing")
        return {"lower": lo, "center": lo / 2 + hi / 2, "upper": hi, "basis": basis}

    observed, seen = [], set()
    for row in pairs:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            raise ValueError("expected (sample_id, x, y)")
        sample_id, x, y = row
        if type(sample_id) is not str or not sample_id.strip() or sample_id in seen:
            raise ValueError("sample IDs must be nonempty and unique")
        seen.add(sample_id)
        for value in (x, y):
            if value is not None:
                _require_finite(value, "observation")
        observed.append((sample_id, x, y))

    matched = [(x, y) for _, x, y in observed if x is not None and y is not None]
    x_axis = axis([x for x, _ in matched], x_cuts)
    y_axis = axis([y for _, y in matched], y_cuts)
    labels = ("low", "middle", "high")
    matrix = [[0 for _ in labels] for _ in labels]

    def band(value, limits):
        return 0 if value < limits["lower"] else 2 if value > limits["upper"] else 1

    rows = []
    for sample_id, x, y in observed:
        row = {"id": sample_id, "x": x, "y": y, "x_band": None, "y_band": None}
        if x is None or y is None:
            row["state"] = "unobserved"
        elif x_axis is None or y_axis is None:
            row["state"] = "insufficient_reference"
        else:
            i, j = band(x, x_axis), band(y, y_axis)
            row.update(x_band=labels[i], y_band=labels[j], state="classified")
            matrix[j][i] += 1
        rows.append(row)
    return {"x_axis": x_axis, "y_axis": y_axis, "bands": list(labels),
            "matrix": matrix, "matrix_order": "y_ascending_x_ascending",
            "rows": rows, "matched_pairs": len(matched), "total_pairs": len(observed),
            "classified_pairs": sum(sum(row) for row in matrix),
            "coverage": observed_proportion(len(matched), len(observed), len(observed))}


def combination_space_size(n: int, *, min_order: int = 1, max_order: int) -> int:
    """Count unordered subsets of distinct items within inclusive size bounds.

    Counts are exact integers; orders above n contribute zero. No enumeration,
    trial selection, weights, budget policy or acceptance verdict is performed.
    An empty subset is counted only if min_order is zero.
    """
    if any(type(value) is not int or value < 0 for value in (n, min_order, max_order)):
        raise ValueError("combination sizes must be nonnegative integers")
    if min_order > max_order:
        raise ValueError("min_order must not exceed max_order")
    return sum(math.comb(n, order) for order in range(min_order, min(n, max_order) + 1))


def observed_proportion(numerator: int, denominator: int, total: int) -> dict:
    """Summarize a counted proportion without treating unobserved units as failures.

    Require exact integer counts, 0 <= numerator <= denominator <= total.
    The rate is undefined (None) when no units were observed. No threshold or
    completeness policy is chosen here; the caller owns the interpretation.
    """
    if any(type(value) is not int for value in (numerator, denominator, total)):
        raise ValueError("proportion counts must be integers")
    if not 0 <= numerator <= denominator <= total:
        raise ValueError("require 0 <= numerator <= denominator <= total")
    return {"numerator": numerator, "denominator": denominator, "total": total,
            "inconclusive": total - denominator,
            "rate": numerator / denominator if denominator else None}


def conditional_observed_proportion(observations):
    """Empirical outcome proportions stratified by an explicitly observed condition.

    Each row is (unique sample_id, condition, outcome). The latter two
    are True, False or None. Unknown condition membership is not assigned
    to either known stratum. For each known stratum report the observed
    rate and finite-sample bounds if missing outcomes could be either
    True or False. These are identification bounds, not confidence
    intervals or predictions for new observations.
    """
    labels = {True: "true", False: "false", None: "unknown"}
    cells = {label: dict.fromkeys(labels.values(), 0) for label in labels.values()}
    seen = set()
    for row in observations:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            raise ValueError("expected (sample_id, condition, outcome)")
        sample_id, condition, outcome = row
        if type(sample_id) is not str or not sample_id.strip() or sample_id in seen:
            raise ValueError("sample IDs must be nonempty and unique")
        if any(value is not None and type(value) is not bool for value in (condition, outcome)):
            raise ValueError("condition and outcome must be True, False or None")
        seen.add(sample_id)
        cells[labels[condition]][labels[outcome]] += 1

    def summarize(counts):
        total = sum(counts.values())
        result = observed_proportion(counts["true"], counts["true"]+counts["false"], total)
        result["bounds"] = {"lower": counts["true"]/total if total else None,
                            "upper": (counts["true"]+counts["unknown"])/total if total else None}
        return result

    return {"total": len(seen), "cells": cells,
            "given_true": summarize(cells["true"]),
            "given_false": summarize(cells["false"]),
            "unknown_condition": sum(cells["unknown"].values())}


def pythagorean_balance(favorable, adverse, *, exponent):
    """Power-ratio balance of two nonnegative magnitudes in the same unit.

    The exponent is explicitly supplied by the caller. Scaling by the
    larger magnitude avoids overflow in the individual powers. Both zero
    is undefined (None), not an invented neutral probability.
    This is a descriptive score unless a domain model has been calibrated.
    """
    try:
        favorable = _require_nonneg(favorable, "favorable")
        adverse = _require_nonneg(adverse, "adverse")
        exponent = _require_nonneg(exponent, "exponent")
    except OverflowError as error:
        raise ValueError("balance inputs must be finite") from error
    if exponent == 0:
        raise ValueError("exponent must be positive")
    if favorable == adverse == 0:
        return None
    if favorable == 0:
        return 0.0
    if adverse == 0:
        return 1.0
    smaller, larger = min(favorable, adverse), max(favorable, adverse)
    ratio = smaller / larger
    # A tiny ratio may underflow before exponentiation even when its power
    # is representable. Close magnitudes need log1p to preserve their gap.
    if ratio >= 0.5:
        log_ratio = math.log1p((smaller - larger) / larger)
    elif ratio < 2**-1022:
        log_ratio = math.log(smaller) - math.log(larger)
    else:
        log_ratio = math.log(ratio)
    power = math.exp(exponent * log_ratio)
    return 1/(1+power) if favorable >= adverse else power/(1+power)


def weighted_observed_proportion(weights, observations) -> dict:
    """Count a declared population and its observed outcomes, with given weights.

    Both inputs are mappings with nonempty string IDs. ``weights`` declares
    every unit and its finite nonnegative weight; ``observations`` supplies
    True/False for conclusive outcomes and None (or an absent ID) for unknowns.
    The caller resolves retries, duplicate records, domain states and weights
    before passing mappings: constructing a mapping already loses duplicate
    keys. Observations outside the declared population are rejected.

    ``rate`` divides successful units by conclusive units; ``*_coverage``
    divides conclusive units by the entire population. Counts and weights are
    reported separately. Zero weights still count, and zero denominators stay
    None. No threshold, pass/fail policy, evidence validation or CI scheduling
    is chosen here. Weight sums and ratios use floating-point arithmetic.
    """
    from collections.abc import Mapping

    for name, mapping in (("weights", weights), ("observations", observations)):
        if not isinstance(mapping, Mapping):
            raise ValueError(name + " must be a mapping")
        if any(not isinstance(key, str) or not key.strip() for key in mapping):
            raise ValueError(name + " IDs must be nonempty strings")
    if observations.keys() - weights.keys():
        raise ValueError("observations contain undeclared IDs")
    if any(value is not None and type(value) is not bool for value in observations.values()):
        raise ValueError("observations must be True, False or None")

    try:
        declared = {key: _require_nonneg(value, "weight") for key, value in weights.items()}
        successful = [key for key, value in observations.items() if value is True]
        conclusive = [key for key, value in observations.items() if value is not None]
        unknown = [key for key in declared if observations.get(key) is None]
        numerator = math.fsum(declared[key] for key in successful)
        denominator = math.fsum(declared[key] for key in conclusive)
        total = math.fsum(declared.values())
        # Subtraction can erase a small unknown mass next to large known mass.
        inconclusive = math.fsum(declared[key] for key in unknown)
    except OverflowError:
        raise ValueError("weights and their sums must be finite") from None
    counts = observed_proportion(len(successful), len(conclusive), len(declared))
    return {
        "counts": counts,
        "weighted": {"numerator": numerator, "denominator": denominator,
                     "total": total, "inconclusive": inconclusive,
                     "rate": numerator / denominator if denominator else None},
        "count_coverage": len(conclusive) / len(declared) if declared else None,
        "weight_coverage": denominator / total if total else None,
    }


def observed_density(count: int, exposure: int | float | None) -> dict:
    """Return count per supplied exposure; this density may exceed one.

    The caller owns units, time window, population identity and deduplication.
    None exposure is unobserved, zero exposure has no defined density. Neither
    becomes a zero rate; zero count with positive exposure does. No minimum
    exposure or pseudocount is invented. Finite computed densities are required.
    """
    if type(count) is not int or count < 0:
        raise ValueError("density count must be a nonnegative integer")
    reason = "exposure_unknown" if exposure is None else None
    rate = None
    if exposure is not None:
        try:
            exposure = _require_nonneg(exposure, "exposure")
            if exposure == 0:
                reason = "zero_exposure"
            else:
                rate = _require_finite(count / exposure, "density")
        except OverflowError:
            raise ValueError("exposure and density must be finite") from None
    return {"count": count, "exposure": exposure, "rate": rate,
            "none_reason": reason}


def _require_finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(name + " must be a finite number")
    return value


def _require_nonneg(value, name):
    value = _require_finite(value, name)
    if value < 0:
        raise ValueError(name + " must be nonnegative")
    return value


def affine_moments(mean, variance, *, scale=1, offset=0):
    """Mean, population variance and standard deviation of Y = scale*X + offset.

    Variance is already a squared quantity: the offset cancels and scale is
    squared. Reject invalid moments instead of silently adjusting them.
    """
    mean = _require_finite(mean, "mean")
    variance = _require_nonneg(variance, "variance")
    scale = _require_finite(scale, "scale")
    offset = _require_finite(offset, "offset")
    new_mean = scale * mean + offset
    new_variance = (variance * scale) * scale
    _require_finite(new_mean, "transformed mean")
    _require_finite(new_variance, "transformed variance")
    return {"mean": new_mean, "variance": new_variance,
            "population_stddev": math.sqrt(new_variance)}


def population_variance_upper_bound(lo, hi):
    """Popoviciu bound for any distribution supported on [lo, hi].

    This is not an estimate of the actual variance. Equality is attained
    when both endpoints have probability 1/2. Not a sample-variance bound.
    """
    lo, hi = _require_finite(lo, "lo"), _require_finite(hi, "hi")
    if lo > hi:
        raise ValueError("lo must not exceed hi")
    width = hi - lo
    half = width / 2 if math.isfinite(width) else hi / 2 - lo / 2
    return _require_finite(half * half, "variance upper bound")


def _numbers(values):
    if isinstance(values, (str, bytes)) or not hasattr(values, "__iter__"):
        raise ValueError("values must be a nonempty iterable of finite nonnegative numbers")
    items = [_require_nonneg(value, "value") for value in values]
    if not items:
        raise ValueError("values must be a nonempty iterable of finite nonnegative numbers")
    return items


def round_score(score, *, step=5):
    """Round ``score`` to a multiple of ``step``, half away from zero.

    ``step=None`` returns ``score`` unchanged. ``step`` must be positive.
    """
    score = _require_finite(score, "score")
    if step is None:
        return score
    step = _require_finite(step, "step")
    if step <= 0:
        raise ValueError("step must be positive")
    quotient = score / step
    rounded = math.floor(quotient + 0.5) if quotient >= 0 else math.ceil(quotient - 0.5)
    return rounded * step


def _apply(items, scores, floor, round_to):
    result = []
    for value, score in zip(items, scores):
        if value == 0 and floor is not None:
            result.append(floor)
        else:
            result.append(round_score(score, step=round_to))
    return result


def _optional_floor(floor):
    if floor is None:
        return None
    return _require_finite(floor, "floor")


def log_scale(values, *, anchor=None, top=90, floor=None, round_to=5, base=10):
    """Scale nonnegative values: ``top * log(1+x) / log(1+anchor)``.

    ``anchor`` defaults to the maximum of ``values``. ``round_to`` is the
    step for :func:`round_score`; ``round_to=None`` disables rounding.
    ``top=None`` returns ``log(1+x)`` in the given ``base`` (``anchor`` is
    unused) so callers that need unnormalized log1p can share this helper.
    Otherwise the base cancels in the ratio.

    A zero value uses ``floor`` as the final score when ``floor`` is set
    (it is not rounded). When the resolved anchor is 0, every value must
    be 0: each score is 0, or ``floor`` if set. A positive value with
    anchor 0 raises ValueError, as does a negative value or a negative
    anchor.
    """
    items = _numbers(values)
    base = _require_finite(base, "base")
    if base <= 0 or base == 1:
        raise ValueError("base must be positive and not 1")
    floor = _optional_floor(floor)
    if top is None:
        log_base = 1.0 if base == math.e else math.log(base)
        scores = [math.log1p(value) / log_base for value in items]
        return _apply(items, scores, floor, round_to)
    top = _require_finite(top, "top")
    if anchor is None:
        anchor = max(items)
    else:
        anchor = _require_nonneg(anchor, "anchor")
    if anchor == 0:
        if any(value > 0 for value in items):
            raise ValueError("anchor must be positive when a value is positive")
        scores = [0.0] * len(items)
        return _apply(items, scores, floor, round_to)
    # Keep the powers of two separate so only the final score can underflow or overflow.
    top_fraction, top_exponent = math.frexp(top)
    anchor_fraction, anchor_exponent = math.frexp(math.log1p(anchor))
    scores = []
    for value in items:
        fraction, exponent = math.frexp(math.log1p(value))
        try:
            score = math.ldexp(top_fraction * (fraction / anchor_fraction),
                               top_exponent + exponent - anchor_exponent)
        except OverflowError:
            raise ValueError("score must be a finite number") from None
        scores.append(score)
    return _apply(items, scores, floor, round_to)


def linear_scale(values, *, factor=1.0, floor=None, round_to=None):
    """Scale nonnegative values with ``factor * x``.

    ``round_to=None`` (the default) disables rounding. A zero value uses
    ``floor`` as the final score when ``floor`` is set (it is not rounded).
    """
    items = _numbers(values)
    factor = _require_finite(factor, "factor")
    floor = _optional_floor(floor)
    scores = [factor * value for value in items]
    return _apply(items, scores, floor, round_to)


def adjust_narrow(score, count, *, below=3, factor=0.75):
    """Shrink ``score`` when ``0 < count < below`` (else return ``score``).

    Used for a narrow footprint (default: count 1 or 2). The caller decides
    whether to round before or after; the Languages bar rule applies this
    to the unrounded score, then :func:`round_score`.
    """
    score = _require_finite(score, "score")
    count = _require_finite(count, "count")
    below = _require_finite(below, "below")
    factor = _require_finite(factor, "factor")
    if 0 < count < below:
        return score * factor
    return score


def main(argv=None):
    import argparse
    import json
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] not in ("describe", "compare", "boundary", "scale", "-h", "--help"):
        argv.insert(0, "boundary")
    class NumericArgumentParser(argparse.ArgumentParser):
        def _parse_optional(self, token):
            # argparse only recognizes a narrow set of negative-number spellings.
            # Keep finite numeric lists (including scientific notation) as values,
            # without swallowing unknown flags such as --befor or -x.
            # A trailing comma can continue in the next shell argument; the
            # complete joined input is still validated after argument parsing.
            if token.startswith("-") and not token.startswith("--"):
                try:
                    parse_numbers([token.rstrip(",")])
                except ValueError:
                    pass
                else:
                    return None
            return super()._parse_optional(token)

    parser = NumericArgumentParser(description="Summarize and compare numbers or check boundaries.")
    sub = parser.add_subparsers(dest="command", required=True)
    desc = sub.add_parser("describe", help="📊 summary of one list of numbers")
    desc.add_argument("values", nargs="*", help="numbers separated by spaces or commas; - reads stdin")
    desc.add_argument("--file", help="read a file, or - for UTF-8 stdin")
    desc.add_argument("--column", help="CSV header to analyze (requires --file)")
    comp = sub.add_parser("compare", help="⚖️ two summaries and the change in mean")
    comp.add_argument("--before", nargs="+", required=True, help="numbers separated by spaces or commas; - reads stdin")
    comp.add_argument("--after", nargs="+", required=True, help="numbers separated by spaces or commas; - reads stdin")
    boundary = sub.add_parser("boundary", help="📐 is the value on a bound? lift it by --eps only when asked")
    boundary.add_argument("value", type=float, help="finite number to check")
    boundary.add_argument("--lo", type=float, help="lower bound (less than --hi)")
    boundary.add_argument("--hi", type=float, help="upper bound")
    boundary.add_argument("--eps", type=float, help="lift a value on a bound by this much, greater than 0 (default: detect only)")
    def _none_or_finite(token):
        if token.lower() == "none":
            return None
        try:
            value = float(token)
        except ValueError:
            raise argparse.ArgumentTypeError("must be a finite number or none") from None
        if not math.isfinite(value):
            raise argparse.ArgumentTypeError("must be a finite number or none")
        return value
    scaler = sub.add_parser("scale", help="📈 log or linear scaling of nonnegative numbers")
    scaler.add_argument("values", nargs="*", help="nonnegative numbers separated by spaces or commas; - reads stdin")
    scaler.add_argument("--anchor", type=_none_or_finite, default=argparse.SUPPRESS, help="log denominator; default is the maximum")
    scaler.add_argument("--top", type=_none_or_finite, default=argparse.SUPPRESS, help="log numerator cap (default 90; none for unnormalized log)")
    scaler.add_argument("--base", type=float, default=argparse.SUPPRESS, help="log base (default 10)")
    scaler.add_argument("--round-to", dest="round_to", type=_none_or_finite, default=argparse.SUPPRESS, help="rounding step (default 5 for log, none for linear; none disables)")
    scaler.add_argument("--floor", type=_none_or_finite, help="final score for a zero value")
    scaler.add_argument("--linear", action="store_true", help="use linear_scale instead of log_scale")
    scaler.add_argument("--factor", type=float, help="linear factor (requires --linear; default 1)")
    args = parser.parse_args(argv)
    try:
        if args.command == "describe":
            if args.file and args.values:
                parser.error("use numbers or --file, not both")
            if args.column and not args.file:
                parser.error("--column requires --file")
            if args.file:
                if args.file == "-":
                    from io import TextIOWrapper
                    stream = TextIOWrapper(sys.stdin.buffer, encoding="utf-8-sig", newline="")
                    try:
                        values = _csv_values(stream, args.column) if args.column else parse_numbers([stream.read()])
                    finally:
                        stream.detach()
                elif args.column:
                    values = read_csv_column(args.file, args.column)
                else:
                    with open(args.file, encoding="utf-8-sig") as stream:
                        values = parse_numbers([stream.read()])
            else:
                if args.values.count("-") > 1:
                    parser.error("stdin can only be read once")
                values = parse_numbers([sys.stdin.read() if value == "-" else value for value in args.values])
            result = describe(values)
        elif args.command == "compare":
            if (args.before + args.after).count("-") > 1:
                parser.error("stdin can only be read once")
            before = describe(parse_numbers([sys.stdin.read() if x == "-" else x for x in args.before]))
            after = describe(parse_numbers([sys.stdin.read() if x == "-" else x for x in args.after]))
            delta = after["mean"] - before["mean"]
            result = {"before": before, "after": after, "mean_difference": delta,
                      "mean_relative_change": delta / before["mean"] if before["mean"] else None,
                      "none_reason": None if before["mean"] else "before_mean_zero"}
        elif args.command == "scale":
            if args.values.count("-") > 1:
                parser.error("stdin can only be read once")
            values = parse_numbers([sys.stdin.read() if value == "-" else value for value in args.values])
            if args.linear:
                conflict = [opt for opt in ("--anchor", "--top", "--base") if hasattr(args, opt.lstrip("-"))]
                if conflict:
                    parser.error("linear mode does not take " + ", ".join(conflict))
                factor = 1.0 if args.factor is None else args.factor
                round_to = args.round_to if hasattr(args, "round_to") else None
                scores = linear_scale(values, factor=factor, floor=args.floor, round_to=round_to)
                result = {"mode": "linear", "scores": scores}
            else:
                if args.factor is not None:
                    parser.error("--factor requires --linear")
                top = args.top if hasattr(args, "top") else 90
                base = args.base if hasattr(args, "base") else 10
                round_to = args.round_to if hasattr(args, "round_to") else 5
                anchor = args.anchor if hasattr(args, "anchor") else None
                scores = log_scale(values, anchor=anchor, top=top, floor=args.floor, round_to=round_to, base=base)
                result = {"mode": "log", "scores": scores}
        else:
            if not math.isfinite(args.value) or any(x is not None and not math.isfinite(x) for x in (args.lo, args.hi)):
                parser.error("value and bounds must be finite")
            if args.lo is not None and args.hi is not None and args.lo >= args.hi:
                parser.error("lo must be less than hi")
            value, hit = lift(args.value, args.eps, lo=args.lo, hi=args.hi)
            result = {"original": args.value, "value": value, "boundary": hit}
        print(json.dumps(result, allow_nan=False))
    except (ValueError, EpsilonError, OverflowError, OSError) as exc:
        parser.error(str(exc))
    return 0
