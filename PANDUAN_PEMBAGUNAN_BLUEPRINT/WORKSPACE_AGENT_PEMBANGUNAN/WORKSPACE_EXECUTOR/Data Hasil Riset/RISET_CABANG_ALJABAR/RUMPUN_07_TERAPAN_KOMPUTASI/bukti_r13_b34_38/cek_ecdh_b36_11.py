#!/usr/bin/env python3
"""Local arithmetic check for the toy ECDH examples in B36-11A--E.

This script is a checker only: it reads no repository content and writes no files.
It uses Python's standard-library integer arithmetic for affine point addition
and double-and-add scalar multiplication over E/F_17: y^2 = x^3 + 2x + 2.
Its output is local reproducibility evidence, not independent verification,
protocol validation, or a security claim.
"""
from __future__ import annotations

import json

P = 17
CURVE_A = 2
CURVE_B = 2
G = (5, 1)
IDENTITY = None
CASES = {
    "B36-11A-EX": (6, 18),
    "B36-11B-EX": (7, 2),
    "B36-11C-EX": (8, 4),
    "B36-11D-EX": (9, 6),
    "B36-11E-EX": (10, 8),
}


def on_curve(point):
    if point is IDENTITY:
        return True
    x, y = point
    return (y * y - x * x * x - CURVE_A * x - CURVE_B) % P == 0


def add(left, right):
    if left is IDENTITY:
        return right
    if right is IDENTITY:
        return left
    x1, y1 = left
    x2, y2 = right
    if x1 == x2 and (y1 + y2) % P == 0:
        return IDENTITY
    if left == right:
        if y1 % P == 0:
            return IDENTITY
        slope = ((3 * x1 * x1 + CURVE_A) * pow(2 * y1, -1, P)) % P
    else:
        slope = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (slope * slope - x1 - x2) % P
    y3 = (slope * (x1 - x3) - y1) % P
    result = (x3, y3)
    assert on_curve(result), (left, right, result)
    return result


def multiply(scalar, point):
    result = IDENTITY
    addend = point
    while scalar:
        if scalar & 1:
            result = add(result, addend)
        addend = add(addend, addend)
        scalar >>= 1
    return result


def json_point(point):
    return "O" if point is IDENTITY else list(point)


def main():
    assert on_curve(G)
    order_check = multiply(19, G)
    assert order_check is IDENTITY
    rows = []
    for case_id, (a, b) in CASES.items():
        public_a = multiply(a, G)
        public_b = multiply(b, G)
        shared_a_b = multiply(a, public_b)
        shared_b_a = multiply(b, public_a)
        assert all(on_curve(point) for point in (public_a, public_b, shared_a_b, shared_b_a))
        assert shared_a_b == shared_b_a
        rows.append({
            "id": case_id,
            "a": a,
            "b": b,
            "G": json_point(G),
            "A_equals_aG": json_point(public_a),
            "B_equals_bG": json_point(public_b),
            "aB": json_point(shared_a_b),
            "bA": json_point(shared_b_a),
            "paths_equal": shared_a_b == shared_b_a,
            "all_finite_points_on_curve": True,
        })
    print(json.dumps({
        "scope": "LOCAL_REPRODUCIBILITY_ONLY_NOT_INDEPENDENT_VERIFICATION",
        "field": "F_17",
        "curve": "y^2 = x^3 + 2x + 2 (mod 17)",
        "generator": json_point(G),
        "computed_order_check": {"19G": json_point(order_check), "G_order_is_19": order_check is IDENTITY},
        "method": "Affine chord-and-tangent point addition with modular inverses; scalar multiplication by double-and-add; compute A=aG, B=bG, aB and bA separately.",
        "cases": rows,
        "security_or_protocol_claim": False,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
