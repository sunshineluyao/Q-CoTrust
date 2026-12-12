"""Exact point accounting for the fixed-visibility three-room pilot."""
from fractions import Fraction


def price_robot(visibility=0.96, pair_price=0.055, model_fee=0.018,
                certification_fee=0.012, swing=4.10):
    """Compare one ready pair with the best no-message local policy, in team points.

    The swing is success value minus failure value. At a tie the team keeps
    the conventional plan. The two overheads apply only to the pair route.
    """
    v, price, model, check, b = (Fraction(str(x)) for x in
                                (visibility, pair_price, model_fee, certification_fee, swing))
    if not 0 <= v <= 1 or min(price, model, check) < 0 or b <= 0:
        raise ValueError("Visibility must be in [0,1], fees nonnegative and swing positive.")
    p_local = Fraction(5, 9)
    p_bell = Fraction(1, 3) + v / 4
    ceiling = b * (p_bell - p_local) - model - check
    delta = ceiling - price
    return {"task": "three_room_pilot", "visibility": float(v),
            "success_swing": float(b), "local_success": float(p_local),
            "pair_success": float(p_bell), "pair_price": float(price),
            "model_fee": float(model), "certification_fee": float(check),
            "total_fee": float(price + model + check), "price_at_tie": float(ceiling),
            "net_if_used": float(delta), "optional_gain": float(max(delta, 0)),
            "decision": "use_pair" if delta > 0 else "keep_local"}
