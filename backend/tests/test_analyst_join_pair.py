from app.agents.analyst_agent import AnalystAgent
from app.services.dataset_service import dataset_service


def test_analyst_agent_matches_selected_dataset_pair():
    id_a, _ = dataset_service.load_dataset("pair_a.csv", b"order_id,region,revenue\n1,North,100\n2,South,200")
    id_b, _ = dataset_service.load_dataset("pair_b.csv", b"customer_id,name\n10,Alice\n20,Bob")
    id_c, _ = dataset_service.load_dataset("pair_c.csv", b"order_id,category\n1,Tech\n2,Home")

    # pair_a and pair_b share NO join key even though pair_a & pair_c share order_id
    res = AnalystAgent.run_agentic_workflow(
        query="Which region generated the highest revenue?",
        dataset_ids=[id_a, id_b],
        conversation_id="pair_test_1",
    )
    assert any("No matching join key found" in step for step in res.status_steps)

    # pair_a and pair_c DO share order_id
    res2 = AnalystAgent.run_agentic_workflow(
        query="Show revenue by category",
        dataset_ids=[id_a, id_c],
        conversation_id="pair_test_2",
    )
    assert any("Auto-joining pair_a.csv and pair_c.csv" in step for step in res2.status_steps)
