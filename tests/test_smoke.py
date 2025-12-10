"""Smoke test to verify testing framework and basic MILP functionality."""


def test_pulp_import():
    """Test that pulp can be imported without errors."""
    import pulp
    assert pulp is not None


def test_basic_pulp_model():
    """Test that a basic pulp model can be created and solved."""
    import pulp

    # Create a simple LP problem: maximize x + y subject to x + y <= 1, x,y >= 0
    prob = pulp.LpProblem("smoke_test", pulp.LpMaximize)
    x = pulp.LpVariable("x", lowBound=0)
    y = pulp.LpVariable("y", lowBound=0)

    prob += x + y  # Objective function
    prob += x + y <= 1  # Constraint

    # Solve (should work with default solver)
    prob.solve(pulp.PULP_CBC_CMD(msg=0))

    # Check that solution was found
    assert prob.status == pulp.LpStatusOptimal
    assert abs(pulp.value(prob.objective) - 1.0) < 1e-6