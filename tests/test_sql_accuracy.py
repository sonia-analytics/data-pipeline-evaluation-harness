def generate_sql_query(user_prompt):
    """Simulates a text-to-SQL engine output."""
    if "cardholder risk" in user_prompt.lower():
        return "SELECT account_id, risk_tier FROM customer_credit_risk WHERE status = 'ACTIVE';"
    return "SELECT * FROM transaction_logs;"


def test_sql_query_generation():
    prompt = "Get active cardholder risk tiers"
    generated_query = generate_sql_query(prompt)

    assert "SELECT" in generated_query
    assert "customer_credit_risk" in generated_query
    assert "status = 'ACTIVE'" in generated_query


def test_sql_query_syntax_non_empty():
    query = generate_sql_query("Test prompt")
    assert len(query) > 0
    assert query.endswith(";")
